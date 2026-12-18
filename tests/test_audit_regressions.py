"""Regression tests from the GojriLang 0.3.0 deep functional audit."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest

import gojrilang
import gojrilang.scripts as scripts_mod
from gojrilang import Gojri
from gojrilang.cli import main as cli_main
from gojrilang.datasets import validate
from gojrilang.dictionary import lookup, search
from gojrilang.exceptions import GojriLangError
from gojrilang.storage import GojriLexiconDB


def test_scripts_normalize_and_transliterate() -> None:
    assert scripts_mod.normalize("  پانی   پانی  ") == "پانی پانی"
    assert scripts_mod.normalize("  پانی  ", strip_extra_whitespace=False) == "  پانی  "
    norm, orig = scripts_mod.normalize("  پانی  ", preserve_original=True)
    assert norm == "پانی"
    assert orig == "  پانی  "
    assert scripts_mod.transliterate("گھوڑو", target_script="roman") == "ghoṛo"


def test_vocabulary_classify_word_all_branches() -> None:
    head = gojrilang.classify_word("گھوڑو")
    assert head["status"] == "headword"
    assert head["is_inflected"] is False

    infl = gojrilang.classify_word("گھوڑیاں")
    assert infl["status"] == "inflected_form"
    assert infl["is_inflected"] is True
    assert infl["stem"] == "گھوڑ" if "stem" in infl else infl["root"] == "گھوڑ"
    assert isinstance(infl["affixes"], list) and len(infl["affixes"]) >= 1

    unk = gojrilang.classify_word("zxqv_unknown_token")
    assert unk["status"] == "unindexed"
    assert unk["is_inflected"] is False

    summary = gojrilang.get_vocabulary_summary()
    assert summary["total_headwords"] == 225
    assert summary["verified_headwords"] == 225
    assert len(gojrilang.list_headwords(pos="noun")) >= 50


def test_dictionary_unified_schema_and_script_lookup() -> None:
    # word_201 uses definitions dict, phonetic dict, and example_sentences list
    entry = lookup("سارنگی")
    assert entry is not None
    assert entry.id == "word_201"
    assert len(entry.definitions) >= 1
    assert entry.pronunciation.get("ipa") == "/saː.ɾəŋ.ɡiː/"
    assert entry.example_sentence is not None
    assert "سارنگی" in entry.example_sentence.text

    # Definition text from word_201 should now be searchable
    def_matches = search("bowed string", language="english")
    assert any(m.id == "word_201" for m in def_matches)

    # Script constraint in lookup()
    dev_match = lookup("گھوڑو", script="devanagari")
    assert dev_match is not None and dev_match.word_devanagari == "घोड़ो"
    pa_match = lookup("گھوڑو", script="perso-arabic")
    assert pa_match is not None and pa_match.word == "گھوڑو"


def test_grammar_conjugate_documented_slots() -> None:
    gju = Gojri()
    assert gju.grammar.conjugate("kar", tense="present") == "karto"
    assert gju.grammar.conjugate("kar", tense="habitual") == "karto"
    assert gju.grammar.conjugate("kar", tense="future") == "karo go"
    assert gju.grammar.conjugate("kar", tense="infinitive") == "karṇo"

    all_slots = gju.grammar.conjugate("kar")
    assert isinstance(all_slots, dict)
    assert all_slots["habitual_masc_sg"] == "karto"

    with pytest.raises(GojriLangError):
        gju.grammar.conjugate("kar", tense="past")


def test_cli_epics_search_no_keyerror(capsys: pytest.CaptureFixture[str]) -> None:
    code = cli_main(["epics", "search", "Janak"])
    assert code == 0
    captured = capsys.readouterr()
    assert "gojri_ramayana" in captured.out
    assert "Found" in captured.out


def test_datasets_validate_non_dictionary_types(tmp_path: Path) -> None:
    bad_grammar = tmp_path / "bad_grammar.json"
    bad_grammar.write_text(json.dumps({"rules": [{"id": "R1"}, {"id": "R1"}]}), encoding="utf-8")
    rep = validate(bad_grammar, dataset_type="grammar")
    assert rep.is_valid is False
    assert any("Duplicate record id 'R1'" in e for e in rep.errors)
    assert any("missing fields" in e for e in rep.errors)


def test_storage_fts5_trigger_sync_and_legacy_migration(tmp_path: Path) -> None:
    db_path = tmp_path / "fts_test.db"

    # Simulate a legacy database with old `entry_id UNINDEXED` FTS5 schema
    conn = sqlite3.connect(str(db_path))
    conn.execute("""
        CREATE TABLE entries (
            id TEXT PRIMARY KEY, word TEXT NOT NULL, word_devanagari TEXT, word_roman TEXT,
            search_key TEXT NOT NULL, pos TEXT NOT NULL, gender TEXT, meaning_en TEXT NOT NULL,
            meaning_hi TEXT NOT NULL, meaning_ur TEXT NOT NULL, dialect TEXT NOT NULL,
            script TEXT NOT NULL, source TEXT NOT NULL, verification_status TEXT NOT NULL,
            example_json TEXT, notes TEXT
        )
    """)
    conn.execute("""
        CREATE VIRTUAL TABLE entries_fts USING fts5(
            entry_id UNINDEXED, word, word_roman, meaning_en, meaning_hi, meaning_ur
        )
    """)
    conn.commit()
    conn.close()

    # Opening via GojriLexiconDB should auto-migrate FTS5 to external-content triggers
    db = GojriLexiconDB(db_path)
    inserted = db.build_from_bundled_data()
    assert inserted == 225

    # Re-inserting duplicates should remain accurate without FTS bloat
    re_inserted = db.build_from_bundled_data()
    assert re_inserted == 225
    assert db.count() == 225

    # FTS5 exact/prefix search + LIKE mid-word substring fallback
    assert any(e.word == "پاݨی" for e in db.search("water", language="english"))
    assert any(e.word == "پاݨی" for e in db.search("ater", language="english"))


def test_poetry_stories_folklore_proverbs_history_search_audio() -> None:
    # Poetry
    poems = gojrilang.list_poems()
    assert len(poems) >= 3
    assert "bait" in gojrilang.list_poetic_forms()
    poem = gojrilang.get_poem("poem_larvi_tauheed")
    assert "Nizam" in poem.poet
    assert len(gojrilang.search_poetry("mountain")) >= 1

    # Folk stories
    stories = gojrilang.list_stories()
    assert len(stories) >= 3
    story = gojrilang.get_story("story_sohni_mahiwal")
    assert "Sohni" in story.title
    assert len(gojrilang.search_stories("Chenab")) >= 1

    # Folklore & Proverbs
    riddles = gojrilang.list_riddles()
    assert len(riddles) >= 2
    assert gojrilang.get_riddle("RIDDLE_01") is not None
    assert len(gojrilang.list_customs()) >= 2
    assert gojrilang.search_folklore("Bahak")["total_matches"] >= 1
    assert len(gojrilang.search_proverbs("vessel")) >= 1
    assert gojrilang.get_proverb("CULT_PROV_01") is not None

    # Historical knowledge
    assert len(gojrilang.list_historical_places()) >= 3
    assert len(gojrilang.list_tribal_clans()) >= 5
    hist = gojrilang.search_historical_knowledge("Panjal")
    assert hist["total_matches"] >= 1

    # Literature & universal search
    overview = gojrilang.get_literature_overview()
    assert overview.total_books == 10
    assert overview.total_epics >= 2
    lit_res = gojrilang.search_all_literature("Ram")
    assert lit_res["total_matches"] >= 1

    uni = gojrilang.universal_search("water")
    assert uni["total_matches"] >= 1
    assert "dictionary" in uni["results"]

    # Audio archive metadata
    recs = gojrilang.list_audio_recordings()
    assert len(recs) >= 2
    assert gojrilang.get_audio_recording("rec_word_ghoro") is not None
