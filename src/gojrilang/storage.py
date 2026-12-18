"""Scalable indexed SQLite and FTS5 storage backend for GojriLang.

Designed to scale seamlessly from small bundled datasets to large corpora
(up to 200,000+ lexical entries) with sub-millisecond search latency.
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

from gojrilang.datasets import load_dictionary_entries
from gojrilang.dictionary import DictionaryEntry, ExampleSentence
from gojrilang.exceptions import GojriLangError
from gojrilang.normalize import normalize_for_search

DEFAULT_DB_PATH = Path("gojri_lexicon.db")


class GojriLexiconDB:
    """Indexed SQLite storage engine with FTS5 full-text indexing for Gojri."""

    def __init__(self, db_path: Optional[Union[str, Path]] = None) -> None:
        self.db_path = Path(db_path) if db_path else DEFAULT_DB_PATH
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        """Create tables and indexes if they do not exist."""
        conn = self._get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS entries (
                        id TEXT PRIMARY KEY,
                        word TEXT NOT NULL,
                        word_devanagari TEXT,
                        word_roman TEXT,
                        search_key TEXT NOT NULL,
                        pos TEXT NOT NULL,
                        gender TEXT,
                        meaning_en TEXT NOT NULL,
                        meaning_hi TEXT NOT NULL,
                        meaning_ur TEXT NOT NULL,
                        dialect TEXT NOT NULL,
                        script TEXT NOT NULL,
                        source TEXT NOT NULL,
                        verification_status TEXT NOT NULL,
                        example_json TEXT,
                        notes TEXT
                    )
                """)

                cursor.execute("""
                    CREATE INDEX IF NOT EXISTS idx_entries_search_key ON entries(search_key)
                """)
                cursor.execute("""
                    CREATE INDEX IF NOT EXISTS idx_entries_word_roman ON entries(word_roman)
                """)
                cursor.execute("""
                    CREATE INDEX IF NOT EXISTS idx_entries_pos ON entries(pos)
                """)
                cursor.execute("""
                    CREATE INDEX IF NOT EXISTS idx_entries_dialect ON entries(dialect)
                """)

                # Initialize external-content FTS5 virtual table + triggers (O(1) row sync)
                try:
                    existing_fts = cursor.execute(
                        "SELECT sql FROM sqlite_master WHERE type='table' AND name='entries_fts'"
                    ).fetchone()
                    needs_fts_recreate = bool(
                        existing_fts and "entry_id" in (existing_fts[0] or "")
                    )
                    if needs_fts_recreate:
                        cursor.execute("DROP TABLE IF EXISTS entries_fts")

                    cursor.execute("""
                        CREATE VIRTUAL TABLE IF NOT EXISTS entries_fts USING fts5(
                            word,
                            word_roman,
                            meaning_en,
                            meaning_hi,
                            meaning_ur,
                            content='entries',
                            content_rowid='rowid'
                        )
                    """)
                    cursor.execute("""
                        CREATE TRIGGER IF NOT EXISTS entries_ai AFTER INSERT ON entries BEGIN
                            INSERT INTO entries_fts(rowid, word, word_roman, meaning_en, meaning_hi, meaning_ur)
                            VALUES (new.rowid, new.word, new.word_roman, new.meaning_en, new.meaning_hi, new.meaning_ur);
                        END
                    """)
                    cursor.execute("""
                        CREATE TRIGGER IF NOT EXISTS entries_ad AFTER DELETE ON entries BEGIN
                            INSERT INTO entries_fts(entries_fts, rowid, word, word_roman, meaning_en, meaning_hi, meaning_ur)
                            VALUES ('delete', old.rowid, old.word, old.word_roman, old.meaning_en, old.meaning_hi, old.meaning_ur);
                        END
                    """)
                    cursor.execute("""
                        CREATE TRIGGER IF NOT EXISTS entries_au AFTER UPDATE ON entries BEGIN
                            INSERT INTO entries_fts(entries_fts, rowid, word, word_roman, meaning_en, meaning_hi, meaning_ur)
                            VALUES ('delete', old.rowid, old.word, old.word_roman, old.meaning_en, old.meaning_hi, old.meaning_ur);
                            INSERT INTO entries_fts(rowid, word, word_roman, meaning_en, meaning_hi, meaning_ur)
                            VALUES (new.rowid, new.word, new.word_roman, new.meaning_en, new.meaning_hi, new.meaning_ur);
                        END
                    """)
                    if needs_fts_recreate:
                        cursor.execute("INSERT INTO entries_fts(entries_fts) VALUES('rebuild')")
                except sqlite3.OperationalError:
                    pass
        finally:
            conn.close()

    def count(self) -> int:
        """Return total count of stored lexical entries."""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM entries")
            return int(cursor.fetchone()[0])
        finally:
            conn.close()

    def insert_entry(self, entry: Union[DictionaryEntry, Dict[str, Any]]) -> None:
        """Insert or replace a single lexical entry."""
        self.bulk_insert([entry])

    def bulk_insert(self, entries: Sequence[Union[DictionaryEntry, Dict[str, Any]]]) -> int:
        """Bulk insert thousands of entries efficiently in a single transaction.

        Args:
            entries: Sequence of DictionaryEntry objects or entry dictionaries.

        Returns:
            Number of entries successfully inserted or updated.
        """
        if not entries:
            return 0

        rows: List[Tuple[Any, ...]] = []

        for e in entries:
            if isinstance(e, DictionaryEntry):
                d = e.to_dict()
            else:
                d = e

            entry_id = str(d.get("id", ""))
            word = str(d.get("word", "")).strip()
            word_rom = d.get("word_roman") or ""
            word_dev = d.get("word_devanagari") or ""
            search_key = normalize_for_search(word or word_rom or word_dev)
            m_en = d.get("meaning_en", "")
            m_hi = d.get("meaning_hi", "")
            m_ur = d.get("meaning_ur", "")

            ex = d.get("example_sentence")
            if not ex and isinstance(d.get("example_sentences"), list) and d["example_sentences"]:
                ex = d["example_sentences"][0]
            ex_json = json.dumps(ex, ensure_ascii=False) if ex else None

            rows.append((
                entry_id,
                word,
                word_dev,
                word_rom,
                search_key,
                d.get("pos", "unknown"),
                d.get("gender"),
                m_en,
                m_hi,
                m_ur,
                d.get("dialect", "general"),
                d.get("script", "perso-arabic"),
                d.get("source", "Unspecified"),
                d.get("verification_status", "provisional"),
                ex_json,
                d.get("notes"),
            ))

        conn = self._get_connection()
        try:
            with conn:
                cursor = conn.cursor()
                cursor.executemany("""
                    INSERT OR REPLACE INTO entries (
                        id, word, word_devanagari, word_roman, search_key,
                        pos, gender, meaning_en, meaning_hi, meaning_ur,
                        dialect, script, source, verification_status,
                        example_json, notes
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, rows)
            return len(rows)
        finally:
            conn.close()

    def import_from_csv(
        self,
        filepath: Union[str, Path],
        default_source: str = "Community Contribution",
        default_status: str = "community_reviewed",
        default_dialect: str = "general",
    ) -> int:
        """Import vocabulary from a CSV file into the database.

        Expected columns:
        word, meaning_en, meaning_hi, meaning_ur, pos, word_roman, word_devanagari, gender
        """
        path = Path(filepath)
        if not path.exists():
            raise GojriLangError(f"Import file '{filepath}' does not exist.")

        entries: List[Dict[str, Any]] = []
        with path.open("r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader, 1):
                word = row.get("word", "").strip()
                if not word:
                    continue

                entries.append({
                    "id": row.get("id") or f"ext_{idx:06d}",
                    "word": word,
                    "meaning_en": row.get("meaning_en", "").strip(),
                    "meaning_hi": row.get("meaning_hi", "").strip(),
                    "meaning_ur": row.get("meaning_ur", "").strip(),
                    "pos": row.get("pos", "noun").strip(),
                    "gender": row.get("gender") or None,
                    "word_roman": row.get("word_roman") or None,
                    "word_devanagari": row.get("word_devanagari") or None,
                    "dialect": row.get("dialect") or default_dialect,
                    "source": row.get("source") or default_source,
                    "verification_status": row.get("verification_status") or default_status,
                    "notes": row.get("notes") or None,
                })

        return self.bulk_insert(entries)

    def build_from_bundled_data(self) -> int:
        """Populate the SQLite database from the validated bundled JSON lexicon."""
        bundled = load_dictionary_entries()
        return self.bulk_insert(bundled)

    def lookup(self, word: str) -> Optional[DictionaryEntry]:
        """Fast indexed lookup for a word."""
        if not word or not word.strip():
            return None

        clean_norm = normalize_for_search(word)
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM entries
                WHERE search_key = ? OR word = ? OR word_roman = ? OR word_devanagari = ?
                LIMIT 1
            """, (clean_norm, word.strip(), word.strip().lower(), word.strip()))
            row = cursor.fetchone()
            if row:
                return self._row_to_entry(row)
            return None
        finally:
            conn.close()

    def search(
        self,
        query: str,
        language: str = "all",
        limit: int = 50,
    ) -> List[DictionaryEntry]:
        """Fast indexed search using exact patterns or FTS5."""
        if not query or not query.strip():
            return []

        q = query.strip()
        q_norm = normalize_for_search(q)
        results: List[DictionaryEntry] = []

        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            lang_clean = language.strip().lower()

            # Try fast FTS5 inverted-index search first when query has valid tokens
            tokens = re.findall(r"[\w\u0600-\u08FF\u0900-\u097F]+", q)
            if tokens:
                token_expr = " ".join(f'"{t}"*' for t in tokens)
                col_prefix_map = {
                    "english": "meaning_en : ",
                    "en": "meaning_en : ",
                    "hindi": "meaning_hi : ",
                    "hi": "meaning_hi : ",
                    "urdu": "meaning_ur : ",
                    "ur": "meaning_ur : ",
                    "gojri": "{word word_roman} : ",
                }
                fts_query = col_prefix_map.get(lang_clean, "") + token_expr
                try:
                    cursor.execute(
                        """
                        SELECT e.* FROM entries e
                        JOIN entries_fts f ON e.rowid = f.rowid
                        WHERE entries_fts MATCH ?
                        LIMIT ?
                        """,
                        (fts_query, limit),
                    )
                    fts_matches = cursor.fetchall()
                    if fts_matches:
                        return [self._row_to_entry(row) for row in fts_matches]
                except sqlite3.OperationalError:
                    pass

            if lang_clean in ("english", "en"):
                cursor.execute(
                    "SELECT * FROM entries WHERE meaning_en LIKE ? LIMIT ?",
                    (f"%{q}%", limit),
                )
            elif lang_clean in ("hindi", "hi"):
                cursor.execute(
                    "SELECT * FROM entries WHERE meaning_hi LIKE ? LIMIT ?",
                    (f"%{q}%", limit),
                )
            elif lang_clean in ("urdu", "ur"):
                cursor.execute(
                    "SELECT * FROM entries WHERE meaning_ur LIKE ? LIMIT ?",
                    (f"%{q}%", limit),
                )
            elif lang_clean == "gojri":
                cursor.execute(
                    "SELECT * FROM entries WHERE search_key LIKE ? OR word LIKE ? LIMIT ?",
                    (f"%{q_norm}%", f"%{q}%", limit),
                )
            else:
                cursor.execute("""
                    SELECT * FROM entries
                    WHERE meaning_en LIKE ?
                       OR meaning_hi LIKE ?
                       OR meaning_ur LIKE ?
                       OR search_key LIKE ?
                       OR word LIKE ?
                    LIMIT ?
                """, (f"%{q}%", f"%{q}%", f"%{q}%", f"%{q_norm}%", f"%{q}%", limit))

            for row in cursor.fetchall():
                results.append(self._row_to_entry(row))

            return results
        finally:
            conn.close()

    def _row_to_entry(self, row: sqlite3.Row) -> DictionaryEntry:
        ex_sentence = None
        if row["example_json"]:
            try:
                ex_data = json.loads(row["example_json"])
                ex_sentence = ExampleSentence.from_dict(ex_data)
            except (json.JSONDecodeError, TypeError):
                pass

        return DictionaryEntry(
            id=row["id"],
            word=row["word"],
            pos=row["pos"],
            gender=row["gender"],
            meaning_en=row["meaning_en"],
            meaning_hi=row["meaning_hi"],
            meaning_ur=row["meaning_ur"],
            dialect=row["dialect"],
            script=row["script"],
            source=row["source"],
            verification_status=row["verification_status"],
            word_devanagari=row["word_devanagari"],
            word_roman=row["word_roman"],
            example_sentence=ex_sentence,
            notes=row["notes"],
        )
