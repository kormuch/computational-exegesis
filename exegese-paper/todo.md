# TODO — Exegese-Paper

## 🔥 Sofort (nächste 48h)

### Wolber / GBS-Vortrag
- [ ] Titel + Abstract + kurzen CV an Alexander Wolber schicken — fertiges Paket in talks/DATUM-OFFEN_GBS-Bodensee/
- [ ] Vortragsdatum mit Wolber final bestätigen (vorläufig: 11. Mai 2027) → Ordner: talks/2027-05-11_GBS-Bodensee
- [ ] Vortragsdatum aus Wolbers Kalender bestätigen lassen / in eigenen Kalender eintragen
- [ ] Zielformat klären: Abendvortrag mit Diskussion? Workshop? Dauer?

### SEO-Präsenz aufbauen
- [ ] GBS-Website-Text (Titel + Abstract) SEO-optimiert formulieren: "KI Exegese", "Künstliche Intelligenz Bibelauslegung", "KI Altes Testament", "Theologie KI" als natürliche Suchwörter einbauen
- [ ] LinkedIn-Post zur Vortragsvorbereitung / -ankündigung (öffentlich, fachlich, Suchwörter: KI, Exegese, Hermeneutik, Theologie)
- [ ] Academia.edu oder ResearchGate-Profil anlegen mit Thema und Abstract

---

## Recherche
- [x] Bestehende Forschung sichten: ETCBC, Computational Linguistics + Hebrew Bible (→ recherche-gemini.md)
- [x] Deutschsprachige theologische Fachzeitschriften recherchieren: ZAW, ZThK, Biblische Notizen (→ recherche-gemini.md)
- [x] Prüfen: gibt es Paper mit ähnlicher These? → Nein, Forschungslücke bestätigt (Ersetzung statt nur Unterstützung)
- [x] Wettbewerbsanalyse aktualisiert (2026-11-15): Forschungslücke weiterhin bestätigt → [recherche-websearch-2026-11.md](recherche-websearch-2026-11.md)
- [x] Bunzel/Hübner 2025 (TU Dresden) analysiert: Lehrpräsentation, keine Konkurrenz → [analyse-bunzel-2025.md](analyse-bunzel-2025.md)
- [ ] Gemini-Ergebnisse verifizieren: DOIs, Autorennamen, Zeitschriften-Details auf Korrektheit prüfen
- [ ] Miller-Naudé & Naudé (2018) und arXiv:2506.24117 (MiqraBERT/Smiley 2025) beschaffen und lesen
- [ ] Faigenbaum-Golovin et al. 2025 (PLOS One) lesen — empirischer Beweis für Stufe 1
- [ ] BibCrit (bibcrit.app) testen — existierendes LLM-Tool für JEDP
- [ ] Sober (Hebrew University) kontaktieren oder EHJ-Konferenz-Vortrag verfolgen
- [ ] John Dyer (Dallas Theological Seminary) beobachten — Programmierer + Theologe, nächster Vergleichspunkt. Fokus "faith and technology" allgemein, nicht Exegese/Multi-Agent. Output verfolgen, ggf. kontaktieren.

---

## Stufenmodell neu aufbauen
- [ ] Korbinians Exegese von Ps 121 erhalten und lesen
- [ ] Exegetisches Handbuch erhalten und lesen
- [ ] Exegetische Schritte verstehen: was tut ein Exeget tatsächlich, in welcher Reihenfolge, warum?
- [ ] Stufenmodell NEU aufbauen: exegetische Schritte zuerst, Algorithmen danach zuordnen
- [ ] Altes tool-stufenmodell.md ist gelöscht — war naiv und methodisch blind

---

## Vortrag GBS (Praxistest vor akademischer Einreichung)
- [ ] Vortrag aufbauen: Stufenmodell visuell, Publikum ohne tiefen KI-Background
- [ ] Live-Demo einbauen: wenigstens Stufe 0–1 (Konkordanz / TF-IDF) an einem Bibeltext
- [ ] Diskussionsfragen vorbereiten — die GBS-Runde soll selber merken, wo ihre Grenze liegt
- [ ] Vortrag als Teaser / Ankündigung auf der Website nutzen (→ SEO, s.o.)

---

## Institutionen anfragen (Vorträge / Tagungen)
- [ ] Weltethos-Institut Tübingen anfragen — interdisziplinär, Religion + KI-Ethik, bester Fit lokal
- [ ] Akademie der Diözese Rottenburg-Stuttgart anfragen
- [ ] Evangelische Akademie Bad Boll anfragen
- [ ] Katholische Akademie Bayern anfragen
- [ ] Forum Grenzfragen (DGFW) anfragen
- [ ] Zygon Center / Ian Ramsey Centre: CfP beobachten (internationale Sichtbarkeit)

## Gastvorträge Universitäten
- [ ] Leuenberger-Rückmeldung vom 18.08.2026 beantworten (Konzeptpapier schicken — noch ausstehend?)
- [ ] Konzeptpapier für Leuenberger fertigstellen: 3 Algorithmen × 3 exegetische Schritte an Ps 121
- [ ] AT I Tübingen anfragen: Friederike Neumann oder Kristin Tröndle (vakanter Lehrstuhl — guter Zeitpunkt)
- [ ] IU-Gastvortrag prüfen (eigene Hochschule, Applied AI Kontext)

---

## Konferenzen
- [ ] Digital Humanism München 2027 — Late Submission anfragen (Deadline 15.08.2026 verpasst)
- [ ] GoNeDigiTal + Theologies of the Digital IV (Yale, Juni 2027) — CfP beobachten
- [ ] EABS 2027 — CfP beobachten
- [ ] SBL Annual Meeting 2027 — CfP beobachten

---

## Korpus & Tool
- [x] Luther 1912 SQLite — 31.102 Verse, fertig
- [x] KJV SQLite — 31.102 Verse, fertig
- [x] STEPBible-Rohdaten geklont (hebr. Urtext, Morphologie, Strong's)
- [ ] **⬅ NÄCHSTE SESSION: Konkordanz-Demo bauen**
  1. Python-Skript: Suchbegriff → alle AT-Vorkommen in luther1912.sqlite
  2. Häufigkeit pro Buch als Tabelle + Balkendiagramm
  3. Kookkurrenz: welche Begriffe tauchen in denselben Versen auf?
  4. Claude API einbinden: LLM fasst die Fundstellen theologisch zusammen
  5. Interface: erstmal Terminal, dann einfaches HTML oder Streamlit
- [ ] Hebräischen Urtext aus STEPBible in SQLite importieren (words-Tabelle)
- [ ] TF-IDF-Prototyp bauen (Stufe 1)
- [ ] Prototyp auf GitHub veröffentlichen (auch für SEO / akademische Sichtbarkeit)

---

## Exegetischer Testfall
- [ ] Konkreten Testfall wählen: Quellenscheidung Pentateuch (P/non-P) als Hauptfall
- [ ] Testfall mit Tool durchspielen (Stufe 0–5)
- [ ] Ergebnis vs. traditionelle Exegese vergleichen und dokumentieren

---

## Paper schreiben
- [x] Titel finalisiert (2026-11-15): "Was bleibt vom Exegeten? 200 Jahre Bibelwissenschaft im Spiegel Künstlicher Intelligenz" — gilt für Paper, GBS-Vortrag, YouTube, SEO
- [ ] Abstract finalisieren (Zielzeitschrift: ZAW oder Biblische Notizen) — Entwurf in abstract.md
- [ ] Gliederung schreiben: Einleitung → Stufenmodell → Testfall → Hermeneutische Reflexion → Ausblick Fundamentaltheologie
- [ ] Hermeneutische Reflexion: Werkzeug/Ablösung, Offenbarungsbegriff, Subjekt der Auslegung
- [ ] Paper-Entwurf im Format der Zielzeitschrift
- [ ] Feedback einholen (Theologie + KI)
- [ ] Bei Zielzeitschrift einreichen
