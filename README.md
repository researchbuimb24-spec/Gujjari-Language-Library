# GojriLang (گوجری لینگ / गोजरी लैंग)

**A Python NLP, Literature, Cultural Heritage & Digital Language Preservation Infrastructure for Gujari / Gojri**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8%2B-brightgreen.svg)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-218%20passed-success.svg)](tests/)
[![Version](https://img.shields.io/badge/Version-0.3.0-orange.svg)](pyproject.toml)

> **"GojriLang — Preserving Words. Protecting Heritage. Connecting Generations."**

`gojrilang` is an open-source Python library and command-line toolkit designed for computational linguistic work, natural language processing, and digital preservation of **Gujari / Gojri** (ISO 639-3: `gju`, Glottolog: `gujr1244`).

Gojri is an ancient Indo-Aryan language spoken by the Gujjar and Bakerwal pastoralist, agricultural, and highland communities across Jammu & Kashmir, Himachal Pradesh, Punjab, Rajasthan, Uttarakhand, and adjoining Himalayan and sub-Himalayan valleys of South Asia.

---

## Table of Contents

- [Key Features & Implementation Status](#key-features--implementation-status)
- [Installation](#installation)
- [Quick-Start Guide](#quick-start-guide)
  - [Unified Object-Oriented Interface (`Gojri`)](#unified-object-oriented-interface-gojri)
  - [Classical Functional API](#classical-functional-api)
- [API Reference](#api-reference)
  - [1. Multilingual Dictionary & Search](#1-multilingual-dictionary--search)
  - [4. Grammar Rules & Sentence Diagnostics](#4-grammar-rules--sentence-diagnostics)
  - [5. Morphology, Lemmatization & Paradigm Generation](#5-morphology-lemmatization--paradigm-generation)
  - [7. Literature & Historical Corpus Collection](#7-literature--historical-corpus-collection-epics-songbooks--texts)
  - [13. Scalable Indexed Lexicon Storage (SQLite & FTS5)](#13-scalable-indexed-lexicon-storage-sqlite--fts5)
  - [14. Epics, Songs, Poetry, Folktales, Folklore & Historical Knowledge](#14-epics-songs-poetry-folktales-folklore--historical-knowledge)
  - [15. Computational NLP, Corpus Analytics & Universal Search](#15-computational-nlp-corpus-analytics--universal-search)
  - [16. Verification Workflow, Contributors & Audio Metadata](#16-verification-workflow-contributors--audio-metadata)
- [Command-Line Interface (`gojri`)](#command-line-interface-gojri)
- [Supported Scripts & Orthographic Standards](#supported-scripts--orthographic-standards)
- [Linguistic Evidence & Scholarly Sources](#linguistic-evidence--scholarly-sources)
- [Testing](#testing)
- [Roadmap & Current Limitations](#roadmap--current-limitations)
- [License](#license)

---

## Key Features & Implementation Status

| Feature / Subsystem | Description | Status |
| :--- | :--- | :--- |
| **Unified Facade (`Gojri`)** | Object-oriented facade (`from gojrilang import Gojri`) exposing 13 sub-namespaces | **Implemented** |
| **Multilingual Lexicon** | 225 verified headwords with EN/HI/UR glosses, POS tags, fuzzy/prefix search, and alternate schemas | **Implemented** |
| **Vocabulary Classification** | Headword vs. inflected form classifier (`classify_word`), headword listing, and domain summary | **Implemented** |
| **Scalable SQLite / FTS5 (`GojriLexiconDB`)** | Indexed SQLite backend with external-content FTS5 triggers & CSV import (tested to 100k records) | **Implemented** |
| **Grammar Knowledge Base** | 20 documented rules across 13 categories, educational explanations, and rule-guided sentence diagnostics | **Implemented** |
| **Morphology & Lemmatizer** | Affix detection, canonical lemmatization, and documented noun/verb paradigm generation | **Implemented** |
| **Dialect Engine** | 4 regional profiles (`jk_poonchi`, `western_hazara`, `himachal`, `southern_rajasthani`) & comparison | **Implemented** |
| **Multiscript & Transliteration** | Bidirectional conversion across Perso-Arabic, Devanagari, and Roman; NFC/NFD normalization & RTL checks | **Implemented** |
| **Literature & Books Corpus** | 10 curated Gojri literature collections (25 pages) with page reader and cross-book search | **Implemented** |
| **Epic Collections (`epics`)** | Gojri Ramayana (7 Kandas, 10 verses) and Mahabharata (5 Parvas, 5 verses) curated passage archive | **Partial / Scaffolding** |
| **Music & Songs Archive** | 8 traditional songs across 8 genres (Chhaint, Mahya, Singran, Bait, Lori, Dholak, Baranmah, Gwali) | **Implemented** |
| **Poetry & Folktales** | 3 classical poems (Bait, Dohra, Nazm) and 3 dastans/folktales (*Sohni Mahiwal*, *Charwaho*, *Roop Basant*) | **Implemented** |
| **Folklore, Proverbs & Culture** | 33 cultural items (12 proverbs, 10 pastoral terms, 7 songs, 4 folklore), riddles (*Pahaṇḍi*), & customs | **Implemented** |
| **Historical Knowledge** | Curated documentation of mountain passes/places (3) and Gujjar ancestral clans (6) | **Implemented** |
| **Computational NLP** | Multiscript tokenizer, sentence splitter, baseline POS tagger, n-grams, spell check, similarity, lang ID, stemmer | **Implemented** |
| **Corpus Analytics** | Quantitative metrics (TTR, hapax legomena, frequency distribution) and KWIC concordances | **Implemented** |
| **Universal Search** | Cross-domain search spanning dictionary, books, epics, songs, poetry, stories, and culture | **Implemented** |
| **Numerical System** | 0–100 cardinal numbers, word parsing, and gendered ordinals (*pehlo/pehlī*) across 3 scripts | **Implemented** |
| **Phonetics & Audio Metadata** | Rule/lexicon IPA phonetics and external audio metadata schemas/registry (no bundled audio files or STT/TTS) | **Metadata Only** |
| **Contributors & Verification** | In-memory 5-stage submission lifecycle with role checks and audit log (`verification`, `contributors`) | **Runtime Only** |
| **Dataset Tools** | Schema validation (`validate`), JSON/JSONL/CSV `export_file`, and dry-run validation/conflict `import_file` | **Implemented** |
| **Verified Translation** | 25 parallel phrases + single-word dictionary fallback across Gojri, English, Hindi, and Urdu | **Implemented** |
| **Dual CLI (`gojri` / `gojrilang`)** | Full CLI with human-readable and `--json` outputs across all major subsystems | **Implemented** |

---

## Installation

### From Source (Local Development)

```bash
# Clone the repository
git clone https://github.com/gojrilang/gojrilang.git
cd gojrilang

# Create and activate virtual environment
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

# Install in editable mode with development dependencies
python -m pip install -e ".[dev]"
```

Verify installation:
```bash
gojri info
```

---

## Quick-Start Guide

### Unified Object-Oriented Interface (`Gojri`)

The `Gojri` facade provides intuitive dot-notation access to all 13 sub-namespaces:

```python
from gojrilang import Gojri

gju = Gojri()

# 1. Dictionary & Vocabulary
entry = gju.dictionary.lookup("پاݨی")
print(f"Meaning: {entry.meaning_en}")  # water

# 2. Epics & Classical Lore
chapter = gju.epics.get_chapter(book="ramayana", chapter=1)
print(f"Chapter: {chapter.title} ({len(chapter.verses)} verses)")

# 3. Traditional Songs Archive
songs = gju.songs.list(category="lori")
lyrics = gju.songs.lyrics(songs[0].id, script="perso-arabic")
print(f"Song: {songs[0].title}\nVerse 1: {lyrics[0]}")

# 4. Computational NLP Tools
tokens = gju.nlp.tokenize("اساں بکریاں چاریاں۔")
print(f"Tokens: {tokens}")
tagged = gju.nlp.pos_tag("اساں بکریاں چاریاں۔")
print(f"POS Tags: {tagged}")

# 5. Corpus Analytics & Concordance
stats = gju.corpus.statistics()
print(f"Corpus: {stats.total_tokens} tokens across {stats.total_documents} documents (TTR: {stats.type_token_ratio})")

# 6. Multiscript Transliteration & Script Detection
roman = gju.scripts.transliterate("گھوڑو", target="roman")
print(f"Transliterated: {roman}")  # ghoṛo
```

### Classical Functional API

All top-level functions remain 100% backward-compatible:

```python
import gojrilang

# 1. Look up a word in the verified dictionary
entry = gojrilang.lookup("گھوڑو")
print(entry)
# Output: [word_001] گھوڑو (ghoṛo) / घोड़ो (noun, masculine): EN: 'horse' | HI: 'घोड़ा' | UR: 'گھوڑا' [verified]

# 2. Search for words by meaning
results = gojrilang.search("water", language="english")
for r in results:
    print(f"{r.word} ({r.word_roman}): {r.meaning_en}")

# 3. Normalize text and detect script
script = gojrilang.detect_script("पाणी")
print(f"Detected script: {script}")  # devanagari

# 4. Transliterate between validated scripts
trans = gojrilang.transliterate("گھوڑو", source="perso-arabic", target="roman")
print(trans)  # ghoṛo

# 5. Explore cultural proverbs (Akhan)
for proverb in gojrilang.list_proverbs():
    print(f"{proverb.text}: {proverb.translation_en}")
```

---

## API Reference

### 1. Multilingual Dictionary & Search

```python
import gojrilang

# Exact and diacritic-tolerant lookup across Perso-Arabic, Devanagari, or Roman
entry = gojrilang.lookup("ghoṛo")
if entry:
    print(f"Word: {entry.word}")
    print(f"Part of Speech: {entry.pos}")
    print(f"Gender: {entry.gender}")
    print(f"English: {entry.meaning_en}")
    print(f"Attributed Source: {entry.source}")
    if entry.example_sentence:
        print(f"Attested Example: {entry.example_sentence.text}")
        print(f"Translation: {entry.example_sentence.translation_en}")

# Multi-field search
matches = gojrilang.search(
    query="pasture",
    language="english",
    pos="noun",
    limit=5
)
```

### 2. Text Normalization & Script Detection

```python
import gojrilang

# Normalize Unicode (NFC), collapse whitespace, standardise typography
cleaned = gojrilang.normalize("  گھوڑو   تیز   دوڑے    ہے  ")

# Strip diacritics / tashkeel
stripped = gojrilang.normalize("گھوڑاَُِّ", remove_diacritics=True)

# Preserve original text via tuple
norm, orig = gojrilang.normalize("text", preserve_original=True)

# Detect script
script_type = gojrilang.detect_script("گھوڑو")  # 'perso-arabic'
```

### 3. Script Transliteration

`gojrilang` supports bidirectional transliteration between validated writing systems:
- `perso-arabic` (extended Gojri Nastaliq alphabet)
- `devanagari` (adapted Gojri orthography)
- `roman` (phonological academic transcription)

```python
# Perso-Arabic to Roman
rom = gojrilang.transliterate("پاݨی", source="perso-arabic", target="roman")

# Roman to Devanagari (automatically composes dependent matras)
dev = gojrilang.transliterate("ghoṛo", source="roman", target="devanagari")  # घोड़ो

# Unsupported script conversions raise UnsupportedTransliterationError
try:
    gojrilang.transliterate("word", source="cyrillic", target="roman")
except gojrilang.UnsupportedScriptError as e:
    print(f"Handled error: {e}")
```

### 4. Grammar Rules & Sentence Diagnostics

```python
engine = gojrilang.get_grammar_engine()

# List rules by category
rules = engine.list_rules(category="case_and_postpositions")
for r in rules:
    print(f"{r.id}: {r.name} [{r.verification_status}]")

# Retrieve detailed rule explanation and attested citations
rule = engine.get_rule("RULE_POSTPOS_01")
print(rule.description)
print(rule.examples)

# Rule-assisted sentence analysis (labeled as experimental)
diagnostics = engine.analyze_sentence("چھورے نے روٹی کھادی")
print(diagnostics["postpositions"])  # Identified 'ne' (split-ergative agent marker)
print(diagnostics["diagnostics"])
```

### 5. Morphology, Lemmatization & Paradigm Generation

```python
# Analyze word morphology (lemma, stem, affixes with rule traceability, gender, number, case)
analysis = gojrilang.analyze_word("گھوڑیاں")
print(analysis.stem)    # گھوڑ
print(analysis.number)  # plural
print(analysis.case)    # oblique
print(analysis.affixes) # [{'affix': '-یاں', 'function': '...', 'rule_id': 'RULE_NOUN_01'}]

# Canonical lemmatizer
lemma = gojrilang.lemmatize("گھوڑیاں")
print(lemma)  # 'گھوڑو'

# Generate documented inflectional forms (only verified paradigms supported)
forms = gojrilang.generate_forms("ghoṛ", category="marked_masculine_noun")
print(forms)
# {
#   'direct_singular': 'ghoṛo',
#   'direct_plural': 'ghoṛe',
#   'oblique_singular': 'ghoṛe',
#   'oblique_plural': 'ghoṛyā̃'
# }
```

### 6. Dialects & Regional Variation Engine

```python
# List documented dialect profiles
profiles = gojrilang.list_dialect_profiles()
for p in profiles:
    print(f"[{p.id}] {p.name} ({p.region})")

# Retrieve specific dialect profile
profile = gojrilang.get_dialect_profile("jk_poonchi")
print(profile.phonological_features)
print(profile.lexical_variants)

# Compare word variants across documented dialect regions
comparison = gojrilang.compare_variants("water", profiles=["jk_poonchi", "western_hazara"])
print(comparison["comparisons"])
```

### 7. Literature & Historical Corpus Collection (Epics, Songbooks & Texts)

`gojrilang` ships with **10 authenticated Gojri literature and folk heritage collections** (25 total pages across Perso-Arabic, Devanagari, academic Romanization, and English translations):

1. **Grierson (1908)**: *Linguistic Survey of India: Specimens of Gujari / Gojri* (Poonch & Hazara)
2. **Sharma (1982)**: *Gojri Grammar: Narrative and Folk Texts* (CIIL Mysore)
3. **Losey (2002)**: *Writing Gojri: Literacy, Proverbs, and Dialogue Specimens* (SIL)
4. **Ramkatha (`gojri_ramkatha_oral`)**: *Ramayana in Gojri Folk Lore: Ramkatha & Sita Banvas* (JKAACL Archival Folk Lore)
5. **Pandav Katha (`gojri_pandav_katha_oral`)**: *Mahabharata in Gojri Folk Lore: Pandav Katha & Virat Parva* (JKAACL Bardic Traditions)
6. **Gojri Lok Geet (`gojri_lok_geet_jkaacl`)**: *Traditional Folk Songs & Pastoral Melodies* (Chhaint, Mahya, Singran Ka Geet - JKAACL)
7. **Kalam-e-Nizam (`kalam_e_nizam_larvi`)**: *Classical Gojri Sufi & Ethical Poetry* (Hazrat Mian Nizam-ud-Din Larvi)
8. **Sohni Mahiwal (`sohni_mahiwal_gojri`)**: *Dastan-e-Sohni Mahiwal: The Gojri Pastoral Romance Ballad* (JKAACL)
9. **Saiful Malook (`saiful_malook_gojri`)**: *Selections from the Beloved Alpine Verse Tale in Gojri* (Mian Muhammad Bakhsh)
10. **Baranmah (`baranmah_pir_panjal`)**: *The Twelve-Month Pastoral Cycle of the Pir Panjal* (JKAACL)

```python
# List all 10 documented literature collections
books = gojrilang.list_books()
for b in books:
    print(f"[{b.id}] {b.title} ({b.author}, {b.year}) - {b.page_count} pages")

# Read pages from the oral folk Ramayana / Ramkatha
ramkatha = gojrilang.get_book("gojri_ramkatha_oral")
p1 = ramkatha.get_page(1)
print(p1.section_title)              # 'Banvas ri Rawangi (Departure for Forest Exile)'
print(p1.get_text("perso-arabic"))   # Perso-Arabic text
print(p1.get_text("devanagari"))     # Devanagari text
print(p1.translation_en)             # English translation

# Read from the oral folk Mahabharata / Pandav Katha
mahabharata = gojrilang.get_book("gojri_pandav_katha_oral")
p2 = mahabharata.get_page(2)         # Kurukshetra & Nishkama Karma counsel

# Search across all books for pastoral, epic, or ethical themes
matches = gojrilang.search_books("Chhaint")
for m in matches:
    print(f"[{m.book_id} p.{m.page_number}] {m.snippet}")

# Dynamically register custom or newly digitized manuscripts
custom_book = {
    "id": "my_manuscript",
    "title": "Fieldwork Recorded Oral Ballad",
    "author": "Tribal Elder",
    "year": 2026,
    "pages": [...]
}
gojrilang.register_book(custom_book)
```

### 8. Numerical Counting & Ordinals (0–100)

```python
# Convert integers in range [0, 100] to words
print(gojrilang.to_words(1))                           # 'hik'
print(gojrilang.to_words(20, script="perso-arabic"))   # 'ویہہ'
print(gojrilang.to_words(50, script="devanagari"))     # 'पंजाह'

# Parse number in words back to integer
print(gojrilang.parse_words("vīh"))     # 20
print(gojrilang.parse_words("پنجاہ"))   # 50

# Generate gender-agreeing ordinals (1st-100th)
print(gojrilang.ordinal_to_words(1, gender="masculine"))  # 'pehlo'
print(gojrilang.ordinal_to_words(1, gender="feminine"))   # 'pehlī'
print(gojrilang.ordinal_to_words(7, gender="masculine"))  # 'satvo'
```

### 9. Phonetics, Pronunciation & Audio Reference

```python
# Retrieve IPA phonetics, tone, and syllable count
phon = gojrilang.get_phonetics("گھوڑو")
print(phon.ipa)                # '/ɡʱoː.ɽoː/'
print(phon.phonetic_spelling)  # 'gho-ro'
print(phon.tone)               # 'rising'
print(phon.syllables)          # 2

# Retrieve audio reference metadata
audio = gojrilang.get_audio("گھوڑو")
print(audio.audio_url)
print(audio.status)            # 'not_recorded'
```

### 10. Cultural Heritage, Traditional Songs & Proverbs

`gojrilang` catalogs **33 verified cultural records** spanning:
- **Proverbs (*Akhan*)**: Traditional ethical maxims and life lessons.
- **Traditional Songs (*Lok Geet*)**: Classical *Chhaint* (heroic ballads), *Mahya* (mountain meadow couplets), *Singran Ka Geet* (pastoral caravan migration songs), *Bait* (mystical quatrains), *Lori* (cradle lullabies), *Dholak De Geet* (wedding celebrations), and *Baranmah* seasonal songs.
- **Pastoral Terminology**: Authentic transhumance concepts (*Bahak*, *Tāṇḍo*, *Dhār*, *Ḍhok*, *Chhann*, *Loī*).

```python
# List traditional songs and ballads
songs = gojrilang.list_songs()
for s in songs:
    print(f"[{s.id}] {s.title}")
    print(f"   Gojri: {s.text}")
    print(f"   English: {s.translation_en}")

# List proverbs (Akhan)
proverbs = gojrilang.list_proverbs()
for p in proverbs:
    print(f"[{p.title}] {p.text} -> '{p.translation_en}'")

# Search pastoral terminology and oral traditions
items = gojrilang.search_culture("ḍhok", category="pastoral_terms")
for item in items:
    print(f"{item.text}: {item.explanation}")
```

### 11. Verified Translation

```python
result = gojrilang.translate(
    "تسی کس طرح چھو؟",
    source="gojri",
    target="english"
)
print(result.text)        # "How are you?"
print(result.status)      # "exact_match"
print(result.confidence)  # 1.0

# Unattested sentences return informative status without hallucinating
result = gojrilang.translate(
    "Syntactic structures of unverified origin",
    source="english",
    target="gojri"
)
print(result.status)  # "not_found"
```

### 12. Dataset Validation, Import & Export

```python
# Validate candidate dataset file
report = gojrilang.validate("community_lexicon.csv", dataset_type="dictionary")
if report.is_valid:
    print(f"Validated {report.total_records} records.")
else:
    print(f"Validation errors: {report.errors}")

# Export bundled or custom datasets to JSON, JSONL, or CSV
out_path = gojrilang.export_file("exported_dict.json", dataset_name="dictionary", fmt="json")

# Import with conflict resolution ('skip', 'overwrite', or 'fail')
import_rep = gojrilang.import_file("new_words.json", target_dataset="dictionary", conflict_resolution="skip")
print(import_rep)
```

### 13. Scalable Indexed Lexicon Storage (SQLite & FTS5)

For large collections (up to 200,000+ words), `GojriLexiconDB` provides indexed B-tree lookups and FTS5 full-text search:

```python
from gojrilang import GojriLexiconDB

# Initialize or open database
db = GojriLexiconDB("gojri_lexicon.db")

# Build from verified bundled data
db.build_from_bundled_data()
print(f"Total entries: {db.count()}")

# Sub-millisecond indexed lookup & search
entry = db.lookup("گھوڑو")
results = db.search("water", language="english")

# Batch import CSV files (e.g. from community fieldwork)
count = db.import_from_csv("fieldwork_words.csv", default_source="Fieldwork 2026")
print(f"Imported {count} words.")
```

### 14. Epics, Songs, Poetry, Folktales, Folklore & Historical Knowledge

```python
import gojrilang

# Epics (Gojri Ramayana & Mahabharata passages)
chapter = gojrilang.get_epic_chapter("gojri_ramayana", 1)
print(chapter.title, len(chapter.verses))
epic_hits = gojrilang.search_epics("Janak")

# Traditional Songs Archive & Lyrics
songs = gojrilang.list_songs(category="chhaint")
lyrics = gojrilang.get_song_lyrics("SONG_CHHAINT_01", script="roman")
lyric_hits = gojrilang.search_lyrics("snow")

# Classical Poetry & Oral Folktales
poems = gojrilang.list_poems()
poem = gojrilang.get_poem("poem_larvi_tauheed")
stories = gojrilang.list_stories()
story = gojrilang.get_story("story_sohni_mahiwal")

# Riddles (Pahaṇḍi), Pastoral Customs & Historical Heritage
folklore_hits = gojrilang.search_folklore("Bahak")
hist_hits = gojrilang.search_historical_knowledge("Panjal")
```

### 15. Computational NLP, Corpus Analytics & Universal Search

```python
import gojrilang

# Tokenization, sentence splitting, POS tagging, spell check, and language ID
tokens = gojrilang.tokenize("اساں بکریاں چاریاں۔")
tagged = gojrilang.pos_tag("اساں بکریاں چاریاں۔")
spell = gojrilang.spell_check("پانیک")
lang = gojrilang.detect_language("اساں دھار تے چھوں")

# Corpus metrics & KWIC concordance
stats = gojrilang.get_corpus_statistics()
kwic = gojrilang.concordance("باہک", window=3)

# Cross-domain universal search
all_hits = gojrilang.universal_search("water", limit_per_domain=3)
```

### 16. Verification Workflow, Contributors & Audio Metadata

```python
import gojrilang

# Inspect registered contributors & audio metadata
contributors = gojrilang.list_contributors()
recordings = gojrilang.list_audio_recordings()

# Submit and review an entry in runtime workflow
sub = gojrilang.submit_entry(
    item_type="word",
    data={"word": "مکھݨ", "meaning_en": "butter"},
    contributor_id="CONTRIB_COMMUNITY_01",
    source_citation="Pir Panjal Field Notes",
)
reviewed = gojrilang.review_submission(
    sub.submission_id,
    reviewer_id="CONTRIB_JKAACL_01",
    new_status="verified",
    comments="Confirmed in JKAACL archive",
)
```

---

## Command-Line Interface (`gojri`)

The toolkit installs both `gojri` and `gojrilang` CLI executables:

```bash
# Dictionary lookup & fuzzy search
gojri lookup "گھوڑو"
gojri lookup "ghoṛo" --json
gojri search "horse" --language english
gojri dictionary lookup "گھوڑو"

# Text normalization & transliteration
gojri normalize "  پاݨی   پیو  "
gojri transliterate "گھوڑو" --from perso-arabic --to roman
gojri transliterate "ghoṛo" --from roman --to devanagari

# Grammar rules & educational explanations
gojri grammar list --category case_and_postpositions
gojri grammar show RULE_POSTPOS_01
gojri grammar explain RULE_POSTPOS_01
gojri grammar analyze "چھورے نے روٹی کھادی"

# Morphology & lemmatization
gojri morphology analyze "گھوڑیاں"
gojri morphology lemmatize "گھوڑیاں"
gojri morphology generate "ghoṛ" --category marked_masculine_noun

# Dialect profiling & variant comparison
gojri dialects list
gojri dialects show jk_poonchi
gojri dialects compare "water"

# Literature, epics, songs & folklore
gojri books list
gojri literature list
gojri epics list
gojri epics search "Janak"
gojri songs list --category chhaint
gojri songs lyrics SONG_CHHAINT_01
gojri folklore riddles
gojri folklore search "Bahak"

# Corpus analytics & NLP
gojri corpus statistics
gojri corpus concordance "باہک"
gojri nlp tokenize "اساں بکریاں چاریاں۔"
gojri nlp pos "اساں بکریاں چاریاں۔"
gojri nlp spell "پانی"

# Numerical counting, pronunciation & datasets
gojri numbers to-words 20
gojri numbers parse "vīh"
gojri numbers ordinal 1 --gender feminine
gojri pronunciation show "گھوڑو"
gojri dataset validate "my_data.json"
gojri dataset export "export.csv" --dataset dictionary --format csv
gojri export-corpus "./exported_corpus"

# Cultural heritage, translation & SQLite database
gojri culture list
gojri culture songs
gojri translate "تسی کس طرح چھو؟" --from gojri --to english
gojri db build
gojri db stats
```
---

## Supported Scripts & Orthographic Standards

1. **Extended Perso-Arabic (Urdu/Nastaliq based)**:
   - Primary script used in Jammu & Kashmir and Pakistan.
   - Includes standard retroflex letters: ٹ (`ṭ`), ڈ (`ḍ`), ڑ (`ṛ`).
   - Represents the Gojri retroflex nasal using `ݨ` (`ṇ`, U+0768) and the retroflex lateral flap using `ݪ` (`ḷ`, U+076A).
   - Utilizes `ھ` (*do-chashmi heh*) for aspirated stops (*bh, ph, th, ṭh, jh, chh, dh, ḍh, kh, gh*).

2. **Devanagari**:
   - Adapted script used primarily in Himachal Pradesh, Uttarakhand, and Indian academic studies.
   - Employs nukta characters (e.g. `ड़`, `ढ़`, `क़`, `ख़`, `ग़`, `ज़`, `फ़`) and retroflex `ळ`.

3. **Academic Roman / Latin**:
   - Phonological transcription with diacritics based on CIIL and SIL linguistic surveys (macrons for vowel length: `ā, ī, ū`; underdots for retroflex consonants: `ṭ, ḍ, ṛ, ṇ, ḷ`; tildes for nasalization: `ñ, ã`).

---

## Linguistic Evidence & Scholarly Sources

Every lexical entry, grammar rule, and proverb in this toolkit is cross-referenced with peer-reviewed linguistic scholarship:

1. **Sharma, J. C. (1982).** *Gojri Grammar*. CIIL Grammar Series No. 9. Mysore: Central Institute of Indian Languages.
2. **Rahi, Javaid (Compiler & Editor).** *Gojri Dictionary* (Multi-volume & Concise editions). Jammu: Jammu & Kashmir Academy of Art, Culture and Languages (JKAACL).
3. **Rahi, Javaid.** *Folk-Lore Dictionary of Gujjar Tribe* (2 Volumes). JKAACL.
4. **Losey, Wayne E. (2002).** *Writing Gojri: Linguistic and Sociolinguistic Constraints on a Standardized Orthography for the Gujars of South Asia*. SIL International / University of North Dakota.
5. **Grierson, George A. (1908).** *Linguistic Survey of India*, Vol. IX, Part IV (Specimens of Pahari Languages and Gujuri).

---

## Contributing

Contributions from native speakers, language researchers, and developers are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for data submission standards, verification tiers, and development guidelines.

---

## Testing

Run the automated test suite with pytest:

```bash
pytest
```

---

## Roadmap & Current Limitations

- [x] 225 verified multilingual dictionary headwords with diacritic normalization
- [x] Validated transliteration between Perso-Arabic, Devanagari, and Roman
- [x] Descriptive grammar engine (20 rules across 13 categories) and split-ergativity diagnostics
- [x] Evidence-based morphological paradigm generator (noun & habitual/future verb slots)
- [x] Oral heritage, proverbs, songs archive, riddles, poetry, and curated epic passages
- [x] Verified phrasebook translation (25 phrases + lexical fallback) with zero hallucination
- [x] Scalable SQLite / FTS5 storage (`GojriLexiconDB`) and dual CLI (`gojri` / `gojrilang`)
- [ ] Full multi-thousand-verse epic editions (currently curated Kanda/Parva passages)
- [ ] Bundled audio files and trained STT/TTS models (currently metadata & alignment schemas only)
- [ ] Persistent backend for `verification`/`contributors` workflows (currently runtime in-memory)
- [ ] Documented past/imperative verb paradigm generators & dialect-specific extensions

---

## License

This project is licensed under the [MIT License](LICENSE).
Linguistic datasets cite their original source scholars in adherence with academic attribution guidelines.

