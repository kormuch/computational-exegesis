# Recherche-Ergebnisse (Gemini, 2026-08-16)

> Quelle: Gemini-Recherche. Angaben zu Autoren, DOIs und Zeitschriften-Details müssen verifiziert werden.

---

## 1. Bestehende Forschung: ETCBC & Computational Linguistics + Hebrew Bible

Das **Eep Talstra Centre for Bible and Computer (ETCBC)** an der VU Amsterdam (gegründet von Eep Talstra, heute u.a. geleitet von Wido van Peursen) ist die weltweit führende Institution für computergestützte Analyse der Hebräischen Bibel.

**Was sie gemacht haben:**
- Umfassende maschinenlesbare morphologische und syntaktische Datenbank der Biblia Hebraica Stuttgartensia (BHS)
- *Form-to-function*-Methodik: formale Oberflächenmerkmale (Morphologie, Wortarten, Phrasen-/Klauselstrukturen) vor funktionalen Labels
- Plattformen: **SHEBANQ** (Annotations for Queries and Analysis) und Python-Paket **Text-Fabric**

**Wo sie aufhören:**
- Liefern hochgranulare sprachliche Daten (*Data Creation* und *Syntactic Querying*)
- Keine automatisierten exegetischen Thesen oder Mustererkennungen zur Lösung literarkritischer Probleme (z.B. Quellenscheidungen)
- Computer = hochentwickeltes *Findebuch*, nicht eigenständiger Analyst

**Weitere Literatur:**
- Cynthia Miller-Naudé & Jacobus A. Naudé (2018): *New Directions in the Computational Analysis of Biblical Hebrew Grammar*, Journal for Semitics, 27(1). (DOI: 10.25159/1013-8471/4628)
- *Computational Detection of Intertextual Parallels in Biblical Hebrew* (arXiv:2506.24117, 2025) — Modelle wie E5 und AlephBERT für Parallelen-Erkennung

---

## 2. Abgrenzung: NLP als Ersatz vs. Unterstützung

**Forschungsstand:**
- Nahezu gesamte Literatur verortet NLP als **Unterstützungswerkzeug** ("Computer-Aided Exegesis", "Digital Tools to Complement Manual Approaches")
- Konsens: Algorithmen entlasten, aber hermeneutisches Urteil bleibt menschlich

**Die Forschungslücke:**
- Ein Paper, das argumentiert, dass datengetriebene NLP-Verfahren (TF-IDF, Clustering, Stylometrie) klassische Exegese in der Mustererkennung **übertreffen und in Teilbereichen ablösen** können, existiert nicht
- Argument: Menschliche Exegeten sind durch kognitive Biases, Schulmeinungen und begrenzte Speicherkapazität limitiert — statistische Gewichtsverfahren arbeiten unvoreingenommen auf Wort-/Dokumentenebene

---

## 3. Frei verfügbare AT-Korpora

| Korpus | Sprache | Beschreibung | TF-IDF-Eignung |
|---|---|---|---|
| **ETCBC / Text-Fabric** | Hebräisch | Morphologisch/syntaktisch getaggte BHS via GitHub | Exzellent (lemmatisiert, exakte Wortidentifikation) |
| **Open Scriptures Hebrew Bible (OSHB)** | Hebräisch | Morphologisch analysierter Westminster Leningrad Codex, GitHub | Sehr gut (direktes Python-Parsing) |
| **OSIS-XML / Lutherbibel / Zürcher** | Deutsch | Historische + moderne Übersetzungen in XML | Sehr gut (deutschsprachige stilometrische Vergleiche) |

---

## 4. Ziel-Zeitschriften

| Zeitschrift | Verlag | Profil | Einreichung |
|---|---|---|---|
| **Zeitschrift für die alttestamentliche Wissenschaft (ZAW)** | De Gruyter | Führendes internationales AT-Organ, offen für methodische Innovation | Double-Blind-Peer-Review, 20–30 Seiten, englische Abstracts |
| **Zeitschrift für Theologie und Kirche (ZThK)** | Mohr Siebeck | Historisch-kritische Theologie, interdisziplinär | Einreichung an Redaktion (Uni Münster), max. 50.000 Zeichen, anonymisiert |
| **Biblische Notizen (BN)** | Herder | Kurze, risikofreudigere Beiträge, exegetische Detailfragen | Redaktionelle Prüfung + Peer Review, 10–15 Seiten |

---

## 5. Geeignete exegetische Testfälle

### Testfall 1: Quellenscheidung im Pentateuch (J, E, D, P)
- **Problem:** Zuschreibung von Textabschnitten (Genesis-Exodus) zu Verfasserschichten basiert auf spezifischen Vokabeln (*Elohim* vs. *YHWH*, Kultbegriffe wie *Edut*, *Shabbat*)
- **TF-IDF-Ansatz:** Dokumentenweises Clustering (nach Kapiteln/Perikopen) filtert mathematisch exakt Terme mit disjunktiver Signifikanz für bestimmte Schichten heraus — deckt subtile stilistische Cluster auf, die manueller Exegese verborgen bleiben

### Testfall 2: Proto- vs. Deuterojesaja (Jesaja 1–39 vs. 40–55)
- **Problem:** Einheitlichkeit von Jes 40–55 wurde jahrzehntelang über Wortstatistiken geführt (Häufigkeit von *bara'*, *ga'al* etc.)
- **TF-IDF-Ansatz:** Gewichtet Terme nach Spezifität für einzelnes Dokument im Korpus — berechnet präzise, welche theologischen Leitbegriffe Jes 40–55 statistisch signifikant von Jes 1–39 abgrenzen. Objektiviert die traditionelle stilometrische Exegese
