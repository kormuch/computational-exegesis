# Recherche-Ergebnisse (ChatGPT, 2026-08-16)

> Quelle: ChatGPT-Recherche. Angaben zu Autoren, DOIs und Links müssen verifiziert werden.

---

## 1. Bestehende Forschung: ETCBC & Computational Linguistics + Hebrew Bible

### A. ETCBC / VU Amsterdam

Das **Eep Talstra Centre for Bible and Computer (ETCBC)** an der VU Amsterdam (gegründet 1977, heute u.a. geleitet von Wido van Peursen) ist die weltweit führende Institution.

**Was sie gemacht haben:**
- Linguistisch annotierte Datenbank der Hebräischen Bibel: **BHSA – Biblia Hebraica Stuttgartensia Amstelodamensis**
- Annotiert: Morphologie, Lexeme, Wortformen, Phrasen, Klauseln, syntaktische Beziehungen, Textstrukturen
- *Form-to-function*-Ansatz: formale Beobachtung vor funktionaler Kategorisierung
- Werkzeuge: **SHEBANQ** (Such-/Analyseumgebung), **Text-Fabric** (Python-Paket)

**Wo sie aufhören:**
- Syntaktische Analyse priorisiert gegenüber semantischer, literarischer oder rhetorischer Analyse
- Computer = hochentwickeltes *Findebuch*, keine automatische Exegesemaschine
- Keine automatisierten exegetischen Thesen oder Mustererkennungen zur Lösung literarkritischer Probleme

**Schlüsselliteratur ETCBC:**
- van Peursen & Kingham (2018): *The ETCBC Database of the Hebrew Bible*, Journal for Semitics 27(1). [DOI](https://doi.org/10.25159/1013-8471/2974)
- van Peursen (2019): *A Computational Approach to Syntactic Diversity in the Hebrew Bible*, Journal of Biblical Text Research 44, 237–253. [DOI](https://doi.org/10.28977/jbtr.2019.4.44.237)

### B. DAST — Digital Approaches to Sacred Texts (VU Amsterdam)

Geht über ETCBC hinaus: Machine Learning, Neural Networks, Coreference Resolution, Participant Analysis.

- Erwich (2021): *Who is Who in the Psalms? Coreference Resolution as Exegetical Tool for Participant Analysis in Biblical Texts* — VU-Dissertation. Explizit als "Exegetical Tool" konzipiert, nicht als Ersatz.

---

## 2. Quellenscheidung ist bereits computationalisiert

### Dershowitz, Koppel, Akiva & Dershowitz (2015)

**"Computerized Source Criticism of Biblical Texts"**, Journal of Biblical Literature 134/2, 253–271. [DOI](https://doi.org/10.15699/jbl.1342.2015.2754)

- Automatisiertes Verfahren zur Separation biblischer Texte nach Autor/Schreiberschule
- Kern: statistische Erfassung von Wortpräferenzen → stilistische Ähnlichkeiten
- Test an künstlichem "Jer-iel" (Jeremia + Ezechiel), dann Genesis–Numeri
- **Ergebnis:** Algorithmische Zerlegung korreliert stark mit P/non-P-Unterscheidung. Für klassische J/E-Trennung **keine Bestätigung**.

Vorarbeit: Dershowitz (2011), "Computerized Bible Criticism" ([Bible & Interpretation](https://bibleinterp.arizona.edu/articles/der358009))

### Bühler et al. (2024)

**"Exploring the Stylistic Uniqueness of the Priestly Source in Genesis and Exodus Through a Statistical/Computational Lens"**, Zeitschrift für die alttestamentliche Wissenschaft 136/2, 165–190. [DOI](https://doi.org/10.1515/zaw-2024-2001)

- Statistisch-computationale Untersuchung der stilistischen Eigenständigkeit des priesterschriftlichen Materials
- **Veröffentlicht in der ZAW** — Signal dass die Zeitschrift für dieses Genre offen ist

### Yoffe, Segev & Sober (2025)

**"An unsupervised information-theoretic approach to identifying formulaic clusters in textual data"**, Computational Humanities Research 1, e9. [DOI](https://doi.org/10.1017/chr.2025.10011)

- Angewandt auf Genesis, Exodus, Levitikus — P/non-P-Unterscheidung
- Informationstheoretisches Clustering (nicht TF-IDF)
- Positionierungschance: TF-IDF als **bewusst einfache, transparente Alternative** zu komplexeren Verfahren

---

## 3. Weitere relevante Arbeiten

- Coeckelbergs & van Hooland (2016): *Modeling the Hebrew Bible: Potential of Topic Modeling Techniques for Semantic Annotation and Historical Analysis*. [PDF](https://ceur-ws.org/Vol-1595/paper5.pdf)
- Dörpinghaus (2023): *Digital and Network-Based Methods for Narrative Criticism*. [DOI](https://doi.org/10.58546/se.v88i1.12091) — argumentiert für Interaktion, nicht Substitution
- Al-Suadi & Frank (2026): *Computational Biblical Theology*, Uni Heidelberg. [DOI](https://doi.org/10.11588/heibooks.1748) — epistemologischer Wandel, nicht Abschaffung der Exegese
- Adams (1984): *A Scientific Analysis of Isaiah Authorship*. [BYU](https://rsc.byu.edu/isaiah-prophets/scientific-analysis-isaiah-authorship) — historischer Computational-Baseline für Jesaja

---

## 4. Forschungslücke: "NLP ersetzt Exegese"

**Ergebnis:** Kein etabliertes Paper mit dieser starken These gefunden.

Gesamte Literatur formuliert schwächer: *support, assist, facilitate, tool, exegetical aid, contribute, quantitative framework*.

**Empfohlene Formulierung (statt Negativbeweis):**
> "In der von uns untersuchten Literatur wird computational text analysis überwiegend als Ergänzung, Werkzeug oder methodische Erweiterung der Exegese konzipiert; eine explizite methodologische Position, nach der NLP traditionelle Exegese als wissenschaftliche Praxis ersetzen könne, konnte nicht identifiziert werden."

---

## 5. Frei verfügbare AT-Korpora

| Korpus | Sprache | Lizenz | TF-IDF-Eignung |
|---|---|---|---|
| **BHSA / ETCBC / Text-Fabric** | Hebräisch | CC BY-NC 4.0 | Exzellent (lemmatisiert, morphologisch, syntaktisch) |
| **OSHB (Open Scriptures Hebrew Bible)** | Hebräisch | CC BY 4.0 (Text: Public Domain) | Sehr gut (OSIS XML, direktes Python-Parsing) |
| **OSIS-XML Sammlungen** | Diverse | Variiert | Gut (XML leicht zerlegbar) |
| **Sefaria** | Hebräisch + Übersetzungen | Pro Text prüfen | Vorsicht: Lizenzen variieren |

**Empfehlung:** OSHB als Rohkorpus + BHSA als linguistisch annotierte Kontrollressource.

**Methodische Zusatzfrage:** Ändert sich die Clusterstruktur bei TF-IDF auf Oberflächenformen vs. Lemmata?

**Warnung deutsche Übersetzungen:** Man analysiert dann Übersetzungsentscheidungen, nicht den hebräischen Wortschatz. Besser als Sekundärkorpus zur Validierung.

---

## 6. Deutschsprachige Fachzeitschriften

| Zeitschrift | Verlag | Profil | Format |
|---|---|---|---|
| **ZAW (Zeitschrift für die alttestamentliche Wissenschaft)** | De Gruyter | Führendes AT-Organ, nachweislich offen für Computational-Studien (Bühler 2024) | Peer Review, eigene Richtlinien auf Journal-Seite |
| **Biblische Zeitschrift (BZ)** | Brill | AT + NT, peer-reviewed | Für stärker exegetisch eingebettete Argumentation |
| **Biblische Notizen (BN)** | Herder | Kürzere, methodisch risikofreudigere Beiträge | Max. 38.000 Zeichen, Peer Review, 4x/Jahr, [Richtlinien](https://www.herder.de/bn-nf/richtlinien-fuer-beitraege/) |
| **Theologische Zeitschrift Basel** | Uni Basel | Interdisziplinär, Open Access, double-blind | Max. 60.000 Zeichen, [Richtlinien](https://theologie.unibas.ch/de/fakultaet/theologische-zeitschrift/richtlinien/) |

**Empfehlung Einstieg:** Biblische Notizen (kompakt, risikofreudiger) oder ZAW (Prestige, Computational-Precedent durch Bühler 2024).

---

## 7. Exegetische Testfälle

### Testfall 1 (Favorit): Priesterschrift vs. Nicht-Priesterschrift im Pentateuch

- Ideal für TF-IDF: Diskussion basiert stark auf charakteristischen Lexemen und Formulierungen
- Starke Vergleichsliteratur: Dershowitz 2015, Bühler 2024, Yoffe 2025
- **Experiment:** Dokumente (Kapitel/Perikopen/gleitende Fenster) → TF-IDF → Cosine Similarity → Clustering → Vergleich mit P/non-P ohne exegetische Labels beim Training (Blindtest)
- **Metriken:** Adjusted Rand Index, Normalized Mutual Information, Cluster Purity, F1

### Testfall 2: Proto- vs. Deuterojesaja (Jes 1–39 vs. 40–55)

- Historischer Computational-Baseline: Adams (1984)
- Frage: Kommt heutiges TF-IDF zu ähnlichen Ergebnissen wie 1980er-Autorenanalyse?

### Testfall 3 (ambitioniert): J/E-Trennung im Pentateuch

- Dershowitz et al. fanden algorithmisch **keine J/E-Bestätigung** (nur P/non-P)
- Spannende Frage: Reproduziert TF-IDF genau jene Unterscheidungen, die computationally robust sind?
- Wenn TF-IDF P/non-P reproduziert aber J/E nicht → "Computer unterscheidet zwischen unterschiedlich starken exegetischen Hypothesen"

### Bonus-Testfall: Psalmen-Gattungen

- Lassen sich Psalmentypen/Gattungscluster allein aus lexikalischen Verteilungen rekonstruieren?
- Schwächere Verbindung zur Quellenkritik, eher Zusatzexperiment

---

## 8. Empfehlung zur Positionierung

### Statt:
> "Computergestützte Textanalyse kann klassische Bibelexegese übertreffen."

### Besser:
> "Kann ein extrem einfaches, transparentes und reproduzierbares NLP-Verfahren wie TF-IDF — ohne semantisches Wissen, ohne Machine Learning und ohne exegetische Vorannotation — dieselben lexikalisch-stilistischen Strukturen rekonstruieren, auf denen traditionelle Quellen- und Begriffsanalyse beruht?"

### Dann die hermeneutische Folgefrage:
> "Wenn ja: Was genau bleibt dann noch als genuine Leistung der klassischen Exegese übrig?"

### Kernstruktur:
1. Algorithmus erkennt Muster
2. Muster sind empirisch reproduzierbar
3. Muster korrelieren mit traditionellen exegetischen Hypothesen
4. Daraus folgt aber noch nicht automatisch eine theologische Interpretation
5. Genau an Punkt 4 liegt die epistemologische Grenze

**Mustererkennung ≠ Interpretation** — diese Unterscheidung macht das Paper interessanter als ein bloßes "TF-IDF findet X".

---

## 9. Pflichtlektüre (priorisiert)

| Prio | Arbeit | Warum |
|---|---|---|
| ★★★★★ | Dershowitz, Koppel, Akiva & Dershowitz (2015) | Direkter Vorläufer |
| ★★★★★ | Bühler et al. (2024) | Aktuellste P/non-P-Computational-Studie, in ZAW |
| ★★★★★ | van Peursen & Kingham (2018) | ETCBC-Grundlagen |
| ★★★★★ | van Peursen (2019) | Was ETCBC computationally leistet |
| ★★★★★ | Yoffe, Segev & Sober (2025) | Neueste algorithmische Quellenschichtanalyse |
| ★★★★☆ | Coeckelbergs & van Hooland (2016) | Topic Modeling auf Bibel |
| ★★★★☆ | Erwich (2021) | NLP als exegetisches Instrument |
| ★★★★☆ | Dörpinghaus (2023) | Methodendiskussion NLP + Exegese |
| ★★★★☆ | Adams (1984) | Historischer Computational-Vergleich |
| ★★★★☆ | Al-Suadi & Frank (2026) | Aktuelle epistemologische Einordnung |

---

## 10. Experimentaufbau (ChatGPT-Empfehlung)

### Korpus
BHSA/ETCBC + OSHB als unabhängige Kontrollquelle

### Drei TF-IDF-Darstellungen
- **A. Surface TF-IDF:** Wortformen (וַיֹּאמֶר, אלהים, משה)
- **B. Normalisierte TF-IDF:** Lemma statt Wortform
- **C. Morphologische TF-IDF:** Lemma + Morphologie

### Pipeline
Dokumente → TF-IDF → Cosine Similarity → Hierarchical Clustering → Vergleich mit P/non-P, Deuterojesaja, (J/E)

### Entscheidend
Keine exegetischen Labels beim Training. Traditionelle Exegese wird erst nachträglich als Goldstandard verwendet.
