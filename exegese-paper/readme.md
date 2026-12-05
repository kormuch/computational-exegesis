# Was bleibt vom Exegeten? 200 Jahre Bibelwissenschaft im Spiegel Künstlicher Intelligenz

**Finalisierter Titel (2026-11-15) — gilt für Paper, GBS-Vortrag, YouTube, SEO.**

Deutschsprachiges Paper für eine theologische Fachzeitschrift. Baut ein Eskalationsmodell computergestützter Exegese — von transparenter Statistik bis zur Black Box — und fragt bei jeder Stufe: Ist das noch Werkzeug oder schon Hermeneutik?

### Titelentscheidung — Begründung

- **"Was bleibt vom Exegeten?"** — Hauptfrage, zieht Klick und akademische Aufmerksamkeit
- **"200 Jahre"** — konkreter Zahlenclaim, empirisch gedeckt (Dershowitz 2015, Faigenbaum-Golovin 2025: >84% Genauigkeit bei Quellenscheidung ohne theologisches Vorwissen)
- **"im Spiegel"** — KI hält der Disziplin den Spiegel vor; impliziert Konfrontation ohne zu überbehaupten; akademisch einreichbar (ZAW, BN, DHd)
- **SEO:** "Bibelwissenschaft" + "Künstliche Intelligenz" explizit im Titel
- **Verworfen:** "Eskalationsmodell" (zu trocken), "Multiagentsysteme lösen ab" (zu platt, überdehnt), "Warum der Programmierer die Bibel besser versteht" (YouTube-stark, akademisch schwächer)
- **Für YouTube/Social:** Titel bleibt, Teaser-Satz trägt die These explizit: *"Algorithmen reproduzieren in Sekunden, wofür die Forschung 200 Jahre brauchte."*



## Zwei Kernfragen des Papers

**Die Exegese-Frage:** Kann die Maschine das, was der Exeget macht?

**Die Religions-Frage:** Was ist Offenbarung noch wert, wenn eine Maschine sie erschließt?

Das sind zwei verschiedene Ebenen. Die Exegese-Frage ist methodisch — sie lässt sich mit Daten beantworten (Dershowitz, Faigenbaum-Golovin). Die Religions-Frage ist fundamentaltheologisch — und die gefährlichere. Denn: Wenn ein Algorithmus in einem Text, der 2000 Jahre gelesen, gepredigt und ausgelegt wurde, Bedeutungsschichten findet, die Menschen übersehen haben — war das immer da? Hat die Gemeinde all die Zeit an einer unvollständigen Auslegung gehangen? Ist Schrift dann eher ein Datensatz als ein lebendiges Wort?

Das ist der Punkt, an dem Exegese aufhört und Fundamentaltheologie anfängt. Das Paper stellt beide Fragen — und beantwortet die zweite bewusst nicht.

---

## Sammlung Brainstorming

Was Theologen ohne technisches Verständnis nicht wissen: Sie müssen sich nicht mit Chatgpt vergleichen und fragen wie gut ist die Exegese, wenn ich was bei Chatgpt eingebe, sondern: wie misst sich mein exegetisches Know-How mit einem RAG und Multiagentsystem, das Datenauslese, SQL-Abfragen etc. macht. Nicht ein optimaler Prompt sondern viele kleine Agenten, die Ergebnisse erarbeiten und zur Auswertung an andere Agenten übergeben.



## Zentrale Forschungsfrage

> Wenn ein Verfahren ohne jedes Vorwissen über Theologie, ohne Kenntnis der Forschungsgeschichte, ohne hermeneutischen Zirkel dieselben Textschichten identifiziert, die 200 Jahre Exegese mühsam erarbeitet haben — was sagt das über die Methode der Exegese selbst?

## Kernidee: Eskalationsmodell ("Tetris-Prinzip")

Das Paper fährt eine Salamitaktik: Der Schwierigkeitsgrad steigt unmerklich. Wie bei Tetris — von Level 0 auf 1 merkt man nichts, von 0 auf 9 ist alles anders. Auf jeder Stufe wird gefragt:

1. Ist der Einsatz noch "legitim" im Sinne klassischer Exegese?
2. Ist es noch Werkzeug oder schon Hermeneutik?
3. Ab wann wird es intransparent, nicht belegbar, halluzinationsanfällig?

### Die Stufen

| Stufe | Methode                                          | Transparenz                                | Exegetische Funktion                                                                                                      | Hermeneutik?                                                        |
| ----- | ------------------------------------------------ | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| 0     | Konkordanz / Wortsuche                           | Vollständig                                | Sammlung                                                                                                                  | Nein — Werkzeug                                                     |
| 1     | TF-IDF auf Korpus                                | Vollständig                                | Mustererkennung, Wortgewichtung                                                                                           | Grenzbereich — findet Muster, die Exegeten 200 Jahre brauchten      |
| 2     | Clustering / Topic Modeling                      | Reproduzierbar, aber weniger intuitiv      | Gruppierung, Schichtentrennung                                                                                            | Wird kritisch — Algorithmus "entscheidet" über Zugehörigkeit        |
| 3     | Supervised ML (trainiert auf exegetische Labels) | Nachvollziehbar, aber trainingsabhängig    | Klassifikation nach gelernten Kategorien                                                                                  | Zirkulär — lernt menschliche Exegese nach, ersetzt sie nicht        |
| 4a    | Transformer-Embeddings (als Detektor)            | Black Box, aber grounded — kein Output, nur Vektoren | Kontextuelle Mustererkennung: semantische Ähnlichkeit, Genreerkennung, Abgrenzung von Texteinheiten — ohne explizite Labels | Noch Mustererkennung — aber qualitativ anders als TF-IDF; erkennt was kein Mensch sieht |
| 4b    | LLM als Synthesizer (grounded, RAG)              | Abhängig vom Retrieval-Layer                | Synthese der Ergebnisse aus Stufen 0–4a: strukturierte Fakten → natürlichsprachliche Interpretation | Erster echter Syntheseschritt — Halluzinationsrisiko durch Grounding (RAG) kontrollierbar |
| 5     | LLM-Exegese (Prompting, ungrounded)              | Black Box + halluzinationsanfällig         | Generiert Deutung, Argumentation, theologische Schlüsse direkt aus Trainingskorpus | Ja — und hier beginnt die eigentliche Hermeneutik-Frage: halluzinierte Exegese vs. menschliche |
| 6     | Autonome Agenten (volles Arsenal)                | Minimal — hunderte autonome Entscheidungen | Gesamter exegetischer Prozess: Textkritik → Formgeschichte → Intertextualität → Synthese → Review gegen Sekundärliteratur | Nicht mehr die Frage. Die Frage ist: Was bleibt vom Exegeten übrig? |

### Die eigentliche Provokation

Auf Stufe 5 stellt sich die Frage neu: Wenn klassische Hermeneutik sich mit AI-Skills und Programmierkenntnissen verbindet — ist das dann eine neue Form von Hermeneutik? Der Prompt Engineer als Exeget: nicht weil er Theologie versteht, sondern weil er die richtigen Fragen an den Text stellt — vermittelt durch Code.

### Rhetorischer Mechanismus: Die Salamitaktik

Das Stufenmodell zwingt den Leser, bei jeder Stufe selbst zu entscheiden, wo seine Grenze liegt. Wer bei Stufe 1 schon ablehnt, muss erklären, warum eine Konkordanz ok ist, aber TF-IDF nicht — obwohl beides nur Wörter zählt. Wer bis Stufe 4 mitgeht, kann bei Stufe 5 schlecht grundsätzlich argumentieren. Jeder Übergang ist klein und rational begründbar. Aber die Summe der Übergänge führt den Leser an einen Punkt, an dem die Maschine Hermeneutik betreibt — und er dem bereits implizit zugestimmt hat.

## Zwei Rollen von LLMs — nicht vermischen

LLMs/Transformer-Modelle haben im Stufenmodell zwei konzeptuell verschiedene Rollen:

**Rolle 1 — Transformer als Detektor (Stufe 4a):**
Kontextuelle Mustererkennung durch Attention-Mechanismus. Der Algorithmus erkennt semantische Beziehungen (Textgrenzen, Gattungsähnlichkeit, intertextuelle Verbindungen), die weder in Wortfrequenzen noch in expliziten Labels stecken. Kein Halluzinationsrisiko, weil kein Output generiert wird — nur Vektoren/Scores. Methodisch noch "bessere Mustererkennung", nicht Hermeneutik.

**Rolle 2 — LLM als Synthesizer (Stufe 4b/5):**
Das LLM nimmt die strukturierten Ergebnisse der unteren Stufen (TF-IDF, Clustering, Transformer-Scores) und formuliert daraus natürlichsprachliche Interpretation. Das ist die sinnvolle Arbeitsteilung in einem RAG-System. Hier beginnt das Halluzinationsrisiko — und hier beginnt die hermeneutische Frage.

**Praktische Konsequenz:** Stufe 4a (Transformer-Embeddings) ist vom Autor noch nicht praktisch implementiert worden — offene Lücke im Tool. Muss erarbeitet werden: sentence-transformers, multilingual BERT, oder spezialisierte Modelle (MiqraBERT) für hebräischen Text.

---

## Die Algorithmen sind nicht neu — das ist der Punkt

Die Salamitaktik funktioniert gerade weil die unteren Stufen keine KI sind:

| Stufe | Methode | Alter |
|-------|---------|-------|
| 0 | Konkordanz / Wortsuche | Strong's Concordance 1890 |
| 0 | SQL-Abfragen auf Textdatenbanken | 1970er/80er |
| 1 | TF-IDF | Karen Spärck Jones, 1972 |
| 2 | Naive Bayes für Text | 1960er |

Die eigentliche Provokation ist nicht "ChatGPT macht Exegese", sondern: Methoden, die seit Jahrzehnten existieren und die kein Theologe je problematisiert hat, leisten exegetische Kernoperationen. Das hat nichts mit LLM-Hype zu tun.

**Rhetorisch:** Entkräftet den Hype-Einwand ("das ist doch nur ChatGPT") und verstärkt die These gleichzeitig — denn wenn selbst 50 Jahre alte Algorithmen das können, ist die Frage nicht neu, sie wurde nur nie gestellt.

---

## Fachbegriff: Computational Exegesis

**Immer verwenden.** Der Terminus für das, was dieses Paper tut: *Computational Exegesis* (ggf. dt. "Computergestützte Exegese"). Abgrenzung:

- *Computational Source Criticism* (Dershowitz, Faigenbaum-Golovin) — Teilgebiet, fokussiert auf Quellenscheidung
- *Computational Biblical Studies* — breiter institutioneller Rahmen (ETCBC, SBL Digital Humanities)
- **Computational Exegesis** — das Gesamtprojekt: alle klassischen exegetischen Schritte im Spiegel algorithmischer Verfahren

Den Begriff immer als Selbstbeschreibung und in Abstracts, Titeln, SEO verwenden.

---

## Die Forschungslücke

Nicht das Tool ist neu (Dershowitz 2015, Bühler 2024, Yoffe 2025 haben Computational Source Criticism bereits gemacht). Die Lücke ist die **hermeneutisch-epistemologische Einordnung durch jemanden, der beide Welten kennt** — Theologie und KI. Theologen lesen Dershowitz nicht. Informatiker lesen die ZAW nicht.

Konfrontation: **Empirisches Ergebnis trifft auf hermeneutische Tradition — und was bricht dabei?**

### Drei Schubladen, die sich nicht berühren (verifiziert per WebSearch 2026-08-16, bestätigt 2026-11-15)

1. **Theologie + KI-Ethik / Theologische Anthropologie** (Nord, Schreiber, Dorobantu, Puzio, Herzfeld; **Klaiber 2024**) — fragt "Was ist der Mensch?", keine Exegese. Klaiber (JRAT 2024, peer-reviewed) explizit: Forschungslücke Anthropologie+KI gerade erst erkannt; kritisiert "materialistisch-deterministisches Menschenbild" in EU-KI-Dokumenten. **Ausblick-Material**: Wenn Algorithmen Exegese besser leisten — was bedeutet das für den Offenbarungsbegriff und das Verständnis des Menschen als Schriftausleger? Das ist Klaibers Frage, nicht unsere — aber der Paper kann sie als Ausblick öffnen.
2. **Computational Biblical Studies** (ETCBC, Dershowitz, Yoffe, Sober, Faigenbaum-Golovin, Smiley/MiqraBERT, BibCrit) — baut Tools, reproduziert Ergebnisse, framt es als Validierung, keine hermeneutische Reflexion
3. **Vereinzelte Aufsätze "AI + Biblical Hermeneutics"** — dogmatisch ("Heiliger Geist fehlt", "Maschinen können nicht interpretieren"), nicht erkenntnistheoretisch (Dorpinghaus/Tiemann 2024, Demichelis 2024)

**Niemand verbindet alle drei.** Auch die Fundamentaltheologie stellt die Frage nicht.

### Die unbeantwortete fundamentaltheologische Frage

> Wenn die Schrift Offenbarungsquelle ist — und wenn ein Algorithmus den Text besser durchdringt als der Mensch — was bedeutet das für den Offenbarungsbegriff? Ist das Verstehen der Schrift an menschliche Kognition gebunden, oder ist es eine Eigenschaft des Textes selbst?

Existierende Forschungsstellen (FSTKI Münster) und Arbeiten (Puzio, Schwarz) berühren diesen Punkt nicht. Die Konferenz "Poetik, Hermeneutik und Praxis KI" (Köln 2023) war literaturwissenschaftlich, nicht theologisch-exegetisch. Details in `recherche-websearch.md`.

## Tool-Idee

Ein Tool, das alle Stufen (0–5) implementiert und über ein Interface bedienbar macht. Nutzer können sehen, wie sich die Ergebnisse mit steigender Methodenkomplexität verändern. Frage an den Nutzer bei jeder Stufe: "Ab hier nicht mehr nur Erleichterung — ab hier übernimmt die Maschine."

- Theoretisch baubar (Python, Interface, Open Source auf GitHub)
- Theologen müssten sich den Code ansehen — das wird die eigentliche Konfrontation

## Kontext

- Teil eines größeren Buchprojekts: Religionsphilosophie + KI, inspiriert von "Der Name der Rose" (Eco), Hermeneutik, Ethik
- Dieses Paper ist ein abgegrenztes Teilthema
- Fokus: Altes Testament, insbesondere Pentateuch (P/non-P als Testfall)

## Autor

Diplomtheologe + Master Applied AI (in Arbeit). Kombination aus theologischer Fachkompetenz und KI-Implementierungserfahrung. Genau die Schnittmenge, die beiden Seiten fehlt.

## Zielgruppe

Theologische Fachwelt, Exegese-Professoren, Digital-Humanities-Forscher im biblischen Bereich.

## Abgrenzung

- Bestehende Computational-Source-Criticism-Forschung: Dershowitz 2015, Bühler 2024, Yoffe 2025 — stellen die hermeneutische Frage nicht
- ETCBC/DAST (VU Amsterdam) — liefert Daten, keine Exegese
- Faigenbaum-Golovin et al. 2025 (PLOS One) — Wortfrequenzanalyse reproduziert P/DtrH/D mit 84%, framt als Validierung, nicht als epistemologische Herausforderung
- Sober (Hebrew University) — statistisch stärkster Forscher im Feld, fragt nach "Philological Limits of AI", aber kein Eskalationsmodell, keine Ersetzungsfrage
- BibCrit (Fresco Benaim) — existierendes LLM-Tool für JEDP-Quellenscheidung, ohne jede Reflexion darüber was das bedeutet
- Dorpinghaus/Tiemann 2024, Demichelis 2024 — sagen dogmatisch "Maschinen können nicht interpretieren", testen nicht empirisch
- Bunzel/Hübner 2025 (TU Dresden) — Lehrpräsentation, Werkzeugkatalog + ChatGPT-Prompting, keine hermeneutische Reflexion → [Detailanalyse](analyse-bunzel-2025.md)
- Gesamte Literatur positioniert NLP als "Unterstützung" — niemand stellt die Ersetzungsfrage systematisch
- Vollständige Wettbewerbsanalyse: [recherche-websearch-2026-11.md](recherche-websearch-2026-11.md)

### Theologen, die über KI reden — aber nicht bauen (Stand 2026-12-05)

Mehrere Theologen beschäftigen sich öffentlich mit KI, aber keiner baut selbst Systeme:
- **John Dyer** (Dallas Theological Seminary) — VP, Programmierer UND Theologe. Nächster Vergleichspunkt. Fokus aber "faith and technology" allgemein, nicht Exegese, nicht Multi-Agent-Systeme. Beobachten.
- **Greg Cootsona** — Executive Director "AI and Faith". Ethik-Perspektive, kein technischer Hintergrund.
- **Dr. Erin Green** — Gründerin "Joyful Bot". Theologin + AI Ethics, baut nicht selbst.
- **Dr. Catherine Moon** (Villanova) — spricht über LLMs aus theologischer Sicht, keine Implementierung.
- **Fazit:** Alle reden *über* KI aus theologischer Perspektive. Keiner baut KI-Systeme mit theologischem Fachwissen. Die Schnittmenge bleibt unbesetzt.

## Tech Stack

- Python
- Stufe 0–5 als modulares Tool
- Open Source auf GitHub

## Zielzeitschriften

- **Biblische Notizen (BN)** — kompakt, risikofreudiger, realistischer Einstieg
- **ZAW** — Prestige, Precedent durch Bühler 2024
- **Theologische Zeitschrift Basel** — interdisziplinär, Open Access
