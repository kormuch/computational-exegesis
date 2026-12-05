"""
Build the exegesis database from source SQLite files + STEPBible data.
Merges KJV, Luther 1912, Hebrew OT (TAHOT) and Greek NT (TAGNT).
"""

import sqlite3
import os
import re
import glob
import sys

# Fix Windows console encoding for Hebrew/Greek output
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
DB_PATH = os.path.join(DATA_DIR, "exegese.db")
STEP_DIR = os.path.join(DATA_DIR, "stepbible", "Translators Amalgamated OT+NT")

# Book names mapping (book integer -> name)
BOOK_NAMES = {
    1: "Genesis", 2: "Exodus", 3: "Leviticus", 4: "Numbers", 5: "Deuteronomy",
    6: "Joshua", 7: "Judges", 8: "Ruth", 9: "1 Samuel", 10: "2 Samuel",
    11: "1 Kings", 12: "2 Kings", 13: "1 Chronicles", 14: "2 Chronicles",
    15: "Ezra", 16: "Nehemiah", 17: "Esther", 18: "Job", 19: "Psalms",
    20: "Proverbs", 21: "Ecclesiastes", 22: "Song of Solomon", 23: "Isaiah", 24: "Jeremiah",
    25: "Lamentations", 26: "Ezekiel", 27: "Daniel", 28: "Hosea", 29: "Joel",
    30: "Amos", 31: "Obadiah", 32: "Jonah", 33: "Micah", 34: "Nahum",
    35: "Habakkuk", 36: "Zephaniah", 37: "Haggai", 38: "Zechariah", 39: "Malachi",
    40: "Matthew", 41: "Mark", 42: "Luke", 43: "John", 44: "Acts",
    45: "Romans", 46: "1 Corinthians", 47: "2 Corinthians", 48: "Galatians",
    49: "Ephesians", 50: "Philippians", 51: "Colossians", 52: "1 Thessalonians",
    53: "2 Thessalonians", 54: "1 Timothy", 55: "2 Timothy", 56: "Titus",
    57: "Philemon", 58: "Hebrews", 59: "James", 60: "1 Peter",
    61: "2 Peter", 62: "1 John", 63: "2 John", 64: "3 John",
    65: "Jude", 66: "Revelation",
}

TESTAMENT = {b: "OT" if b <= 39 else "NT" for b in range(1, 67)}

# STEPBible book abbreviations -> book_id
STEP_BOOK_MAP = {
    # OT
    "Gen": 1, "Exo": 2, "Lev": 3, "Num": 4, "Deu": 5,
    "Jos": 6, "Jdg": 7, "Rut": 8, "1Sa": 9, "2Sa": 10,
    "1Ki": 11, "2Ki": 12, "1Ch": 13, "2Ch": 14,
    "Ezr": 15, "Neh": 16, "Est": 17, "Job": 18, "Psa": 19,
    "Pro": 20, "Ecc": 21, "Sng": 22, "Isa": 23, "Jer": 24,
    "Lam": 25, "Ezk": 26, "Dan": 27, "Hos": 28, "Jol": 29,
    "Amo": 30, "Oba": 31, "Jon": 32, "Mic": 33, "Nah": 34,
    "Hab": 35, "Zep": 36, "Hag": 37, "Zec": 38, "Mal": 39,
    # NT
    "Mat": 40, "Mrk": 41, "Luk": 42, "Jhn": 43, "Act": 44,
    "Rom": 45, "1Co": 46, "2Co": 47, "Gal": 48,
    "Eph": 49, "Php": 50, "Col": 51, "1Th": 52,
    "2Th": 53, "1Ti": 54, "2Ti": 55, "Tit": 56,
    "Phm": 57, "Heb": 58, "Jas": 59, "1Pe": 60,
    "2Pe": 61, "1Jn": 62, "2Jn": 63, "3Jn": 64,
    "Jud": 65, "Rev": 66,
}

# Regex for parsing STEPBible reference: Book.Chapter.Verse#Position=TextType
REF_PATTERN = re.compile(r'^(\w+)\.(\d+)\.(\d+)#(\d+)=(.+)$')


def parse_tahot_files(cur):
    """Parse Hebrew OT files from STEPBible TAHOT."""
    files = sorted(glob.glob(os.path.join(STEP_DIR, "TAHOT *.txt")))
    word_count = 0
    verse_texts = {}  # (book_id, chapter, verse) -> (hebrew_words, translit_words)

    for fpath in files:
        with open(fpath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith(("=", "\t", "TAHOT", "(")):
                    continue

                parts = line.split("\t")
                if len(parts) < 6:
                    continue

                m = REF_PATTERN.match(parts[0])
                if not m:
                    continue

                book_abbr, chapter, verse, position, text_type = m.groups()
                book_id = STEP_BOOK_MAP.get(book_abbr)
                if book_id is None:
                    continue

                # Only use main text (L=Leningrad, Q=Qere, R=Restored)
                if not any(c in text_type for c in "LQR"):
                    continue

                chapter = int(chapter)
                verse = int(verse)
                position = int(position)

                hebrew = parts[1].replace("\\", "").strip()  # remove punctuation markers
                translit = parts[2] if len(parts) > 2 else ""
                strongs = parts[4] if len(parts) > 4 else ""
                morphology = parts[5] if len(parts) > 5 else ""

                # Extract root Strong's number from {H1234A} format
                strongs_clean = re.findall(r'H\d+\w?', strongs)
                strongs_str = ";".join(strongs_clean) if strongs_clean else strongs

                # Get verse_id
                cur.execute(
                    "SELECT id FROM verses WHERE book_id = ? AND chapter = ? AND verse = ?",
                    (book_id, chapter, verse),
                )
                row = cur.fetchone()
                if not row:
                    continue
                verse_id = row[0]

                # Insert word
                cur.execute(
                    """INSERT INTO words (verse_id, position, word_original, lemma,
                       morphology, strongs_nr, language) VALUES (?, ?, ?, ?, ?, ?, 'he')""",
                    (verse_id, position, hebrew, None, morphology, strongs_str),
                )
                word_count += 1

                # Collect for verse-level text
                key = (book_id, chapter, verse)
                if key not in verse_texts:
                    verse_texts[key] = ([], [])
                verse_texts[key][0].append(hebrew)
                verse_texts[key][1].append(translit)

    # Update verse-level Hebrew text and transliteration
    for (book_id, chapter, verse), (he_words, tr_words) in verse_texts.items():
        cur.execute(
            "UPDATE verses SET text_he = ?, text_translit = ? WHERE book_id = ? AND chapter = ? AND verse = ?",
            (" ".join(he_words), " ".join(tr_words), book_id, chapter, verse),
        )

    return word_count


def parse_tagnt_files(cur):
    """Parse Greek NT files from STEPBible TAGNT."""
    files = sorted(glob.glob(os.path.join(STEP_DIR, "TAGNT *.txt")))
    word_count = 0
    verse_texts = {}  # (book_id, chapter, verse) -> greek_words

    for fpath in files:
        with open(fpath, "r", encoding="utf-8-sig") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith(("=", "\t", "TAGNT", "(")):
                    continue

                parts = line.split("\t")
                if len(parts) < 5:
                    continue

                m = REF_PATTERN.match(parts[0])
                if not m:
                    continue

                book_abbr, chapter, verse, position, text_type = m.groups()
                book_id = STEP_BOOK_MAP.get(book_abbr)
                if book_id is None:
                    continue

                # Only use main text types containing N (Nestle-Aland) or K (Traditional)
                if not any(c in text_type for c in "NK"):
                    continue

                chapter = int(chapter)
                verse = int(verse)
                position = int(position)

                # Greek word: "Βίβλος (Biblos)" -> extract Greek part
                greek_field = parts[1].strip()
                greek_match = re.match(r'^([^\(]+)', greek_field)
                greek = greek_match.group(1).strip() if greek_match else greek_field

                # Transliteration from parentheses
                translit_match = re.search(r'\(([^)]+)\)', greek_field)
                translit = translit_match.group(1) if translit_match else ""

                # Strong's + morphology: "G0976=N-NSF"
                strongs_morph = parts[3] if len(parts) > 3 else ""
                sm_parts = strongs_morph.split("=", 1)
                strongs_str = sm_parts[0] if sm_parts else ""
                morphology = sm_parts[1] if len(sm_parts) > 1 else ""

                # Lemma: "βίβλος=book" -> extract lemma
                lemma_field = parts[4] if len(parts) > 4 else ""
                lemma = lemma_field.split("=")[0] if lemma_field else ""

                # Get verse_id
                cur.execute(
                    "SELECT id FROM verses WHERE book_id = ? AND chapter = ? AND verse = ?",
                    (book_id, chapter, verse),
                )
                row = cur.fetchone()
                if not row:
                    continue
                verse_id = row[0]

                cur.execute(
                    """INSERT INTO words (verse_id, position, word_original, lemma,
                       morphology, strongs_nr, language) VALUES (?, ?, ?, ?, ?, ?, 'gr')""",
                    (verse_id, position, greek, lemma, morphology, strongs_str),
                )
                word_count += 1

                key = (book_id, chapter, verse)
                if key not in verse_texts:
                    verse_texts[key] = []
                verse_texts[key].append(greek)

    # Update verse-level Greek text
    for (book_id, chapter, verse), gr_words in verse_texts.items():
        cur.execute(
            "UPDATE verses SET text_original = ? WHERE book_id = ? AND chapter = ? AND verse = ?",
            (" ".join(gr_words), book_id, chapter, verse),
        )

    return word_count


def build():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    # Create schema
    cur.executescript("""
        CREATE TABLE books (
            id          INTEGER PRIMARY KEY,
            name        TEXT NOT NULL,
            testament   TEXT NOT NULL  -- 'OT' or 'NT'
        );

        CREATE TABLE verses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id     INTEGER NOT NULL REFERENCES books(id),
            chapter     INTEGER NOT NULL,
            verse       INTEGER NOT NULL,
            text_original TEXT,
            text_translit TEXT,
            text_he     TEXT,
            text_luther TEXT,
            text_kjv    TEXT,
            UNIQUE(book_id, chapter, verse)
        );

        CREATE TABLE words (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            verse_id    INTEGER NOT NULL REFERENCES verses(id),
            position    INTEGER NOT NULL,
            word_original TEXT,
            lemma       TEXT,
            morphology  TEXT,
            strongs_nr  TEXT,
            language    TEXT NOT NULL  -- 'he' or 'gr'
        );

        CREATE INDEX idx_verses_book ON verses(book_id);
        CREATE INDEX idx_verses_ref ON verses(book_id, chapter, verse);
        CREATE INDEX idx_words_verse ON words(verse_id);
        CREATE INDEX idx_words_strongs ON words(strongs_nr);
        CREATE INDEX idx_words_lemma ON words(lemma);
        CREATE INDEX idx_words_lang ON words(language);
    """)

    # Insert books
    for book_id, name in BOOK_NAMES.items():
        cur.execute(
            "INSERT INTO books (id, name, testament) VALUES (?, ?, ?)",
            (book_id, name, TESTAMENT[book_id]),
        )

    # Load Luther 1912
    print("Importiere Luther 1912...")
    luther = sqlite3.connect(os.path.join(DATA_DIR, "luther1912.sqlite"))
    luther_verses = luther.execute("SELECT book, chapter, verse, text FROM verses").fetchall()
    luther.close()
    for book, chapter, verse, text in luther_verses:
        cur.execute(
            "INSERT INTO verses (book_id, chapter, verse, text_luther) VALUES (?, ?, ?, ?)",
            (book, chapter, verse, text),
        )
    print(f"  {len(luther_verses)} Verse")

    # Load KJV
    print("Importiere KJV...")
    kjv = sqlite3.connect(os.path.join(DATA_DIR, "kjv.sqlite"))
    kjv_verses = kjv.execute("SELECT book, chapter, verse, text FROM verses").fetchall()
    kjv.close()
    matched = 0
    for book, chapter, verse, text in kjv_verses:
        cur.execute(
            "UPDATE verses SET text_kjv = ? WHERE book_id = ? AND chapter = ? AND verse = ?",
            (text, book, chapter, verse),
        )
        if cur.rowcount:
            matched += 1
    print(f"  {matched} Verse zugeordnet")

    db.commit()

    # Load Hebrew OT (TAHOT)
    print("Importiere Hebräisch (TAHOT)...")
    he_words = parse_tahot_files(cur)
    print(f"  {he_words} Wörter")
    db.commit()

    # Load Greek NT (TAGNT)
    print("Importiere Griechisch (TAGNT)...")
    gr_words = parse_tagnt_files(cur)
    print(f"  {gr_words} Wörter")
    db.commit()

    # Stats
    cur.execute("SELECT COUNT(*) FROM verses")
    total_v = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM verses WHERE text_he IS NOT NULL")
    he_v = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM verses WHERE text_original IS NOT NULL")
    gr_v = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM words")
    total_w = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM words WHERE language = 'he'")
    he_w = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM words WHERE language = 'gr'")
    gr_w = cur.fetchone()[0]

    print(f"\n=== Datenbank erstellt: {DB_PATH} ===")
    print(f"  Verse gesamt:      {total_v}")
    print(f"  Verse mit Hebräisch: {he_v}")
    print(f"  Verse mit Griechisch: {gr_v}")
    print(f"  Wörter gesamt:     {total_w}")
    print(f"  Wörter Hebräisch:  {he_w}")
    print(f"  Wörter Griechisch: {gr_w}")

    # Sample: Genesis 1:1
    print("\n--- Genesis 1:1 ---")
    row = cur.execute(
        """SELECT v.text_luther, v.text_kjv, v.text_he, v.text_translit
           FROM verses v WHERE v.book_id = 1 AND v.chapter = 1 AND v.verse = 1"""
    ).fetchone()
    if row:
        print(f"  Luther:    {row[0]}")
        print(f"  KJV:       {row[1]}")
        print(f"  Hebräisch: {row[2]}")
        print(f"  Translit:  {row[3]}")

    print("\n  Wörter:")
    for w in cur.execute(
        """SELECT w.position, w.word_original, w.morphology, w.strongs_nr
           FROM words w JOIN verses v ON w.verse_id = v.id
           WHERE v.book_id = 1 AND v.chapter = 1 AND v.verse = 1
           ORDER BY w.position"""
    ).fetchall():
        print(f"    #{w[0]:02d} {w[1]:<20s} {w[2]:<15s} {w[3]}")

    # Sample: Matthew 1:1
    print("\n--- Matthäus 1:1 ---")
    row = cur.execute(
        """SELECT v.text_luther, v.text_kjv, v.text_original
           FROM verses v WHERE v.book_id = 40 AND v.chapter = 1 AND v.verse = 1"""
    ).fetchone()
    if row:
        print(f"  Luther:      {row[0]}")
        print(f"  KJV:         {row[1]}")
        print(f"  Griechisch:  {row[2]}")

    print("\n  Wörter:")
    for w in cur.execute(
        """SELECT w.position, w.word_original, w.lemma, w.morphology, w.strongs_nr
           FROM words w JOIN verses v ON w.verse_id = v.id
           WHERE v.book_id = 40 AND v.chapter = 1 AND v.verse = 1
           ORDER BY w.position"""
    ).fetchall():
        print(f"    #{w[0]:02d} {w[1]:<20s} {w[2]:<20s} {w[3]:<10s} {w[4]}")

    db.close()


if __name__ == "__main__":
    build()
