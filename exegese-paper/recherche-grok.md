# Recherche-Ergebnisse (Grok, 2026-08-16)

> Quelle: Grok-Recherche. Angaben zu Autoren, DOIs und Links müssen verifiziert werden.

---

## 1. Bestehende Forschung: ETCBC & Umfeld

### ETCBC / VU Amsterdam

- Gegründet 1977 von Eep Talstra (früher WIVU — Werkgroep Informatica Vrije Universiteit)
- BHSA = Biblia Hebraica Stuttgartensia Amstelodamensis
- Hierarchisch annotiert: Morphologie, Phrasen, Sätze, Klauselrelationen, text-syntaktische Strukturen
- Methodik: "bottom-up", "form-to-function" — formale Oberflächenmerkmale zuerst, funktionale/semantische Labels abgeleitet
- Ziel: thematische/theologische Vorannahmen minimieren

### Personen und Publikationen (ETCBC-Kreis)

- **Wido van Peursen**: "A Computational Approach to Syntactic Diversity in the Hebrew Bible" (Journal for Semitics u.a.); "Computational Linguistic Analysis of the Biblical Text" (in *Linguistic Theory and the Biblical Text*, Open Book Publishers 2023) — betont Blurring der Grenze zwischen quantifizierender und hermeneutischer Arbeit, ohne Ersetzung
- **Cody Kingham & Wido van Peursen**: "The ETCBC Database of the Hebrew Bible" (Journal for Semitics 27/1, 2018)
- **Dirk Roorda et al.**: "LAF-Fabric: a data analysis tool for Linguistic Annotation Framework" (arXiv/CLIN, 2014/2015) — Tooling, Kookkurrenz, Klauseltypologie, Data-Oriented Parsing
- Weitere: Martijn Naaijer, Gino Kalkman, Oliver Glanz, Constantijn Sikkel, Janet Dyk
- GitHub-Organisation ETCBC: Repos bhsa, dss, trees, shebanq

### DAST — Digital Approaches to Sacred Texts

- Leitung: van Peursen
- Machine Learning, Deep Learning (Morphological Parser), Diskursanalyse, Stilometrie, Übersetzung
- Explizit: unterstützt klassische Exegese, ersetzt sie nicht

### Tools und Zugang

- SHEBANQ: Online-Query-Interface mit MQL
- Text-Fabric: Python, open source (`from tf.app import use('etcbc/bhsa')`)
- LAF-Repräsentation
- Datenversionen (2017, 2021) auf GitHub (github.com/ETCBC/bhsa), CC BY-NC 4.0
- Erweiterung auf DSS, Peshitta, Targume, extrabiblische Texte

### Grenzen ETCBC

- Fokus auf Syntax und formales Pattern-Mining
- Semantische, literarische, rhetorische, theologische Interpretation bewusst sekundär
- Van Peursen 2023: Blurring der Grenze quantifizierend/hermeneutisch, aber keine Ersetzung

---

## 2. Weitere relevante Arbeiten außerhalb ETCBC

- **Gideon Yoffe et al.**: "A Statistical Exploration of Text Partition… Priestly Source" — mit TF-IDF und unsupervised Clustering. **WICHTIG: Bereits TF-IDF auf Pentateuch angewandt!**
- **Nachum Dershowitz-Gruppe** (Tel Aviv): Qumran-Hebräisch und Quellenkritik
- **David M. Smiley**: "Computational Detection of Intertextual Parallels in Biblical Hebrew" (arXiv 2025, Transformer-Embeddings)
- **Bruno Cesar Lima et al.**: "Artificial Intelligence Applied to the Analysis of Biblical Scriptures" (*AI* 2025) — systematischer Review
- **Coeckelbergs et al.**: Topic Modeling (LDA) auf SHEBANQ-Daten
- **Soham Al-Suadi & Annemarie Frank**: "Komputationelle Biblische Theologie" im *Kompendium Computational Theology* Bd. 2 (heiBOOKS 2026)
- **Vrangbæk et al.**: NT-Studien (*Religions* 2025) — "old wine in new wineskins"
- **Dörpinghaus**: Narrativkritik (*Svensk Exegetisk Årsbok*)

---

## 3. Forschungslücke bestätigt

Gesamte Literatur argumentiert für **Ergänzung, Skalierung, Reproduzierbarkeit, objektive Mustererkennung** — nicht für Ersetzung.

Typische Positionen:
- Van Peursen/ETCBC: Computer = systematischere quantifizierbare Analyse, im Dienst der Exegese
- Yoffe/Dershowitz: statistische Validierung traditioneller Quellenscheidungen
- NT-Studien: "old wine in new wineskins"
- Explizite Ablehnung von Ersetzung in stilistischer Hermeneutik und Topic Modeling

**Keine Publikation beansprucht vollständige Ersetzung.**

---

## 4. Frei verfügbare AT-Korpora

### Hebräisch (empfohlen für TF-IDF auf Originaltext)

| Korpus | Beschreibung | Lizenz | TF-IDF-Eignung |
|---|---|---|---|
| **BHSA / ETCBC** | Vollständig annotiert (Morphologie, Syntax, Lemmata), Text-Fabric oder GitHub | CC BY-NC 4.0 | Ideal — Lemmata und Features direkt extrahierbar, keine eigene Tokenisierung |
| **OSHB** | Westminster Leningrad Codex + Morphologie + Strong's-Lemmata, OSIS-XML | CC BY 4.0 (Text PD) | Sehr gut |
| **STEPBible-Data** | Tyndale/STEPBible, TSV mit Tags | CC BY 4.0 | Gut |
| **MACULA Hebrew** | Clear Bible, Syntax Trees | Prüfen | Gut |
| **Sefaria API** | Tanakh, strukturiert | Pro Text prüfen | Gut |

### Deutsch

| Korpus | Lizenz | Eignung |
|---|---|---|
| **Lutherbibel 1912 / 1545** | Public Domain | Geeignet als Kontrastkorpus |
| **Menge** | Teilweise PD | Eingeschränkt |
| **Einheitsübersetzung** | Urheberrechtlich geschützt | Nicht nutzbar |

Quellen: eBible.org, CrossWire/SWORD, Internet Archive, github.com/gratis-bible/bible, seven1m/open-bibles

---

## 5. Deutschsprachige Fachzeitschriften

| Zeitschrift | Verlag | Profil | Einreichung |
|---|---|---|---|
| **ZAW** | De Gruyter | Seit 1881, Klassiker, Deutsch/Englisch/Französisch | Peer Review, ca. 6.000 Wörter / 38.000 Zeichen, Abstract + Keywords DE/EN, SBL Style, Hybrid OA möglich. Herausgeber: van Oorschot (Erlangen), Gertz (Heidelberg) |
| **Vetus Testamentum** | Brill | Englisch/Französisch/Deutsch | Online-Submission, anonymisiert, < 8.000 Wörter, Peer Review |
| **Biblica** | Pontificio Istituto Biblico | Mehrsprachig inkl. Deutsch | Blind Peer Review, max. ca. 55.000 Zeichen |
| **Cursor_** | Heidelberg University Publishing / PubPub | **Explizit interdisziplinär, digital, experimentell, Open Access (CC BY-SA)** | Peer-reviewed + freiere Formate, cursorjournal@gmail.com |
| **Forum Exegese und Hochschuldidaktik** | Narr Francke Attempto | Themenhefte auch zu DH | Peer-reviewed |
| **BZ (Biblische Zeitschrift)** | Brill | AT + NT | Peer Review |

**Grok-Empfehlung:** ZAW und Cursor_ besonders relevant für methodisch innovative AT-Beiträge.

---

## 6. Exegetische Testfälle

### Testfall 1 (Favorit): Quellenscheidung Pentateuch (P vs. non-P / JED)

- Klassische Kriterien: Wortschatz (אלהים vs. יהוה, Opferterminologie, genealogische Formeln), Stil, thematische Cluster
- TF-IDF auf Lemmata → unsupervised/supervised Trennung → Abgleich mit traditionellen Zuweisungen
- **Yoffe et al. haben das bereits mit TF-IDF gemacht** — muss als Vorarbeit diskutiert werden
- Überprüfbar an bekannten "P-Blöcken"

### Testfall 2: Deuterojesaja (Jes 40–55) vs. Proto-/Tritojesaja

- Traditionell starke Wortfeldargumente: Trost, "neuer Exodus", Schöpfungstheologie, Gottesepitheta, Hapax legomena
- TF-IDF: charakteristische Terme, Distanzmaße zwischen Kapiteln, Homogenitätstest

### Testfall 3 (neu vs. Gemini/ChatGPT): Deuteronomistische Geschichtsschreibung (DtrH)

- Dtn + Jos–2 Kön
- Wiederkehrende Formeln: "tun, was böse/recht ist in den Augen des Herrn", Bundesterminologie, Zentralisationsmotiv
- TF-IDF auf Phraseologie und Schlüsselwörter → Einheitlichkeit und Abgrenzung zu älteren Schichten
- Besonders geeignet wegen starker Formelsprache

---

## 7. Abgleich mit Gemini/ChatGPT — was Grok zusätzlich liefert

- **Cursor_ (Heidelberg)** als Zeitschrift — bei Gemini/ChatGPT nicht genannt, potenziell idealer Ort für das Paper
- **Vetus Testamentum und Biblica** als internationale Alternativen
- **DtrH als dritter Testfall** — bei ChatGPT nur P/non-P und Jesaja
- **Van Peursen 2023** (Open Book Publishers) — neuere Quelle als die 2018/2019er
- **Bruno Cesar Lima et al. (2025)** — systematischer Review, wichtig für Related Work
- **STEPBible-Data und MACULA Hebrew** als zusätzliche Korpora
- **Yoffe hat bereits TF-IDF benutzt** — kritisch für die Abgrenzung des eigenen Beitrags
- Detailliertere ETCBC-Personenliste (Naaijer, Kalkman, Glanz, Sikkel, Dyk)
