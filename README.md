# Computational Exegesis

**An agentic AI system for biblical exegesis — from concordance search to autonomous multi-agent interpretation.**

This project builds a modular pipeline that implements classical exegetical methods as computational operations, escalating from transparent statistics to LLM-powered synthesis. The goal is not to replace the theologian, but to confront the discipline: if algorithms reproduce what 200 years of scholarship produced, what does that tell us about the method itself?

## The Escalation Model

| Level | Method | Transparency | Year |
|-------|--------|-------------|------|
| 0 | Concordance search | Full | 1890 |
| 1 | TF-IDF | Full | 1972 |
| 2 | Clustering / Topic Modeling | Reproducible | 1990s |
| 3 | Supervised ML | Training-dependent | 2000s |
| 4 | Transformer Embeddings | Black box | 2017+ |
| 5 | LLM Synthesis (RAG) | Grounded black box | 2023+ |
| 6 | Full multi-agent system | Minimal | 2024+ |

Each level is a small step. By the time you reach level 6, the machine is doing hermeneutics. But at no single step can you point and say: *this* is where it crossed the line.

## What's Here

### `exegese-tool/` — The Tool

A working prototype implementing levels 0-1 of the escalation model:

- **TF-IDF analysis** — statistically overrepresented terms per book/chapter range (Strong's number level)
- **Concordance search** — look up any word across the entire Bible by Strong's number
- **Verse lookup** — parallel display of Hebrew/Greek original, transliteration, Luther 1912, KJV
- **Word-level analysis** — morphology, lemma, Strong's number for every word
- **SQL console** — direct database queries for custom analysis
- **Web dashboard** — Flask-based UI with all features (run `python app.py`)
- **CLI** — interactive terminal interface (run `python cli.py`)

**Database:** 31,102 verses across 66 books, with:
- Hebrew OT text + morphology + Strong's numbers (from STEPBible TAHOT)
- Greek NT text + morphology + Strong's numbers (from STEPBible TAGNT)
- Luther 1912 translation (public domain)
- King James Version (public domain)

### `exegese-paper/` — The Research

A paper in progress for a theological journal: *"Was bleibt vom Exegeten? 200 Jahre Bibelwissenschaft im Spiegel Kunstlicher Intelligenz"* (What Remains of the Exegete? 200 Years of Biblical Scholarship in the Mirror of Artificial Intelligence).

Core thesis: methods that have existed for decades — TF-IDF (1972), Naive Bayes (1960s), clustering — perform core exegetical operations. The question isn't new. It was just never asked.

### `youtube/` — TEA Channel

Video concepts and presentation materials for **TEA — Theology, Ethics, AI** (`@TheologyEthicsAI`), a YouTube channel exploring the intersection of theology, artificial intelligence, and ethics.

## The Research Gap

Three communities that don't talk to each other:

1. **Theology + AI Ethics** — asks "What is the human?", no exegesis
2. **Computational Biblical Studies** — builds tools, reproduces results, frames it as validation, no hermeneutical reflection
3. **Scattered "AI + Biblical Hermeneutics" papers** — dogmatic ("machines can't interpret"), not epistemological

Nobody connects all three. This project does.

## Key References

- Dershowitz et al. (2015) — >90% accuracy separating Priestly source from non-Priestly material using unsupervised methods
- Faigenbaum-Golovin et al. (2025, PLOS One) — 84% accuracy on source attribution using word frequencies alone
- BibCrit — existing LLM tool for JEDP source analysis (no hermeneutical reflection)
- Sober (Hebrew University) — "Philological Limits of AI", strongest statistical work in the field

## Setup

```bash
# 1. Clone STEPBible data (required for database build)
cd exegese-tool/data
git clone https://github.com/STEPBible/STEPBible-Data.git stepbible

# 2. Build the merged database
cd ..
python build_db.py

# 3. Run the web dashboard
python app.py
# Open http://localhost:5000

# Or use the CLI
python cli.py
```

**Requirements:** Python 3.10+, Flask (`pip install flask`)

## Data Sources

- [STEPBible](https://github.com/STEPBible/STEPBible-Data) — Hebrew/Greek text, morphology, Strong's numbers (CC BY 4.0)
- Luther 1912 — public domain
- King James Version — public domain

## Author

**Korbinian Much** — Diploma in Catholic Theology (University of Tubingen), M.Sc. Applied Artificial Intelligence (in progress). The intersection that both sides are missing.

- [LinkedIn](https://linkedin.com/in/korbinian-much)
- [GitHub](https://github.com/kormuch)
- [Website](https://korbinian-much.eu)

## License

Code: MIT. Research content: All rights reserved.
