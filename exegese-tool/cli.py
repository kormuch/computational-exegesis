"""
Exegesis Tool CLI — Interface for the Bible exegesis database.

Commands:
  sql       Free SQL query
  verse     Look up a verse (e.g. "Gen 1:1")
  conc      Concordance: search by Strong's number
  words     Word-level analysis of a verse
  tfidf     TF-IDF across books (escalation level 1)
  compare   Translation comparison of a verse
  help      Command overview
  exit      Quit
"""

import sqlite3
import sys
import os
import math
import logging
from collections import Counter
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "exegese.db")
LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Logging setup: file + console
log_file = os.path.join(LOG_DIR, f"exegese_{datetime.now().strftime('%Y%m%d')}.log")
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stderr),
    ],
)
# Console handler only shows warnings+
logging.getLogger().handlers[1].setLevel(logging.WARNING)

logger = logging.getLogger("exegese")

# Book abbreviation mapping for user input
BOOK_ABBREV = {
    "gen": 1, "genesis": 1, "1mo": 1, "1.mose": 1,
    "exo": 2, "exodus": 2, "2mo": 2, "2.mose": 2,
    "lev": 3, "levitikus": 3, "leviticus": 3, "3mo": 3, "3.mose": 3,
    "num": 4, "numeri": 4, "numbers": 4, "4mo": 4, "4.mose": 4,
    "deu": 5, "dtn": 5, "deuteronomium": 5, "deuteronomy": 5, "5mo": 5, "5.mose": 5,
    "jos": 6, "josua": 6, "joshua": 6,
    "ri": 7, "richter": 7, "judg": 7, "judges": 7,
    "rut": 8, "ruth": 8,
    "1sam": 9, "1.samuel": 9, "1samuel": 9,
    "2sam": 10, "2.samuel": 10, "2samuel": 10,
    "1kön": 11, "1.könige": 11, "1koe": 11, "1ki": 11, "1kings": 11,
    "2kön": 12, "2.könige": 12, "2koe": 12, "2ki": 12, "2kings": 12,
    "1chr": 13, "1.chronik": 13, "1chronicles": 13,
    "2chr": 14, "2.chronik": 14, "2chronicles": 14,
    "esr": 15, "esra": 15, "ezra": 15,
    "neh": 16, "nehemia": 16, "nehemiah": 16,
    "est": 17, "ester": 17, "esther": 17,
    "hi": 18, "hiob": 18, "ijob": 18, "job": 18,
    "ps": 19, "psalm": 19, "psalmen": 19, "psalms": 19,
    "spr": 20, "sprüche": 20, "spruche": 20, "prov": 20, "proverbs": 20,
    "pred": 21, "prediger": 21, "koh": 21, "kohelet": 21, "ecc": 21, "ecclesiastes": 21,
    "hld": 22, "hohelied": 22, "song": 22, "sng": 22,
    "jes": 23, "jesaja": 23, "isa": 23, "isaiah": 23,
    "jer": 24, "jeremia": 24, "jeremiah": 24,
    "klgl": 25, "klagelieder": 25, "lam": 25, "lamentations": 25,
    "hes": 26, "hesekiel": 26, "ez": 26, "ezechiel": 26, "ezk": 26, "ezekiel": 26,
    "dan": 27, "daniel": 27,
    "hos": 28, "hosea": 28,
    "joel": 29, "jol": 29,
    "am": 30, "amos": 30,
    "ob": 31, "obadja": 31, "oba": 31, "obadiah": 31,
    "jon": 32, "jona": 32, "jonah": 32,
    "mi": 33, "micha": 33, "mic": 33, "micah": 33,
    "nah": 34, "nahum": 34,
    "hab": 35, "habakuk": 35, "habakkuk": 35,
    "zef": 36, "zefanja": 36, "zep": 36, "zephaniah": 36,
    "hag": 37, "haggai": 37,
    "sach": 38, "sacharja": 38, "zec": 38, "zechariah": 38,
    "mal": 39, "maleachi": 39, "malachi": 39,
    "mt": 40, "matt": 40, "matthäus": 40, "matthaus": 40, "mat": 40, "matthew": 40,
    "mk": 41, "markus": 41, "mrk": 41, "mark": 41,
    "lk": 42, "lukas": 42, "luk": 42, "luke": 42,
    "joh": 43, "johannes": 43, "jhn": 43, "john": 43,
    "apg": 44, "apostelgeschichte": 44, "act": 44, "acts": 44,
    "röm": 45, "roem": 45, "römer": 45, "rom": 45, "romans": 45,
    "1kor": 46, "1.korinther": 46, "1cor": 46, "1corinthians": 46,
    "2kor": 47, "2.korinther": 47, "2cor": 47, "2corinthians": 47,
    "gal": 48, "galater": 48, "galatians": 48,
    "eph": 49, "epheser": 49, "ephesians": 49,
    "phil": 50, "philipper": 50, "philippians": 50, "php": 50,
    "kol": 51, "kolosser": 51, "col": 51, "colossians": 51,
    "1thess": 52, "1.thessalonicher": 52, "1th": 52, "1thessalonians": 52,
    "2thess": 53, "2.thessalonicher": 53, "2th": 53, "2thessalonians": 53,
    "1tim": 54, "1.timotheus": 54, "1timothy": 54,
    "2tim": 55, "2.timotheus": 55, "2timothy": 55,
    "tit": 56, "titus": 56,
    "phlm": 57, "philemon": 57, "phm": 57,
    "hebr": 58, "hebräer": 58, "heb": 58, "hebrews": 58,
    "jak": 59, "jakobus": 59, "jas": 59, "james": 59,
    "1petr": 60, "1.petrus": 60, "1pt": 60, "1pet": 60, "1peter": 60,
    "2petr": 61, "2.petrus": 61, "2pt": 61, "2pet": 61, "2peter": 61,
    "1joh": 62, "1.johannes": 62, "1jn": 62, "1john": 62,
    "2joh": 63, "2.johannes": 63, "2jn": 63, "2john": 63,
    "3joh": 64, "3.johannes": 64, "3jn": 64, "3john": 64,
    "jud": 65, "judas": 65, "jude": 65,
    "offb": 66, "offenbarung": 66, "apk": 66, "rev": 66, "revelation": 66,
}


def get_db():
    logger.info("Connecting to database: %s", DB_PATH)
    db = sqlite3.connect(DB_PATH)
    logger.info("Database connection established")
    return db


def parse_ref(ref_str):
    """Parse 'Gen 1:1' or 'Gen 1' into (book_id, chapter, verse_or_None)."""
    parts = ref_str.strip().split()
    if not parts:
        logger.debug("parse_ref: empty input")
        return None, None, None

    book_str = parts[0].lower().rstrip(".")
    book_id = BOOK_ABBREV.get(book_str)

    if book_id is None:
        # Try with number prefix: "1 samuel" -> "1samuel"
        if len(parts) > 1:
            combined = (parts[0] + parts[1]).lower()
            book_id = BOOK_ABBREV.get(combined)
            if book_id is not None:
                parts = parts[1:]
        if book_id is None:
            logger.warning("parse_ref: unknown book abbreviation '%s'", parts[0])
            print(f"  Unknown book: {parts[0]}")
            return None, None, None

    chapter, verse = None, None
    if len(parts) > 1:
        cv = parts[1]
        if ":" in cv:
            c, v = cv.split(":", 1)
            chapter = int(c)
            verse = int(v)
        elif "," in cv:
            c, v = cv.split(",", 1)
            chapter = int(c)
            verse = int(v)
        else:
            chapter = int(cv)
            if len(parts) > 2:
                verse = int(parts[2])

    logger.debug("parse_ref: '%s' -> book_id=%s, chapter=%s, verse=%s",
                 ref_str, book_id, chapter, verse)
    return book_id, chapter, verse


def cmd_verse(db, args):
    """Look up a verse or chapter."""
    if not args:
        print("  Usage: verse Gen 1:1")
        return

    book_id, chapter, verse = parse_ref(args)
    if book_id is None:
        return

    cur = db.cursor()
    if verse is not None:
        logger.info("Looking up verse: book=%d, ch=%d, v=%d", book_id, chapter, verse)
        rows = cur.execute("""
            SELECT b.name, v.chapter, v.verse, v.text_luther, v.text_kjv,
                   v.text_original, v.text_he, v.text_translit
            FROM verses v JOIN books b ON v.book_id = b.id
            WHERE v.book_id = ? AND v.chapter = ? AND v.verse = ?
        """, (book_id, chapter, verse)).fetchall()
    elif chapter is not None:
        logger.info("Looking up chapter: book=%d, ch=%d", book_id, chapter)
        rows = cur.execute("""
            SELECT b.name, v.chapter, v.verse, v.text_luther, v.text_kjv,
                   v.text_original, v.text_he, v.text_translit
            FROM verses v JOIN books b ON v.book_id = b.id
            WHERE v.book_id = ? AND v.chapter = ?
            ORDER BY v.verse
        """, (book_id, chapter)).fetchall()
    else:
        print("  Please specify a chapter: verse Gen 1")
        return

    if not rows:
        logger.warning("No results for book=%d, ch=%s, v=%s", book_id, chapter, verse)
        print("  Not found.")
        return

    logger.info("Found %d verse(s)", len(rows))
    for row in rows:
        name, ch, vs, luther, kjv, original, he, translit = row
        print(f"\n  {name} {ch}:{vs}")
        if luther:
            print(f"  Luther:  {luther}")
        if kjv:
            print(f"  KJV:     {kjv}")
        if he:
            print(f"  Hebrew:  {he}")
        if original and not he:
            print(f"  Greek:   {original}")
        if translit:
            print(f"  Transl:  {translit}")


def cmd_words(db, args):
    """Word-level analysis of a verse."""
    if not args:
        print("  Usage: words Gen 1:1")
        return

    book_id, chapter, verse = parse_ref(args)
    if book_id is None or verse is None:
        print("  Please specify a verse: words Gen 1:1")
        return

    logger.info("Word analysis: book=%d, ch=%d, v=%d", book_id, chapter, verse)

    rows = db.execute("""
        SELECT w.position, w.word_original, w.lemma, w.morphology,
               w.strongs_nr, w.language
        FROM words w JOIN verses v ON w.verse_id = v.id
        WHERE v.book_id = ? AND v.chapter = ? AND v.verse = ?
        ORDER BY w.position
    """, (book_id, chapter, verse)).fetchall()

    if not rows:
        logger.warning("No word data for book=%d, ch=%d, v=%d", book_id, chapter, verse)
        print("  No word data found.")
        return

    lang = rows[0][5]
    label = "Hebrew" if lang == "he" else "Greek"
    logger.info("Found %d words (%s)", len(rows), label)

    print(f"\n  Language: {label}")
    print(f"  {'#':>3s}  {'Word':<22s} {'Lemma':<22s} {'Morphology':<15s} Strongs")
    print(f"  {'─'*3}  {'─'*22} {'─'*22} {'─'*15} {'─'*15}")

    for pos, word, lemma, morph, strongs, lang in rows:
        print(f"  {pos:3d}  {(word or ''):<22s} {(lemma or ''):<22s} {(morph or ''):<15s} {strongs or ''}")


def cmd_conc(db, args):
    """Concordance: search by Strong's number."""
    if not args:
        print("  Usage: conc H7225  (or G2424)")
        return

    strongs = args.strip().upper()
    logger.info("Concordance search: %s", strongs)

    rows = db.execute("""
        SELECT b.name, v.chapter, v.verse, w.word_original, w.morphology,
               v.text_luther
        FROM words w
        JOIN verses v ON w.verse_id = v.id
        JOIN books b ON v.book_id = b.id
        WHERE w.strongs_nr LIKE ?
        ORDER BY v.book_id, v.chapter, v.verse
    """, (f"%{strongs}%",)).fetchall()

    if not rows:
        logger.info("No results for Strong's %s", strongs)
        print(f"  No results for {strongs}.")
        return

    logger.info("Concordance: %d occurrences of %s", len(rows), strongs)
    print(f"\n  {len(rows)} occurrences of {strongs}:\n")

    shown = 0
    for name, ch, vs, word, morph, luther in rows:
        print(f"  {name} {ch}:{vs}  {word or '':<20s} {morph or '':<15s}")
        if luther:
            truncated = luther[:100] + ("..." if len(luther or "") > 100 else "")
            print(f"    -> {truncated}")
        shown += 1
        if shown >= 50:
            remaining = len(rows) - 50
            logger.info("Output truncated: %d more results not shown", remaining)
            print(f"\n  ... and {remaining} more. Output truncated.")
            break


def cmd_compare(db, args):
    """Translation comparison of a verse."""
    if not args:
        print("  Usage: compare Gen 1:1")
        return

    book_id, chapter, verse = parse_ref(args)
    if book_id is None or verse is None:
        print("  Please specify a verse: compare Gen 1:1")
        return

    logger.info("Translation comparison: book=%d, ch=%d, v=%d", book_id, chapter, verse)

    row = db.execute("""
        SELECT b.name, v.text_luther, v.text_kjv, v.text_he, v.text_original
        FROM verses v JOIN books b ON v.book_id = b.id
        WHERE v.book_id = ? AND v.chapter = ? AND v.verse = ?
    """, (book_id, chapter, verse)).fetchone()

    if not row:
        print("  Not found.")
        return

    name, luther, kjv, he, gr = row
    print(f"\n  {name} {chapter}:{verse}\n")

    if he:
        print(f"  Hebrew:   {he}")
    if gr:
        print(f"  Greek:    {gr}")
    if luther:
        print(f"  Luther:   {luther}")
    if kjv:
        print(f"  KJV:      {kjv}")


def cmd_tfidf(db, args):
    """TF-IDF: statistically overrepresented words in a book vs. entire corpus."""
    if not args:
        print("  Usage: tfidf Gen       (entire book)")
        print("         tfidf Gen 1-11  (chapter range)")
        return

    parts = args.strip().split()
    book_str = parts[0].lower().rstrip(".")
    book_id = BOOK_ABBREV.get(book_str)
    if book_id is None:
        print(f"  Unknown book: {parts[0]}")
        return

    ch_start, ch_end = None, None
    if len(parts) > 1 and "-" in parts[1]:
        ch_start, ch_end = map(int, parts[1].split("-"))
    elif len(parts) > 1:
        ch_start = ch_end = int(parts[1])

    book_name = db.execute("SELECT name FROM books WHERE id = ?", (book_id,)).fetchone()[0]
    testament = db.execute("SELECT testament FROM books WHERE id = ?", (book_id,)).fetchone()[0]
    lang = "he" if testament == "AT" else "gr"

    scope = f"{book_name} {ch_start}-{ch_end}" if ch_start else book_name
    logger.info("TF-IDF analysis: %s (lang=%s, testament=%s)", scope, lang, testament)

    # Count words in target book/chapters (use Strong's as term)
    if ch_start is not None:
        target_words = db.execute("""
            SELECT w.strongs_nr FROM words w
            JOIN verses v ON w.verse_id = v.id
            WHERE v.book_id = ? AND v.chapter BETWEEN ? AND ? AND w.language = ?
              AND w.strongs_nr IS NOT NULL AND w.strongs_nr != ''
        """, (book_id, ch_start, ch_end, lang)).fetchall()
    else:
        target_words = db.execute("""
            SELECT w.strongs_nr FROM words w
            JOIN verses v ON w.verse_id = v.id
            WHERE v.book_id = ? AND w.language = ?
              AND w.strongs_nr IS NOT NULL AND w.strongs_nr != ''
        """, (book_id, lang)).fetchall()

    if not target_words:
        logger.warning("No word data found for %s", scope)
        print("  No word data found.")
        return

    # Term frequency in target
    tf_raw = Counter()
    for (s,) in target_words:
        for term in s.split(";"):
            term = term.strip()
            if term:
                tf_raw[term] += 1

    total_terms = sum(tf_raw.values())
    tf = {term: count / total_terms for term, count in tf_raw.items()}
    logger.info("TF-IDF: %d unique terms, %d total tokens in %s", len(tf), total_terms, scope)

    # Document frequency: how many books contain each term
    all_books = db.execute("SELECT COUNT(*) FROM books WHERE testament = ?",
                           (testament,)).fetchone()[0]
    logger.debug("Total books in %s: %d", testament, all_books)

    df = {}
    for term in tf:
        count = db.execute("""
            SELECT COUNT(DISTINCT v.book_id) FROM words w
            JOIN verses v ON w.verse_id = v.id
            JOIN books b ON v.book_id = b.id
            WHERE w.strongs_nr LIKE ? AND b.testament = ?
        """, (f"%{term}%", testament)).fetchone()[0]
        df[term] = count

    # TF-IDF calculation
    tfidf = {}
    for term in tf:
        idf = math.log(all_books / (1 + df.get(term, 0)))
        tfidf[term] = tf[term] * idf

    ranked = sorted(tfidf.items(), key=lambda x: -x[1])
    logger.info("TF-IDF complete: top term = %s (score=%.4f)",
                ranked[0][0] if ranked else "N/A",
                ranked[0][1] if ranked else 0)

    print(f"\n  TF-IDF for {scope} ({lang.upper()}, {total_terms} tokens)")
    print(f"  Top terms (overrepresented vs. {testament}):\n")
    print(f"  {'Strongs':<12s} {'TF-IDF':>8s} {'Freq':>5s} {'In books':>8s}  Word")
    print(f"  {'─'*12} {'─'*8} {'─'*5} {'─'*8}  {'─'*20}")

    for term, score in ranked[:30]:
        if score <= 0:
            continue

        sample = db.execute("""
            SELECT w.word_original FROM words w
            WHERE w.strongs_nr LIKE ? LIMIT 1
        """, (f"%{term}%",)).fetchone()
        word = sample[0] if sample else ""

        print(f"  {term:<12s} {score:8.4f} {tf_raw[term]:5d} {df.get(term, 0):8d}  {word}")


def cmd_sql(db, args):
    """Free SQL query."""
    if not args:
        print("  Enter SQL query:")
        args = input("  SQL> ").strip()

    if not args:
        return

    logger.info("SQL query: %s", args[:200])

    try:
        cur = db.execute(args)
        rows = cur.fetchall()

        if not rows:
            print("  No results.")
            logger.info("SQL query returned 0 rows")
            return

        headers = [d[0] for d in cur.description] if cur.description else []
        logger.info("SQL query returned %d rows, %d columns", len(rows), len(headers))

        if headers:
            print("  " + " | ".join(f"{h:<20s}" for h in headers))
            print("  " + " | ".join("─" * 20 for _ in headers))

        for row in rows[:100]:
            print("  " + " | ".join(f"{str(v):<20s}" for v in row))

        if len(rows) > 100:
            remaining = len(rows) - 100
            logger.info("SQL output truncated: %d more rows not shown", remaining)
            print(f"\n  ... {remaining} more rows not shown.")

    except Exception as e:
        logger.error("SQL error: %s", e, exc_info=True)
        print(f"  Error: {e}")


def cmd_help(db, args):
    """Command overview."""
    print("""
  ╔══════════════════════════════════════════════════════════════╗
  ║  Exegesis Tool — Commands                                  ║
  ╠══════════════════════════════════════════════════════════════╣
  ║                                                            ║
  ║  verse   Gen 1:1       Look up a verse                     ║
  ║  verse   Gen 1         Entire chapter                      ║
  ║  words   Gen 1:1       Word-by-word analysis               ║
  ║  conc    H7225         Concordance (Strong's search)       ║
  ║  compare Gen 1:1       Translation comparison              ║
  ║  tfidf   Gen           TF-IDF entire book                  ║
  ║  tfidf   Gen 1-11      TF-IDF chapter range                ║
  ║  sql                   Free SQL query                      ║
  ║  help                  This overview                       ║
  ║  exit                  Quit                                ║
  ║                                                            ║
  ║  Books: Gen, Exo, Ps, Isa, Mt, John, Rom, Rev, ...        ║
  ║  Also:  1.Mose, 1Sam, Hld, Klgl, Apg, Offb, ...          ║
  ╚══════════════════════════════════════════════════════════════╝
    """)


COMMANDS = {
    "verse": cmd_verse,
    "vers": cmd_verse,
    "v": cmd_verse,
    "words": cmd_words,
    "woerter": cmd_words,
    "w": cmd_words,
    "conc": cmd_conc,
    "concordance": cmd_conc,
    "konk": cmd_conc,
    "k": cmd_conc,
    "compare": cmd_compare,
    "vgl": cmd_compare,
    "tfidf": cmd_tfidf,
    "sql": cmd_sql,
    "help": cmd_help,
    "hilfe": cmd_help,
    "h": cmd_help,
    "?": cmd_help,
}


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")

    logger.info("=" * 60)
    logger.info("Exegesis Tool starting")
    logger.info("Python %s", sys.version)
    logger.info("Database: %s", DB_PATH)

    if not os.path.exists(DB_PATH):
        logger.error("Database not found: %s", DB_PATH)
        print(f"Database not found: {DB_PATH}")
        print("Run build_db.py first.")
        sys.exit(1)

    db = get_db()

    try:
        verse_count = db.execute("SELECT COUNT(*) FROM verses").fetchone()[0]
        word_count = db.execute("SELECT COUNT(*) FROM words").fetchone()[0]
        book_count = db.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        he_words = db.execute("SELECT COUNT(*) FROM words WHERE language = 'he'").fetchone()[0]
        gr_words = db.execute("SELECT COUNT(*) FROM words WHERE language = 'gr'").fetchone()[0]
    except Exception as e:
        logger.error("Failed to read database stats: %s", e, exc_info=True)
        print(f"Error reading database: {e}")
        sys.exit(1)

    logger.info("Database loaded: %d books, %d verses, %d words (HE=%d, GR=%d)",
                book_count, verse_count, word_count, he_words, gr_words)
    logger.info("Log file: %s", log_file)

    print(f"""
  ┌──────────────────────────────────────────────┐
  │  Exegesis Tool                               │
  │  {verse_count} verses | {word_count} words{' ' * max(0, 22 - len(str(verse_count)) - len(str(word_count)))}│
  │  Type 'help' for command overview            │
  │  Log: {os.path.basename(log_file):<38s} │
  └──────────────────────────────────────────────┘
    """)

    while True:
        try:
            line = input("exegesis> ").strip()
        except (EOFError, KeyboardInterrupt):
            logger.info("Session ended (EOF/interrupt)")
            print()
            break

        if not line:
            continue

        if line.lower() in ("exit", "quit", "q"):
            logger.info("Session ended (user quit)")
            break

        logger.info("Command: %s", line)

        parts = line.split(None, 1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        handler = COMMANDS.get(cmd)
        if handler:
            try:
                handler(db, args)
            except Exception as e:
                logger.error("Command '%s' failed: %s", line, e, exc_info=True)
                print(f"  Error: {e}")
                print(f"  (Details in log: {log_file})")
        else:
            # Maybe they typed a reference directly: "Gen 1:1"
            book_id, chapter, verse = parse_ref(line)
            if book_id is not None and chapter is not None:
                try:
                    cmd_verse(db, line)
                except Exception as e:
                    logger.error("Verse lookup failed: %s", e, exc_info=True)
                    print(f"  Error: {e}")
            else:
                logger.warning("Unknown command: %s", cmd)
                print(f"  Unknown command: {cmd}. Type 'help'.")

        print()

    db.close()
    logger.info("Database connection closed. Goodbye.")


if __name__ == "__main__":
    main()
