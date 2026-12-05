"""
Exegesis Tool — Web Dashboard
Run with: python app.py
Open: http://localhost:5000
"""

import sqlite3
import os
import sys
import json
import math
import logging
from collections import Counter
from datetime import datetime

from flask import Flask, render_template_string, request, jsonify

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "exegese.db")
VIEWS_PATH = os.path.join(os.path.dirname(__file__), "data", "views.json")
LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

log_file = os.path.join(LOG_DIR, f"exegese_{datetime.now().strftime('%Y%m%d')}.log")
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stderr),
    ],
)
logging.getLogger().handlers[1].setLevel(logging.INFO)
logger = logging.getLogger("exegese")

app = Flask(__name__)


# ── Database ──────────────────────────────────────────────────

def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db


def get_books():
    db = get_db()
    rows = db.execute("SELECT id, name, testament FROM books ORDER BY id").fetchall()
    db.close()
    return [dict(r) for r in rows]


def get_chapters(book_id):
    db = get_db()
    rows = db.execute(
        "SELECT DISTINCT chapter FROM verses WHERE book_id = ? ORDER BY chapter",
        (book_id,),
    ).fetchall()
    db.close()
    return [r["chapter"] for r in rows]


# ── Saved Views ───────────────────────────────────────────────

DEFAULT_VIEWS = [
    {
        "id": "tfidf",
        "name": "TF-IDF Analysis",
        "description": "Statistically overrepresented words in a book/chapter range vs. entire testament",
        "type": "tfidf",
        "builtin": True,
    },
    {
        "id": "concordance",
        "name": "Concordance",
        "description": "Search all occurrences of a Strong's number",
        "type": "concordance",
        "builtin": True,
    },
    {
        "id": "verse_lookup",
        "name": "Verse Lookup",
        "description": "Look up verses with all text layers (Hebrew/Greek, Luther, KJV)",
        "type": "verse_lookup",
        "builtin": True,
    },
]


def load_views():
    views = list(DEFAULT_VIEWS)
    if os.path.exists(VIEWS_PATH):
        with open(VIEWS_PATH, "r", encoding="utf-8") as f:
            custom = json.load(f)
            views.extend(custom)
    return views


def save_custom_views(custom_views):
    with open(VIEWS_PATH, "w", encoding="utf-8") as f:
        json.dump(custom_views, f, indent=2, ensure_ascii=False)


def get_custom_views():
    if os.path.exists(VIEWS_PATH):
        with open(VIEWS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


# ── TF-IDF Engine ─────────────────────────────────────────────

def compute_tfidf(book_id, ch_start=None, ch_end=None):
    db = get_db()
    testament = db.execute("SELECT testament FROM books WHERE id = ?", (book_id,)).fetchone()["testament"]
    book_name = db.execute("SELECT name FROM books WHERE id = ?", (book_id,)).fetchone()["name"]
    lang = "he" if testament == "OT" else "gr"

    if ch_start is not None and ch_end is not None:
        target_words = db.execute("""
            SELECT w.strongs_nr FROM words w
            JOIN verses v ON w.verse_id = v.id
            WHERE v.book_id = ? AND v.chapter BETWEEN ? AND ? AND w.language = ?
              AND w.strongs_nr IS NOT NULL AND w.strongs_nr != ''
        """, (book_id, ch_start, ch_end, lang)).fetchall()
        scope = f"{book_name} {ch_start}-{ch_end}"
    else:
        target_words = db.execute("""
            SELECT w.strongs_nr FROM words w
            JOIN verses v ON w.verse_id = v.id
            WHERE v.book_id = ? AND w.language = ?
              AND w.strongs_nr IS NOT NULL AND w.strongs_nr != ''
        """, (book_id, lang)).fetchall()
        scope = book_name

    if not target_words:
        db.close()
        return {"scope": scope, "lang": lang, "results": [], "total_tokens": 0}

    tf_raw = Counter()
    for row in target_words:
        for term in row["strongs_nr"].split(";"):
            term = term.strip()
            if term:
                tf_raw[term] += 1

    total_terms = sum(tf_raw.values())
    tf = {term: count / total_terms for term, count in tf_raw.items()}

    all_books = db.execute("SELECT COUNT(*) as c FROM books WHERE testament = ?", (testament,)).fetchone()["c"]

    df = {}
    for term in tf:
        count = db.execute("""
            SELECT COUNT(DISTINCT v.book_id) as c FROM words w
            JOIN verses v ON w.verse_id = v.id
            JOIN books b ON v.book_id = b.id
            WHERE w.strongs_nr LIKE ? AND b.testament = ?
        """, (f"%{term}%", testament)).fetchone()["c"]
        df[term] = count

    results = []
    for term in tf:
        idf = math.log(all_books / (1 + df.get(term, 0)))
        score = tf[term] * idf
        if score <= 0:
            continue

        sample = db.execute(
            "SELECT w.word_original FROM words w WHERE w.strongs_nr LIKE ? LIMIT 1",
            (f"%{term}%",),
        ).fetchone()

        results.append({
            "strongs": term,
            "tfidf": round(score, 6),
            "freq": tf_raw[term],
            "in_books": df.get(term, 0),
            "word": sample["word_original"] if sample else "",
        })

    results.sort(key=lambda x: -x["tfidf"])
    db.close()

    return {
        "scope": scope,
        "lang": lang.upper(),
        "testament": testament,
        "total_tokens": total_terms,
        "unique_terms": len(tf),
        "results": results[:50],
    }


# ── Routes ────────────────────────────────────────────────────

@app.route("/")
def index():
    views = load_views()
    books = get_books()
    return render_template_string(TEMPLATE, views=views, books=books)


@app.route("/api/books")
def api_books():
    return jsonify(get_books())


@app.route("/api/chapters/<int:book_id>")
def api_chapters(book_id):
    return jsonify(get_chapters(book_id))


@app.route("/api/tfidf")
def api_tfidf():
    book_id = request.args.get("book_id", type=int)
    ch_start = request.args.get("ch_start", type=int)
    ch_end = request.args.get("ch_end", type=int)
    if not book_id:
        return jsonify({"error": "book_id required"}), 400
    logger.info("TF-IDF request: book=%d, ch=%s-%s", book_id, ch_start, ch_end)
    result = compute_tfidf(book_id, ch_start, ch_end)
    logger.info("TF-IDF complete: %s, %d results", result["scope"], len(result["results"]))
    return jsonify(result)


@app.route("/api/concordance")
def api_concordance():
    strongs = request.args.get("strongs", "").strip().upper()
    if not strongs:
        return jsonify({"error": "strongs parameter required"}), 400
    logger.info("Concordance request: %s", strongs)
    db = get_db()
    rows = db.execute("""
        SELECT b.name, v.chapter, v.verse, w.word_original, w.morphology, w.lemma,
               v.text_luther, v.text_kjv, w.language
        FROM words w
        JOIN verses v ON w.verse_id = v.id
        JOIN books b ON v.book_id = b.id
        WHERE w.strongs_nr LIKE ?
        ORDER BY v.book_id, v.chapter, v.verse, w.position
        LIMIT 200
    """, (f"%{strongs}%",)).fetchall()

    total = db.execute(
        "SELECT COUNT(*) as c FROM words w WHERE w.strongs_nr LIKE ?",
        (f"%{strongs}%",),
    ).fetchone()["c"]

    db.close()
    logger.info("Concordance: %d total, showing %d", total, len(rows))
    return jsonify({
        "strongs": strongs,
        "total": total,
        "shown": len(rows),
        "results": [dict(r) for r in rows],
    })


@app.route("/api/verse")
def api_verse():
    book_id = request.args.get("book_id", type=int)
    chapter = request.args.get("chapter", type=int)
    verse = request.args.get("verse", type=int)
    if not book_id or not chapter:
        return jsonify({"error": "book_id and chapter required"}), 400

    logger.info("Verse request: book=%d, ch=%d, v=%s", book_id, chapter, verse)
    db = get_db()

    if verse:
        verses = db.execute("""
            SELECT b.name, v.chapter, v.verse, v.text_luther, v.text_kjv,
                   v.text_original, v.text_he, v.text_translit
            FROM verses v JOIN books b ON v.book_id = b.id
            WHERE v.book_id = ? AND v.chapter = ? AND v.verse = ?
        """, (book_id, chapter, verse)).fetchall()
    else:
        verses = db.execute("""
            SELECT b.name, v.chapter, v.verse, v.text_luther, v.text_kjv,
                   v.text_original, v.text_he, v.text_translit
            FROM verses v JOIN books b ON v.book_id = b.id
            WHERE v.book_id = ? AND v.chapter = ?
            ORDER BY v.verse
        """, (book_id, chapter)).fetchall()

    # Get words for each verse
    result = []
    for v in verses:
        vd = dict(v)
        words = db.execute("""
            SELECT w.position, w.word_original, w.lemma, w.morphology,
                   w.strongs_nr, w.language
            FROM words w JOIN verses v ON w.verse_id = v.id
            WHERE v.book_id = ? AND v.chapter = ? AND v.verse = ?
            ORDER BY w.position
        """, (book_id, vd["chapter"], vd["verse"])).fetchall()
        vd["words"] = [dict(w) for w in words]
        result.append(vd)

    db.close()
    return jsonify(result)


@app.route("/api/sql", methods=["POST"])
def api_sql():
    data = request.get_json()
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "query required"}), 400

    # Block writes
    first_word = query.split()[0].upper() if query.split() else ""
    if first_word not in ("SELECT", "WITH", "EXPLAIN", "PRAGMA"):
        return jsonify({"error": "Only SELECT queries allowed"}), 400

    logger.info("SQL query: %s", query[:300])
    db = get_db()
    try:
        cur = db.execute(query)
        rows = cur.fetchmany(500)
        headers = [d[0] for d in cur.description] if cur.description else []
        result = {
            "headers": headers,
            "rows": [list(r) for r in rows],
            "query": query,
        }
        logger.info("SQL: %d rows returned", len(rows))
        db.close()
        return jsonify(result)
    except Exception as e:
        logger.error("SQL error: %s", e, exc_info=True)
        db.close()
        return jsonify({"error": str(e)}), 400


@app.route("/api/views", methods=["GET"])
def api_views_list():
    return jsonify(load_views())


@app.route("/api/views", methods=["POST"])
def api_views_save():
    data = request.get_json()
    name = data.get("name", "").strip()
    query = data.get("query", "").strip()
    description = data.get("description", "").strip()
    if not name or not query:
        return jsonify({"error": "name and query required"}), 400

    custom = get_custom_views()
    view_id = f"custom_{len(custom) + 1}_{datetime.now().strftime('%H%M%S')}"
    new_view = {
        "id": view_id,
        "name": name,
        "description": description,
        "type": "sql",
        "query": query,
        "builtin": False,
        "created": datetime.now().isoformat(),
    }
    custom.append(new_view)
    save_custom_views(custom)
    logger.info("View saved: %s (%s)", name, view_id)
    return jsonify(new_view)


@app.route("/api/views/<view_id>", methods=["DELETE"])
def api_views_delete(view_id):
    custom = get_custom_views()
    custom = [v for v in custom if v["id"] != view_id]
    save_custom_views(custom)
    logger.info("View deleted: %s", view_id)
    return jsonify({"ok": True})


# ── Template ──────────────────────────────────────────────────

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Exegesis Tool</title>
<style>
  :root {
    --bg: #0d1117; --bg2: #161b22; --bg3: #21262d; --border: #30363d;
    --fg: #e6edf3; --fg2: #8b949e; --accent: #58a6ff; --accent2: #3fb950;
    --warn: #d29922; --err: #f85149; --font: 'Segoe UI', system-ui, sans-serif;
    --mono: 'Cascadia Code', 'Consolas', monospace;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: var(--font); background: var(--bg); color: var(--fg); }

  /* Layout */
  .app { display: flex; height: 100vh; }
  .sidebar {
    width: 260px; background: var(--bg2); border-right: 1px solid var(--border);
    display: flex; flex-direction: column; flex-shrink: 0;
  }
  .sidebar-header { padding: 20px; border-bottom: 1px solid var(--border); }
  .sidebar-header h1 { font-size: 18px; font-weight: 600; }
  .sidebar-header p { font-size: 12px; color: var(--fg2); margin-top: 4px; }
  .sidebar-nav { flex: 1; overflow-y: auto; padding: 8px; }

  .nav-section { font-size: 11px; color: var(--fg2); text-transform: uppercase;
    letter-spacing: 0.5px; padding: 12px 8px 4px; }
  .nav-item {
    padding: 8px 12px; border-radius: 6px; cursor: pointer; font-size: 14px;
    display: flex; align-items: center; gap: 8px; margin: 2px 0;
  }
  .nav-item:hover { background: var(--bg3); }
  .nav-item.active { background: var(--accent); color: #fff; }
  .nav-item .badge {
    margin-left: auto; font-size: 10px; background: var(--bg3);
    padding: 2px 6px; border-radius: 10px; color: var(--fg2);
  }
  .nav-item.active .badge { background: rgba(255,255,255,0.2); color: #fff; }

  .main { flex: 1; display: flex; flex-direction: column; overflow: hidden; }
  .toolbar {
    padding: 12px 20px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 12px; flex-wrap: wrap; background: var(--bg2);
  }
  .toolbar h2 { font-size: 16px; font-weight: 600; margin-right: auto; }

  .content { flex: 1; overflow-y: auto; padding: 20px; }

  /* Controls */
  select, input, button, textarea {
    background: var(--bg3); color: var(--fg); border: 1px solid var(--border);
    border-radius: 6px; padding: 6px 10px; font-size: 13px; font-family: var(--font);
  }
  select:focus, input:focus, textarea:focus { outline: none; border-color: var(--accent); }
  button { cursor: pointer; font-weight: 500; }
  button:hover { background: var(--border); }
  button.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
  button.primary:hover { opacity: 0.9; }
  button.danger { color: var(--err); }

  /* Table */
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th { text-align: left; padding: 8px 12px; background: var(--bg2); color: var(--fg2);
    font-weight: 500; border-bottom: 1px solid var(--border); position: sticky; top: 0; }
  td { padding: 6px 12px; border-bottom: 1px solid var(--border); }
  tr:hover td { background: var(--bg2); }
  .hebrew, .greek { font-size: 16px; direction: rtl; }
  .greek { direction: ltr; }
  .mono { font-family: var(--mono); font-size: 12px; }

  /* SQL panel */
  .sql-panel {
    background: var(--bg2); border: 1px solid var(--border); border-radius: 8px;
    margin-bottom: 16px; overflow: hidden;
  }
  .sql-panel-header {
    padding: 8px 12px; display: flex; align-items: center; gap: 8px;
    cursor: pointer; font-size: 12px; color: var(--fg2); border-bottom: 1px solid var(--border);
  }
  .sql-panel-header:hover { background: var(--bg3); }
  .sql-panel textarea {
    width: 100%; min-height: 80px; border: none; border-radius: 0;
    font-family: var(--mono); font-size: 13px; padding: 12px; resize: vertical;
  }
  .sql-panel .actions { padding: 8px 12px; display: flex; gap: 8px; border-top: 1px solid var(--border); }

  /* Cards */
  .card {
    background: var(--bg2); border: 1px solid var(--border); border-radius: 8px;
    padding: 16px; margin-bottom: 16px;
  }
  .card h3 { font-size: 14px; margin-bottom: 8px; }

  /* Stats row */
  .stats { display: flex; gap: 12px; margin-bottom: 16px; flex-wrap: wrap; }
  .stat {
    background: var(--bg2); border: 1px solid var(--border); border-radius: 8px;
    padding: 12px 16px; min-width: 120px;
  }
  .stat .label { font-size: 11px; color: var(--fg2); text-transform: uppercase; }
  .stat .value { font-size: 20px; font-weight: 600; margin-top: 4px; }

  /* Loading */
  .loading { text-align: center; padding: 40px; color: var(--fg2); }
  .spinner { display: inline-block; width: 20px; height: 20px;
    border: 2px solid var(--border); border-top-color: var(--accent);
    border-radius: 50%; animation: spin 0.6s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* Modal */
  .modal-bg {
    position: fixed; inset: 0; background: rgba(0,0,0,0.6); display: flex;
    align-items: center; justify-content: center; z-index: 100;
  }
  .modal {
    background: var(--bg2); border: 1px solid var(--border); border-radius: 12px;
    padding: 24px; width: 480px; max-width: 90vw;
  }
  .modal h3 { margin-bottom: 16px; }
  .modal label { display: block; font-size: 13px; color: var(--fg2); margin: 8px 0 4px; }
  .modal input, .modal textarea { width: 100%; }
  .modal .actions { display: flex; gap: 8px; justify-content: flex-end; margin-top: 16px; }

  .hidden { display: none !important; }
  .clickable { cursor: pointer; color: var(--accent); }
  .clickable:hover { text-decoration: underline; }
</style>
</head>
<body>
<div class="app">
  <!-- Sidebar -->
  <div class="sidebar">
    <div class="sidebar-header">
      <h1>Exegesis Tool</h1>
      <p id="db-stats"></p>
    </div>
    <div class="sidebar-nav" id="sidebar-nav"></div>
    <div style="padding: 12px 8px; border-top: 1px solid var(--border);">
      <button onclick="showSaveViewModal()" style="width:100%;">+ Save Current as View</button>
    </div>
  </div>

  <!-- Main -->
  <div class="main">
    <div class="toolbar" id="toolbar"></div>
    <div class="content" id="content">
      <div class="loading">Select a view from the sidebar</div>
    </div>
  </div>
</div>

<!-- Save View Modal -->
<div class="modal-bg hidden" id="save-modal">
  <div class="modal">
    <h3>Save as View</h3>
    <label>Name</label>
    <input id="save-name" placeholder="e.g. P vs non-P vocabulary">
    <label>Description</label>
    <input id="save-desc" placeholder="What does this view show?">
    <label>SQL Query</label>
    <textarea id="save-query" rows="4" style="font-family: var(--mono);"></textarea>
    <div class="actions">
      <button onclick="closeSaveModal()">Cancel</button>
      <button class="primary" onclick="saveView()">Save</button>
    </div>
  </div>
</div>

<script>
const API = '';
let state = {
  views: [],
  activeView: null,
  lastQuery: '',
  books: {{ books | tojson }},
};

// ── Init ─────────────────────────────────────────────────────

async function init() {
  const res = await fetch(API + '/api/views');
  state.views = await res.json();
  renderSidebar();

  // DB stats
  const r = await fetch(API + '/api/sql', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: `
      SELECT
        (SELECT COUNT(*) FROM verses) as verses,
        (SELECT COUNT(*) FROM words) as words,
        (SELECT COUNT(*) FROM words WHERE language='he') as hebrew,
        (SELECT COUNT(*) FROM words WHERE language='gr') as greek
    `})
  });
  const d = await r.json();
  if (d.rows && d.rows[0]) {
    const [v, w, h, g] = d.rows[0];
    document.getElementById('db-stats').textContent =
      `${v.toLocaleString()} verses · ${w.toLocaleString()} words`;
  }

  // Auto-open TF-IDF
  switchView('tfidf');
}

// ── Sidebar ──────────────────────────────────────────────────

function renderSidebar() {
  const nav = document.getElementById('sidebar-nav');
  const builtins = state.views.filter(v => v.builtin);
  const custom = state.views.filter(v => !v.builtin);

  let html = '<div class="nav-section">Analysis</div>';
  builtins.forEach(v => {
    const active = state.activeView === v.id ? ' active' : '';
    html += `<div class="nav-item${active}" onclick="switchView('${v.id}')"
              title="${v.description}">${v.name}</div>`;
  });

  html += '<div class="nav-section">SQL Console</div>';
  html += `<div class="nav-item${state.activeView === 'sql' ? ' active' : ''}"
            onclick="switchView('sql')">SQL Query</div>`;

  if (custom.length) {
    html += '<div class="nav-section">Saved Views</div>';
    custom.forEach(v => {
      const active = state.activeView === v.id ? ' active' : '';
      html += `<div class="nav-item${active}" onclick="switchView('${v.id}')"
                title="${v.description || ''}">${v.name}
                <button class="badge danger" onclick="event.stopPropagation(); deleteView('${v.id}')"
                  title="Delete">×</button></div>`;
    });
  }

  nav.innerHTML = html;
}

// ── View Switching ───────────────────────────────────────────

function switchView(id) {
  state.activeView = id;
  renderSidebar();

  if (id === 'tfidf') renderTfidf();
  else if (id === 'concordance') renderConcordance();
  else if (id === 'verse_lookup') renderVerseLookup();
  else if (id === 'sql') renderSqlConsole();
  else {
    const view = state.views.find(v => v.id === id);
    if (view && view.type === 'sql') runSavedView(view);
  }
}

// ── TF-IDF View ──────────────────────────────────────────────

function renderTfidf() {
  const toolbar = document.getElementById('toolbar');
  toolbar.innerHTML = `
    <h2>TF-IDF Analysis</h2>
    <select id="tfidf-book" onchange="loadChapters('tfidf')">
      <option value="">— Select book —</option>
      ${state.books.map(b => `<option value="${b.id}">${b.name} (${b.testament})</option>`).join('')}
    </select>
    <select id="tfidf-ch-start"><option value="">Ch from</option></select>
    <span>–</span>
    <select id="tfidf-ch-end"><option value="">Ch to</option></select>
    <button class="primary" onclick="runTfidf()">Analyze</button>
  `;
  document.getElementById('content').innerHTML = `
    <div class="card">
      <h3>How it works</h3>
      <p style="color:var(--fg2); font-size:13px; line-height:1.6;">
        TF-IDF (Term Frequency–Inverse Document Frequency) identifies words that are
        <strong>statistically characteristic</strong> of a selected book or chapter range
        compared to the rest of the testament. High-scoring terms appear frequently in
        the selection but rarely across other books — revealing distinctive vocabulary.
        <br><br>
        Terms are matched by <strong>Strong's number</strong> (lemma level), not surface forms.
        Select a book and optionally narrow to a chapter range, then click Analyze.
      </p>
    </div>
  `;
}

async function loadChapters(prefix) {
  const bookId = document.getElementById(prefix + '-book').value;
  if (!bookId) return;
  const res = await fetch(API + `/api/chapters/${bookId}`);
  const chapters = await res.json();
  const opts = '<option value="">All</option>' +
    chapters.map(c => `<option value="${c}">${c}</option>`).join('');
  document.getElementById(prefix + '-ch-start').innerHTML = opts;
  document.getElementById(prefix + '-ch-end').innerHTML = opts;
}

async function runTfidf() {
  const bookId = document.getElementById('tfidf-book').value;
  if (!bookId) return;
  const chStart = document.getElementById('tfidf-ch-start').value;
  const chEnd = document.getElementById('tfidf-ch-end').value || chStart;

  const content = document.getElementById('content');
  content.innerHTML = '<div class="loading"><div class="spinner"></div><br>Computing TF-IDF...</div>';

  let url = API + `/api/tfidf?book_id=${bookId}`;
  if (chStart) url += `&ch_start=${chStart}&ch_end=${chEnd}`;

  // Build SQL equivalent for display
  const lang = state.books.find(b => b.id == bookId).testament === 'AT' ? 'he' : 'gr';
  state.lastQuery = `-- TF-IDF: Strong's term frequencies for selected scope
SELECT w.strongs_nr, COUNT(*) as freq, w.word_original
FROM words w
JOIN verses v ON w.verse_id = v.id
WHERE v.book_id = ${bookId}
  ${chStart ? `AND v.chapter BETWEEN ${chStart} AND ${chEnd}` : ''}
  AND w.language = '${lang}'
  AND w.strongs_nr IS NOT NULL AND w.strongs_nr != ''
GROUP BY w.strongs_nr
ORDER BY freq DESC
LIMIT 50;`;

  const res = await fetch(url);
  const data = await res.json();

  let html = `
    <div class="stats">
      <div class="stat"><div class="label">Scope</div><div class="value">${data.scope}</div></div>
      <div class="stat"><div class="label">Language</div><div class="value">${data.lang}</div></div>
      <div class="stat"><div class="label">Tokens</div><div class="value">${data.total_tokens?.toLocaleString()}</div></div>
      <div class="stat"><div class="label">Unique Terms</div><div class="value">${data.unique_terms?.toLocaleString()}</div></div>
    </div>
    <div class="sql-panel">
      <div class="sql-panel-header" onclick="this.nextElementSibling.classList.toggle('hidden')">
        ▶ SQL Query (click to expand)
      </div>
      <pre class="hidden" style="padding:12px; font-family:var(--mono); font-size:12px; overflow-x:auto; color:var(--fg2);">${state.lastQuery}</pre>
    </div>
  `;

  if (data.results && data.results.length) {
    html += `<table><thead><tr>
      <th>#</th><th>Strong's</th><th>Word</th><th>TF-IDF</th><th>Frequency</th><th>In Books</th>
    </tr></thead><tbody>`;
    data.results.forEach((r, i) => {
      html += `<tr>
        <td>${i + 1}</td>
        <td><span class="clickable" onclick="concordanceFromTfidf('${r.strongs}')">${r.strongs}</span></td>
        <td class="${data.lang === 'HE' ? 'hebrew' : 'greek'}">${r.word}</td>
        <td class="mono">${r.tfidf.toFixed(4)}</td>
        <td>${r.freq}</td>
        <td>${r.in_books}</td>
      </tr>`;
    });
    html += '</tbody></table>';
  } else {
    html += '<p style="color:var(--fg2);">No results.</p>';
  }

  content.innerHTML = html;
}

function concordanceFromTfidf(strongs) {
  switchView('concordance');
  setTimeout(() => {
    document.getElementById('conc-input').value = strongs;
    runConcordance();
  }, 50);
}

// ── Concordance View ─────────────────────────────────────────

function renderConcordance() {
  const toolbar = document.getElementById('toolbar');
  toolbar.innerHTML = `
    <h2>Concordance</h2>
    <input id="conc-input" placeholder="Strong's number (e.g. H0430 or G2424)" style="width:240px;"
      onkeydown="if(event.key==='Enter') runConcordance()">
    <button class="primary" onclick="runConcordance()">Search</button>
  `;
  document.getElementById('content').innerHTML = `
    <div class="card">
      <h3>How it works</h3>
      <p style="color:var(--fg2); font-size:13px; line-height:1.6;">
        Search all occurrences of a word by its <strong>Strong's Concordance number</strong>.
        This searches at the lemma level across the entire Bible.
        <br><br>
        Hebrew: H0001–H8674 · Greek: G0001–G5624
      </p>
    </div>
  `;
}

async function runConcordance() {
  const strongs = document.getElementById('conc-input').value.trim().toUpperCase();
  if (!strongs) return;

  const content = document.getElementById('content');
  content.innerHTML = '<div class="loading"><div class="spinner"></div><br>Searching...</div>';

  state.lastQuery = `SELECT b.name, v.chapter, v.verse, w.word_original, w.morphology, w.lemma,
       v.text_luther, v.text_kjv
FROM words w
JOIN verses v ON w.verse_id = v.id
JOIN books b ON v.book_id = b.id
WHERE w.strongs_nr LIKE '%${strongs}%'
ORDER BY v.book_id, v.chapter, v.verse
LIMIT 200;`;

  const res = await fetch(API + `/api/concordance?strongs=${strongs}`);
  const data = await res.json();

  let html = `
    <div class="stats">
      <div class="stat"><div class="label">Strong's</div><div class="value">${data.strongs}</div></div>
      <div class="stat"><div class="label">Total</div><div class="value">${data.total?.toLocaleString()}</div></div>
      <div class="stat"><div class="label">Shown</div><div class="value">${data.shown}</div></div>
    </div>
    <div class="sql-panel">
      <div class="sql-panel-header" onclick="this.nextElementSibling.classList.toggle('hidden')">
        ▶ SQL Query (click to expand)
      </div>
      <pre class="hidden" style="padding:12px; font-family:var(--mono); font-size:12px; overflow-x:auto; color:var(--fg2);">${state.lastQuery}</pre>
    </div>
  `;

  if (data.results && data.results.length) {
    html += `<table><thead><tr>
      <th>Reference</th><th>Word</th><th>Lemma</th><th>Morphology</th><th>Luther</th>
    </tr></thead><tbody>`;
    data.results.forEach(r => {
      const ref = `${r.name} ${r.chapter}:${r.verse}`;
      const wordClass = r.language === 'he' ? 'hebrew' : 'greek';
      const luther = (r.text_luther || '').substring(0, 80) + ((r.text_luther || '').length > 80 ? '...' : '');
      html += `<tr>
        <td class="mono">${ref}</td>
        <td class="${wordClass}">${r.word_original || ''}</td>
        <td class="${wordClass}">${r.lemma || ''}</td>
        <td class="mono">${r.morphology || ''}</td>
        <td style="font-size:12px; color:var(--fg2);">${luther}</td>
      </tr>`;
    });
    html += '</tbody></table>';
  }

  content.innerHTML = html;
}

// ── Verse Lookup View ────────────────────────────────────────

function renderVerseLookup() {
  const toolbar = document.getElementById('toolbar');
  toolbar.innerHTML = `
    <h2>Verse Lookup</h2>
    <select id="verse-book" onchange="loadChapters('verse'); loadVerseChapters()">
      <option value="">— Book —</option>
      ${state.books.map(b => `<option value="${b.id}">${b.name}</option>`).join('')}
    </select>
    <select id="verse-ch-start" onchange="loadVerseVerses()">
      <option value="">Ch</option>
    </select>
    <select id="verse-verse"><option value="">Verse (all)</option></select>
    <button class="primary" onclick="runVerseLookup()">Look Up</button>
  `;
  document.getElementById('content').innerHTML = '';
}

async function loadVerseChapters() {
  const bookId = document.getElementById('verse-book').value;
  if (!bookId) return;
  const res = await fetch(API + `/api/chapters/${bookId}`);
  const chapters = await res.json();
  document.getElementById('verse-ch-start').innerHTML =
    '<option value="">Ch</option>' + chapters.map(c => `<option value="${c}">${c}</option>`).join('');
}

async function loadVerseVerses() {
  const bookId = document.getElementById('verse-book').value;
  const chapter = document.getElementById('verse-ch-start').value;
  if (!bookId || !chapter) return;

  const res = await fetch(API + `/api/sql`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: `SELECT DISTINCT verse FROM verses WHERE book_id = ${bookId} AND chapter = ${chapter} ORDER BY verse`})
  });
  const data = await res.json();
  document.getElementById('verse-verse').innerHTML =
    '<option value="">All verses</option>' +
    (data.rows || []).map(r => `<option value="${r[0]}">${r[0]}</option>`).join('');
}

async function runVerseLookup() {
  const bookId = document.getElementById('verse-book').value;
  const chapter = document.getElementById('verse-ch-start').value;
  const verse = document.getElementById('verse-verse').value;
  if (!bookId || !chapter) return;

  const content = document.getElementById('content');
  content.innerHTML = '<div class="loading"><div class="spinner"></div></div>';

  let url = API + `/api/verse?book_id=${bookId}&chapter=${chapter}`;
  if (verse) url += `&verse=${verse}`;

  const res = await fetch(url);
  const data = await res.json();

  let html = '';
  data.forEach(v => {
    html += `<div class="card">
      <h3>${v.name} ${v.chapter}:${v.verse}</h3>
      <table style="margin-top:8px;">`;

    if (v.text_he) html += `<tr><td style="width:80px; color:var(--fg2);">Hebrew</td><td class="hebrew">${v.text_he}</td></tr>`;
    if (v.text_original && !v.text_he) html += `<tr><td style="width:80px; color:var(--fg2);">Greek</td><td class="greek">${v.text_original}</td></tr>`;
    if (v.text_translit) html += `<tr><td style="color:var(--fg2);">Translit.</td><td class="mono">${v.text_translit}</td></tr>`;
    if (v.text_luther) html += `<tr><td style="color:var(--fg2);">Luther</td><td>${v.text_luther}</td></tr>`;
    if (v.text_kjv) html += `<tr><td style="color:var(--fg2);">KJV</td><td>${v.text_kjv}</td></tr>`;

    html += '</table>';

    if (v.words && v.words.length) {
      const wordClass = v.words[0].language === 'he' ? 'hebrew' : 'greek';
      html += `<table style="margin-top:12px;"><thead><tr>
        <th>#</th><th>Word</th><th>Lemma</th><th>Morphology</th><th>Strong's</th>
      </tr></thead><tbody>`;
      v.words.forEach(w => {
        html += `<tr>
          <td>${w.position}</td>
          <td class="${wordClass}">${w.word_original || ''}</td>
          <td class="${wordClass}">${w.lemma || ''}</td>
          <td class="mono">${w.morphology || ''}</td>
          <td><span class="clickable" onclick="concordanceFromTfidf('${(w.strongs_nr || '').split(';')[0]}')">${w.strongs_nr || ''}</span></td>
        </tr>`;
      });
      html += '</tbody></table>';
    }
    html += '</div>';
  });

  content.innerHTML = html;
}

// ── SQL Console ──────────────────────────────────────────────

function renderSqlConsole() {
  const toolbar = document.getElementById('toolbar');
  toolbar.innerHTML = '<h2>SQL Console</h2>';

  document.getElementById('content').innerHTML = `
    <div class="sql-panel">
      <textarea id="sql-input" placeholder="SELECT * FROM books LIMIT 10;" rows="5"
        onkeydown="if(event.key==='Enter' && event.ctrlKey) runSql()">${state.lastQuery || ''}</textarea>
      <div class="actions">
        <button class="primary" onclick="runSql()">Run (Ctrl+Enter)</button>
        <span style="color:var(--fg2); font-size:12px; margin-left:auto;">
          Tables: books, verses, words · Read-only (SELECT only)
        </span>
      </div>
    </div>
    <div id="sql-results"></div>
    <div class="card" style="margin-top:16px;">
      <h3>Schema Reference</h3>
      <pre class="mono" style="color:var(--fg2); font-size:12px; line-height:1.8;">
books:  id, name, testament (AT/NT)
verses: id, book_id, chapter, verse, text_original, text_translit, text_he, text_luther, text_kjv
words:  id, verse_id, position, word_original, lemma, morphology, strongs_nr, language (he/gr)</pre>
    </div>
  `;
}

async function runSql() {
  const query = document.getElementById('sql-input').value.trim();
  if (!query) return;
  state.lastQuery = query;

  const results = document.getElementById('sql-results');
  results.innerHTML = '<div class="loading"><div class="spinner"></div></div>';

  const res = await fetch(API + '/api/sql', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query})
  });
  const data = await res.json();

  if (data.error) {
    results.innerHTML = `<div class="card" style="border-color:var(--err);"><p style="color:var(--err);">${data.error}</p></div>`;
    return;
  }

  let html = `<p style="color:var(--fg2); font-size:12px; margin-bottom:8px;">${data.rows.length} rows</p>`;
  html += '<div style="overflow-x:auto;"><table><thead><tr>';
  data.headers.forEach(h => html += `<th>${h}</th>`);
  html += '</tr></thead><tbody>';
  data.rows.forEach(row => {
    html += '<tr>';
    row.forEach(val => {
      const s = val === null ? '<span style="color:var(--fg2);">NULL</span>' : String(val);
      html += `<td>${s}</td>`;
    });
    html += '</tr>';
  });
  html += '</tbody></table></div>';
  results.innerHTML = html;
}

// ── Saved Views ──────────────────────────────────────────────

async function runSavedView(view) {
  const toolbar = document.getElementById('toolbar');
  toolbar.innerHTML = `<h2>${view.name}</h2>
    <span style="color:var(--fg2); font-size:13px;">${view.description || ''}</span>`;

  const content = document.getElementById('content');
  content.innerHTML = '<div class="loading"><div class="spinner"></div></div>';

  state.lastQuery = view.query;
  const res = await fetch(API + '/api/sql', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: view.query})
  });
  const data = await res.json();

  let html = `
    <div class="sql-panel">
      <div class="sql-panel-header" onclick="this.nextElementSibling.classList.toggle('hidden')">
        ▶ SQL Query
      </div>
      <pre class="hidden" style="padding:12px; font-family:var(--mono); font-size:12px; overflow-x:auto; color:var(--fg2);">${view.query}</pre>
    </div>
  `;

  if (data.error) {
    html += `<div class="card" style="border-color:var(--err);"><p style="color:var(--err);">${data.error}</p></div>`;
  } else {
    html += `<p style="color:var(--fg2); font-size:12px; margin-bottom:8px;">${data.rows.length} rows</p>`;
    html += '<div style="overflow-x:auto;"><table><thead><tr>';
    data.headers.forEach(h => html += `<th>${h}</th>`);
    html += '</tr></thead><tbody>';
    data.rows.forEach(row => {
      html += '<tr>';
      row.forEach(val => {
        const s = val === null ? '<span style="color:var(--fg2);">NULL</span>' : String(val);
        html += `<td>${s}</td>`;
      });
      html += '</tr>';
    });
    html += '</tbody></table></div>';
  }

  content.innerHTML = html;
}

function showSaveViewModal() {
  document.getElementById('save-query').value = state.lastQuery || '';
  document.getElementById('save-modal').classList.remove('hidden');
}

function closeSaveModal() {
  document.getElementById('save-modal').classList.add('hidden');
}

async function saveView() {
  const name = document.getElementById('save-name').value.trim();
  const desc = document.getElementById('save-desc').value.trim();
  const query = document.getElementById('save-query').value.trim();
  if (!name || !query) return;

  await fetch(API + '/api/views', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({name, description: desc, query})
  });

  closeSaveModal();
  const res = await fetch(API + '/api/views');
  state.views = await res.json();
  renderSidebar();
}

async function deleteView(id) {
  if (!confirm('Delete this view?')) return;
  await fetch(API + `/api/views/${id}`, {method: 'DELETE'});
  const res = await fetch(API + '/api/views');
  state.views = await res.json();
  renderSidebar();
}

// ── Boot ─────────────────────────────────────────────────────
init();
</script>
</body>
</html>"""


# ── Main ──────────────────────────────────────────────────────

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("Exegesis Tool Web Dashboard starting")
    logger.info("Database: %s", DB_PATH)
    logger.info("Log file: %s", log_file)

    if not os.path.exists(DB_PATH):
        logger.error("Database not found: %s", DB_PATH)
        print(f"Database not found: {DB_PATH}")
        print("Run build_db.py first.")
        sys.exit(1)

    print(f"\n  Exegesis Tool Dashboard")
    print(f"  http://localhost:5000")
    print(f"  Log: {log_file}\n")

    app.run(debug=False, port=5000)
