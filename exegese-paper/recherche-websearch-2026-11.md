# Recherche-Ergebnisse: Wettbewerbsanalyse KI + Exegese + Hermeneutik (WebSearch, 2026-11-15)

Aktualisierung der Recherche vom 2026-08-16. Fokus: Gibt es inzwischen jemanden, der alle drei Bereiche (Computational Methods + Exegese + hermeneutische Ersetzungsfrage) verbindet?

**Ergebnis: Die Forschungslücke besteht weiterhin. Niemand baut ein Eskalationsmodell. Niemand stellt die Ersetzungsfrage systematisch.**

---

## Tier 1: Direkt relevant -- reproduzieren exegetische Ergebnisse computationell, mit partieller Reflexion

### Barak Sober (Hebrew University Jerusalem)
- **Engster Forscher zu unserem Projekt**
- Senior Lecturer Statistics/Data Science + Digital Humanities
- Baut statistische Frameworks zur Quellenscheidung (P-Quelle, Genesis/Exodus)
- EHJ-Konferenz Nov 2026: Vortrag "AI, Statistics, and the Hebrew Bible: Computational Directions and Philological Limits of AI"
- Fragt nach Grenzen, aber: kein Eskalationsmodell, keine hermeneutische Ersetzungsfrage, rein statistisch (unsere Stufe 1-2)
- **Aktion:** Kontaktaufnahme lohnt sich, zitieren und abgrenzen
- [Google Scholar](https://scholar.google.com/citations?user=tEwLrjIAAAAJ&hl=en) | [Hebrew University](https://en-digitalhumanities.huji.ac.il/BarakSober)

### Faigenbaum-Golovin, Kipnis, Buhler, Piasetzky, Romer, Finkelstein (2025)
- **"Critical biblical studies via word frequency analysis: Unveiling text authorship"** -- PLOS One, Juni 2025
- Tel Aviv University + Duke + College de France (Romer)
- Wortfrequenzanalyse klassifiziert P, DtrH, D mit **84% Übereinstimmung** zum Scholarly Consensus
- Rein statistisch, kein ML, kein Deep Learning
- Framen es als "Validierung", nicht als epistemologische Herausforderung
- **Perfektes empirisches Material für unser Stufenmodell:** Algorithmus reproduziert auf Stufe 1 (Statistik), was 200 Jahre Exegese erarbeitet haben
- [PLOS One](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0322905)

### "AI-assisted hermeneutics: validating a large language model for the rhetorical analysis of the book of Revelation" (DSH, Juni 2026)
- Nutzt Gemini-2.5-Pro für rhetorische Analyse des griechischen Offenbarungstextes
- Validiert LLM-Output gegen theologisch fundiertes 8-Vektor-Lexikon
- Titel sagt "AI-assisted hermeneutics", Code auf Zenodo
- Fragt nach Validierung, aber **nicht** nach Ersetzung
- Unsere Stufe 5 (LLM-Prompting)
- [DSH](https://academic.oup.com/dsh/article-abstract/41/2/1175/8502634) | [Zenodo Code](https://zenodo.org/records/16616355)

---

## Tier 2: Relevant -- Tool-Building mit methodischer Reflexion

### David M. Smiley -- MiqraBERT (2025-2026)
- Erstes BERT-Modell speziell für biblisches Hebräisch (Satzebene, semantische Similarität)
- Benchmark: Transformer-Modelle auf Samuel/Könige vs. Chronik-Parallelen, F1=0.88
- Rein NLP-Engineering, keine hermeneutische Frage
- Unsere Stufe 4 (Deep Learning)
- [arXiv](https://arxiv.org/abs/2506.24117) | [HuggingFace](https://huggingface.co/davidmsmiley/MiqraBERT)
- **Hinweis:** arXiv:2506.24117 steht bereits in unserer TODO zum Lesen

### McGovern, Sirin, Lippincott, Caines -- "Detecting Narrative Patterns in Biblical Hebrew and Greek" (ML4AL/ACL 2024)
- Information Retrieval für wiederkehrende Erzählmuster (Typszenen) in hebräischen und griechischen Texten
- Rein Computational Linguistics, keine hermeneutische Frage
- Unsere Stufe 4
- [ACL Anthology](https://aclanthology.org/2024.ml4al-1.26/)

### Umphrey, Roberts, Roberts -- "Expert-in-the-Loop LLM Discourse Patterns for Ancient Intertextual Analysis" (NLP4DH 2024)
- Nutzt Claude Opus für Intertextualität in Koine-griechischen biblischen Texten
- Expert-in-the-Loop: fragt implizit nach Arbeitsteilung Algorithmus/Gelehrter
- Unsere Stufe 5 (LLM + Human Loop)
- [arXiv](https://arxiv.org/abs/2409.01882)

### BibCrit (Jossi Fresco Benaim)
- Existierendes Web-Tool für LLM-gestützte Textkritik (Claude API)
- Lädt 8 Manuskripttraditionen, kann JEDP-Quellenschichten identifizieren (Gottesnamen-Verteilung, Vokabular, Dubletten, Erzählspannungen)
- Korpus ist deterministisches CSV, LLM macht die Analyse
- Keine epistemologische Reflexion im Tool
- **Wichtig:** Zeigt dass Stufe 5 (LLM-Quellenscheidung) als Tool bereits existiert, aber ohne jede Reflexion darüber, was das bedeutet
- [bibcrit.app](https://bibcrit.app/) | [GitHub](https://github.com/Jossifresben/BibCrit)

### Hyytiäinen, McCollum, Finney -- "Comparative computational textual criticism of the Gospel of Mark" (DSH, Juni 2026)
- 5 digitale Methoden (Netzwerkanalyse, Kladistik etc.) konvergieren auf dieselben textkritischen Cluster wie traditionelle Gelehrsamkeit
- Konvergenz-Befund stärkt unsere These: verschiedene Methoden kommen zum selben Ergebnis
- NT-Textkritik, nicht AT-Quellenscheidung
- [DSH](https://academic.oup.com/dsh/article/41/2/759/8540381)

---

## Tier 3: Hermeneutische Reflexion ohne Implementation

### Dorpinghaus & Tiemann -- "Do LLMs dream of antique hermeneutics?" (FedCSIS 2024/25)
- Untersucht ob LLMs hermeneutische Methoden anwenden können (Philosophie, Theologie, Soziologie, Literaturwissenschaft)
- Fazit: Nein, Maschinen können keine "authentische" Hermeneutik betreiben
- **Dogmatisch negativ, ohne empirischen Test** -- genau die Position, die unser Eskalationsmodell herausfordert
- [FedCSIS](https://annals-csis.org/Volume_43/drp/2839.html)

### Demichelis -- "The Hermeneutic Turn of AI: Are Machines Capable of Interpreting?" (arXiv Nov 2024)
- Philosophie-Paper: Ihde + Dilthey, Maschinen fehlt Verstehen (Emotionen, Imagination)
- Rein philosophisch, kein empirischer Test
- [arXiv](https://arxiv.org/abs/2411.12517)

### "Old Wine in New Wineskins: Applying Computational Methods in New Testament Hermeneutics" (MDPI Religions, Dez 2024)
- Topic Modeling und Word Embedding auf NT-Schlüsselkonzepte
- Metapher: dieselben hermeneutischen Fragen, neue Methoden
- Erkennt Kontinuität zwischen traditionellen und computationellen Ansätzen, stellt aber nicht die Ersetzungsfrage
- [MDPI](https://www.mdpi.com/2077-1444/16/1/28)

### Kommers et al. -- "Computational Hermeneutics: Evaluating generative AI as a cultural technology" (arXiv April 2026, Frontiers in AI)
- 30+ Autoren, Rahmenkonzept "Computational Hermeneutics"
- These: AI-Outputs "partizipieren an Interpretation und Bedeutungsproduktion"
- Nicht biblisch-spezifisch, aber theoretisch relevant als Rahmenbegriff
- [arXiv](https://arxiv.org/abs/2604.16403)

---

## Tier 4: Kontext -- Journals, Konferenzen, Infrastruktur

### HIPHIL Novum Vol. 9/1 (2024)
- Elrod: "Uncovering Theological and Ethical Biases in LLMs" mit Hebräische-Bibel-Texten
- Staps: "Large Language Models and Biblical Hebrew: Limitations, pitfalls, opportunities" -- GPT hat fundamentale Probleme mit biblischem Hebräisch, aber ML-Methoden funktionieren mit Bewusstsein für Limitierungen
- [Elrod](https://tidsskrift.dk/hiphilnovum/article/view/143407) | [Staps](https://tidsskrift.dk/hiphilnovum/article/view/144177)

### "Something to Do with Paying Attention" -- Transformer-DNNs für NT-Studien (Open Theology, 2025)
- Review-Paper: BERT-Modelle für Textklassifikation und Autorenzuschreibung biblischer Bücher
- [De Gruyter](https://www.degruyterbrill.com/document/doi/10.1515/opth-2025-0052/html)

### EHJ Hebrew Bible Conference 2026 (6.-10. Nov, online)
- Dedizierter AI-Track
- Sober: "Computational Directions and Philological Limits of AI"
- "The Model Proposes, the Scholar Disposes: Building Trustworthy AI Instruments"
- Panel: "Can AI Become a Spiritual Authority?"
- [Konferenz-Seite](https://conference.hebrew.edu.rs/)

### "Generating Wisdom" Conference (Museum of the Bible + AI and Faith, Juli 2024)
- Proceedings: *Artificial Intelligence for Bible Translation and Interpretation* (ed. Douglas Estes)
- Hauptsächlich Translation, etwas Interpretation
- [Konferenz](https://aiandfaith.org/events/generating-wisdom-conference-ai-bible/)

### DAST Research Group (VU Amsterdam, Nachfolger ETCBC)
- "Digital Approaches to Sacred Texts"
- Pflegt Hebrew Bible syntactic database
- Projekte: Qoroyo (multilingual annotation), AI-generated biblical art evaluation
- Infrastruktur, keine hermeneutische Frage
- [DAST](https://vu.nl/en/about-vu/faculties/school-of-religion-and-theology/more-about/digital-approaches-to-sacred-texts-research-group)

### neth:KI (Netzwerk Theologie und KI)
- Bestätigt: **machen keine Exegese**. Fokus: KI-Ethik, Robotik, Transhumanismus, Techno-Anthropologie
- Puzio, Brand, Kunkel, van der Linde, Wagner
- [nethki.digital](https://nethki.digital/)

### Hebrew NLP Modell-Ökosystem
- HalleluBERT (modernes Hebräisch, 2025), BEREL (rabbinisches Hebräisch), AlephBERT, NeoDictaBERT
- Alle auf modernem/rabbinischem Text trainiert, nicht biblisch
- MiqraBERT (Smiley) ist das erste speziell für biblisches Hebräisch feingetunte Modell

---

## Zusammenfassung: Status der Forschungslücke

### Was sich seit August 2026 geändert hat
- Faigenbaum-Golovin et al. (PLOS One, Juni 2025) -- empirischer Beweis auf Stufe 1
- DSH Juni 2026 -- zwei relevante Artikel (Offenbarung + Markus)
- EHJ-Konferenz Nov 2026 -- Sober-Vortrag, AI-Track
- BibCrit -- existierendes LLM-Tool für Quellenscheidung auf GitHub
- MiqraBERT -- erstes BERT für biblisches Hebräisch
- Kommers et al. -- "Computational Hermeneutics" als Rahmenkonzept

### Was sich NICHT geändert hat
Die drei Schubladen berühren sich weiterhin nicht:
1. **Tool-Bauer** (Sober, Smiley, Faigenbaum-Golovin, BibCrit) reproduzieren Ergebnisse, framen es als Validierung
2. **Philosophen/Theologen** (Dorpinghaus, Demichelis) sagen dogmatisch "Maschinen können nicht interpretieren", testen nicht empirisch
3. **Niemand** geht systematisch die Eskalation durch (Konkordanz -> TF-IDF -> Topic Modeling -> Supervised ML -> Deep Learning -> LLM -> Agenten) und fragt bei jeder Stufe: Werkzeug oder Hermeneutik?

### Unser Alleinstellungsmerkmal hält
- Eskalationsmodell mit Salamitaktik
- Ersetzungsfrage statt Unterstützungsprämisse
- Verbindung aller drei Diskurse durch jemanden, der beide Welten kennt
- Fundamentaltheologische Frage (Offenbarungsbegriff) bleibt ungestellt

### Neue Quellen für unser Paper
| Quelle | Verwendung |
|---|---|
| Faigenbaum-Golovin et al. 2025 | Empirischer Beweis: Stufe 1 reproduziert Quellenscheidung |
| Sober (EHJ 2026) | Abgrenzung: fragt nach Grenzen, aber nicht nach Ersetzung |
| BibCrit | Beleg: Stufe 5 existiert als Tool, ohne Reflexion |
| Hyytiäinen et al. 2026 | Konvergenz-Argument: 5 Methoden, gleiches Ergebnis |
| Dorpinghaus 2024 | Gegenposition: dogmatisch negativ, ohne Test |
| Kommers et al. 2026 | Rahmenbegriff "Computational Hermeneutics" |
