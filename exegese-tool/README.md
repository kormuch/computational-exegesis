# Exegese-Tool

Digitales Werkzeug für alttestamentliche Exegese. Ziel: alle klassischen exegetischen Methoden (nach Becker 2021) als ausführbarer Code — von der Konkordanz bis zum Multiagentsystem.

## Status (2026-11-17)

| Komponente | Status |
|---|---|
| `kjv.sqlite` — 31.102 Verse, vollständig | ✅ fertig |
| `luther1912.sqlite` — 31.102 Verse, vollständig | ✅ fertig |
| STEPBible-Rohdaten (hebr. Urtext, Morphologie, Strong's, Lexika) | ✅ geklont, noch nicht importiert |
| Hebräischer Urtext in SQLite | ❌ fehlt |
| `words`-Tabelle (Wort-Ebene, Morphologie, Strong's) | ❌ fehlt |
| Konkordanzanalyse / Wortsuche über Luther-DB | ❌ noch nicht gebaut — **nächster Schritt** |
| NLP / KI-Funktionalität | ❌ noch nicht gebaut |

---

## Nächster Schritt: Konkordanz-Demo (für GBS-Vortrag, 11. Mai 2027)

**Ziel:** Live-Demo, die zeigt, was Stufe 0–1 des Stufenmodells kann.

### Was die Demo können soll

1. Suchbegriff eingeben (z.B. "Zorn", "Bund", "Exodus")
2. Alle Vorkommen im AT durchsuchen (Luther-DB)
3. Häufigkeit pro Buch ausgeben — Tabelle und Balkendiagramm
4. Kookkurrenzen: welche anderen Begriffe tauchen in denselben Versen auf?
5. KI-Zusammenfassung: LLM fasst die Fundstellen theologisch zusammen

### Technisch

- Python + SQLite (luther1912.sqlite liegt vor)
- Ausgabe: Terminal oder einfaches HTML-Interface
- KI-Zusammenfassung: Claude API oder lokales Modell

### Warum das schon reicht für den Vortrag

Was ein Exeget mit Konkordanz, Wörterbuch und Kommentar Wochen beschäftigt, läuft in Sekunden. Das ist Stufe 1 — und der Punkt ist: das ist *nicht* der schwierige Teil. Die Schwierigkeit fängt danach an.

---

## Datenmodell

### Tabelle `verses` (vorhanden in kjv + luther)

| Spalte | Typ | Beschreibung |
|---|---|---|
| id | INT PK | |
| book | INT | Buchnummer |
| chapter | INT | Kapitel |
| verse | INT | Versnummer |
| text | TEXT | Verstext |

### Tabelle `words` (geplant — STEPBible-Daten vorhanden)

| Spalte | Typ | Beschreibung |
|---|---|---|
| id | INT PK | |
| verse_id | INT FK | |
| position | INT | Wortposition im Vers |
| word_he | TEXT | Hebräisches Wort |
| lemma_he | TEXT | Grundform |
| morphology | TEXT | z.B. Qal Perf. 3ms |
| strongs_nr | TEXT | Strong's Konkordanz-Nr. |

---

## Stufenmodell — geplante Features

| Stufe | Methode | Feature | Status |
|---|---|---|---|
| 0 | Konkordanz | Wortsuche + Häufigkeit über AT | ❌ nächster Schritt |
| 1 | TF-IDF | Wortgewichtung, Mustererkennung | ❌ |
| 2 | Clustering / Topic Modeling | Schichtentrennung, Gruppierung | ❌ |
| 3 | Supervised ML | Quellenscheidung P/non-P | ❌ |
| 4 | Deep Learning / BERT | Semantische Analyse (MiqraBERT) | ❌ |
| 5 | LLM-Exegese | Vollständige Auslegung per Prompt | ❌ |
| 6 | Multiagentsystem | Automatische Exegese Schritt für Schritt | ❌ |

---

## Datenquellen

### Vorhanden
- **STEPBible** — hebräischer Urtext + Morphologie + Strong's + Lexika, CC BY. Geklont unter `data/stepbible/`
- **Luther 1912** — gemeinfrei. `data/luther1912.sqlite`
- **KJV** — public domain. `data/kjv.sqlite`

### Noch zu beschaffen / importieren
- **Hebräischer Urtext in SQLite** — aus STEPBible-Rohdaten importieren (OSHB / TAHOT). Wort-Ebene mit Morphologie und Strong's-Nummern.
- **Transliteration / Phonetik** — hebräische Lautschrift (SBL-Standard) pro Wort. Nötig für Publikum ohne Hebräischkenntnisse (Vortrag, Interface). Quelle: STEPBible enthält Transliterationsfelder, alternativ algorithmisch generierbar.
- **Septuaginta (LXX)** — griechischer AT-Text. Für Textkritik (Abweichungen MT vs. LXX) und Traditionsgeschichte unverzichtbar. Quellen: CATSS (public domain), STEPBible enthält LXX-Daten teilweise.

### Priorität
1. Hebräischer Urtext + Transliteration (STEPBible → SQLite-Import)
2. Septuaginta (LXX) als eigene Tabelle / DB
3. Verknüpfung aller Textschichten: Vers-ID als gemeinsamer Schlüssel über HE / LXX / Luther / KJV

## Tech-Stack

- Python
- SQLite
- Claude API (für LLM-Zusammenfassung)
- tbd: Interface (Terminal / HTML / Streamlit)
