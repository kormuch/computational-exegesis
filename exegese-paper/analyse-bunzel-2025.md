# Analyse: Bunzel/Hübner (2025) — Bibel und KI: Einführung in eine KI- und computergestützte Exegese

**Quelle:** Bunzel, Marlen / Hübner, Lisa (2025): Bibel und KI: Einführung in eine KI- und computergestützte Exegese. Qucosa / TU Dresden. CC BY-SA. 86 Folien.

**Datei:** `../2025_Bunzel_BibelUndKI_Qucosa-TUD.pdf`

**Analysedatum:** 2026-11-15

---

## Zusammenfassung

Lehrpräsentation für Theologiestudierende. Führt in bestehende digitale Bible-Tools und Datenbanken ein, zeigt Distant-Reading-Methoden mit existierenden Web-Tools (eAQUA, Voyant Tools) und testet ChatGPT-Prompting für einfache Exegeseschritte (Übersetzung, Konkordanzarbeit).

## Inhalt im Detail

### 1. Bible-Tools & Datenbanken (Folien 3-10)
Auflistung und Vorführung existierender Plattformen:
- Bibleserver.com (dt. Übersetzungen, Chatbot Nikodemus.AI)
- die-bibel.de (BHS, LXX, Vulgata)
- stepbible.org, scripture4all.org, semanticdictionary.org
- BHt (Biblia Hebraica transcripta, LMU München)
- DAHPN (Datenbank althebräischer Personennamen)
- Sefaria (hebräische Bibel + Wörterbuch)

### 2. Annäherung an Originaltexte (Folien 11-63)

**Close Reading vs. Distant Reading** (nach Franco Moretti):
- Close Reading: Einzeltexte, manuelle Annotation, Methoden der kritischen Textexegese
- Distant Reading: Textkorpora, computergestützte quantitative Analyse, digitale Visualisierung
- These: Beide sind keine Gegensätze, sondern haben Überschneidungspunkte

**Hebräische Tools** (Folien 13-16):
- Workflow: dt. Wort → Interlinearübersetzung → BHt → Lexem/Basis → Konsonantensuche → Belegstellen
- Sefaria und DAHPN als ergänzende Datenbanken

**Griechische Tools** (Folien 17-63):
- Forschungsfrage-Typen: sozial (Figurenauftreten) vs. semantisch (Wortbedeutung)
- Methoden: Frequenzanalyse, Netzwerkanalyse, Topic Modeling (LDA)
- **eAQUA**: Kookkurrenzanalyse auf griechischen Korpora (OGL Greek, Codex Sinaiticus, etc.), Netzwerkvisualisierung mit Frequenz- und Log-Likelihood-Maß
- **Voyant Tools**: Corpus Terms (Frequenzanalyse), Kollokationen (Kookkurrenz), Themen (Topic Modeling via LDA)
- Ergebnis am Beispiel "Maria": Frequenzanalyse = 47 Belege, Netzwerkanalyse zeigt Kollokation mit "Mutter", Topic Modeling nur begrenzt sichtbar

**Fazit Folie 63:** "Die Tools ersetzen keine eigene Forschung. Sie dienen lediglich der Unterstützung."

### 3. KI-Chatbots bei der Exegese (Folien 64-73)

Methodenschritte der Exegese aufgelistet (Folie 64):
1. Festlegung des Textes
2. Übersetzung
3. Textkritik
4. Literarkritik
5. Strukturanalyse
6. Inhaltsanalyse
7. Gattungskritik & Sitz im Leben
8. Traditionskritik & Überlieferungskritik
9. Redaktionskritik

Nur **Übersetzung und Konkordanzarbeit** werden mit ChatGPT durchgespielt. Iteratives Prompting: unpräziser Prompt → präziserer Prompt → Prompt mit hebräischem Originaltext + Wortanalyse.

Schlussfolgerungen (Folie 67):
- Richtigkeitsprüfung erfordert Vorwissen
- Unpräzise Prompts = unbrauchbare Ergebnisse
- KI übersetzt nicht wirklich "aus dem Hebräischen", sondern reproduziert Trainingsmaterial

### 4. Kritische Reflexion (Folien 74-75)
Offen gelassene Fragen: Können KI-Tools die Arbeit mit Konkordanzen ersetzen? Erkenntnisse bleiben vage ("können hilfreich sein, wenn...").

### 5. Literatur
Sekundärliteratur: Moretti (2000, 2013), Garcés/Heilmann (2017), Wittig/Willkommen (2019), Slingerland et al. (2017), Volp (2020), Kobel/Volp (2022), Tschungall/Specht/Günther/Riepl (algorithmische Literarkritik).

---

## Einordnung gegenüber diesem Projekt

### Was Bunzel leistet
- Solide Einführung in existierende digitale Werkzeuge für Studierende
- Nützliche Auflistung der 9 exegetischen Methodenschritte (als Checkliste für unser Stufenmodell verwendbar)
- Voyant Tools und eAQUA als Referenzimplementierungen für unsere Stufen 0-1
- Bestätigt unsere These ex negativo: Bunzels Fazit ("Tools ersetzen keine Forschung") ist genau die Position, die unser Paper herausfordert

### Was Bunzel nicht leistet
- Keine hermeneutische Reflexion jenseits von "kritisch prüfen"
- Keine eigene algorithmische Arbeit (nur existierende Web-Tools bedient)
- KI-Einsatz beschränkt auf ChatGPT-Prompting für Übersetzung (unsere Stufe 5, aber ohne Bewusstsein für die Implikationen)
- Keine Auseinandersetzung mit Computational Source Criticism (Dershowitz, Yoffe)
- Kein Stufenmodell, keine Eskalationslogik, keine Ersetzungsfrage
- Methoden 3-9 (Textkritik bis Redaktionskritik) werden nicht mit KI durchgespielt

### Relevanz für unser Paper

| Verwendung | Detail |
|---|---|
| **Zitieren als Status Quo** | Beispiel dafür, wie KI in der theologischen Lehre aktuell eingesetzt wird: Werkzeugkatalog + einfaches Prompting |
| **Methodenschritte-Checkliste** | Folie 64 als Abgleich für unser Stufenmodell (exegetische Schritte → Algorithmen zuordnen) |
| **Kontrastfolie** | Bunzels "ersetzen keine Forschung" vs. unsere Frage "Was, wenn doch?" |
| **Tschungall/Riepl-Referenz** | Algorithmisch unterstützte Literarkritik (grammatikalische Analyse zur Bestimmung von Schreibstilen) — relevante Quelle für unsere Stufe 2-3, aus Bunzels Literaturverzeichnis |

### Keine Konkurrenz
Bunzel operiert auf dem Niveau einer Einführungsveranstaltung. Unser Projekt liegt konzeptionell zwei Ebenen darüber: eigene Tools statt existierende bedienen, Ersetzungsfrage statt Unterstützungsprämisse, Eskalationsmodell statt Werkzeugkatalog, Verbindung dreier getrennter Diskurse statt didaktische Einführung in einen.
