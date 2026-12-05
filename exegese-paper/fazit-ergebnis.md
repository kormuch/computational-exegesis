# Ergebnis und Fazit

## Ergebnis der Analyse

Die systematische Gegenüberstellung der acht klassischen exegetischen Methoden (nach Becker 2021) mit verfügbaren Verfahren der Computerlinguistik und des maschinellen Lernens ergibt ein differenziertes Bild, das sich in drei Zonen gliedern lässt.

### Zone 1: Algorithmisch überlegene Methoden

Die Schritte Textkritik, Literarkritik und Traditionsgeschichte enthalten Kernoperationen, die algorithmisch nicht nur reproduzierbar, sondern dem menschlichen Exegeten überlegen sind.

**Textkritik** besteht operativ im Variantenvergleich über Handschriften und in der Anwendung formaler Regeln (lectio difficilior, lectio brevior, Klassifikation von Schreiberfehlern). Sequence-Alignment-Algorithmen und Edit-Distance-Metriken leisten das schneller, vollständiger und fehlerfreier als der menschliche Blick auf den kritischen Apparat.

**Literarkritik** — die Identifikation von Dubletten, Widersprüchen, Spannungen und Spracheigentümlichkeiten — ist im Kern Stilometrie und Konsistenzanalyse. Dershowitz et al. (2015) haben gezeigt, dass unüberwachtes Clustering auf Vokabularebene die Priesterschrift vom non-P-Material im Pentateuch mit über 90% Genauigkeit trennt — ohne jede Kenntnis der Quellenhypothese, ohne theologisches Vorwissen, ohne hermeneutischen Zirkel. Der Algorithmus reproduziert in Sekunden, was die Exegese seit Wellhausen in zwei Jahrhunderten erarbeitet hat.

**Traditionsgeschichte** ist, wie Becker selbst betont, wesentlich Konkordanzarbeit: Schlüsselbegriffe aufspüren, stereotype Wendungen über das gesamte Korpus verfolgen, geprägte Sachgehalte identifizieren. TF-IDF und Kookkurrenzanalyse sind die algorithmische Form exakt dieser Operation — und sie operieren über Korpora, die kein einzelner Mensch in einem Forscherleben vollständig durcharbeiten kann.

### Zone 2: Algorithmisch unterstützbare, aber nicht ersetzbare Methoden

Formgeschichte, Überlieferungsgeschichte und Redaktionsgeschichte enthalten formalisierbare Teiloperationen, deren Interpretation jedoch menschliches Urteil erfordert.

**Formgeschichte** als Gattungsbestimmung ist ein Klassifikationsproblem, das Supervised-ML-Verfahren gut lösen können — vorausgesetzt, die Trainingsdaten (d.h. die Gattungszuweisungen der bisherigen Forschung) sind vorhanden. Der „Sitz im Leben" als sozialgeschichtliche Rückfrage entzieht sich jedoch der Formalisierung: Er erfordert kontextuelles Wissen über Institutionen (Kult, Recht, Weisheit), das nicht im Text selbst steckt.

**Redaktionsgeschichte** ist die Identifikation bewusster Eingriffe mit theologischer Absicht. Change-Point-Detection und Stilbruchanalyse können Eingriffsstellen lokalisieren. Aber die entscheidende Frage — *welches theologische Programm* verfolgt der Redaktor? — setzt ein Verstehen von Intention voraus, das über Mustererkennung hinausgeht.

**Überlieferungsgeschichte** ist methodisch ohnehin spekulativ (Becker 2021, 76–89). Pattern-Matching kann formelhafte Wendungen und Erzählschemata identifizieren, aber die Rekonstruktion einer mündlichen Vorstufe bleibt notwendig hypothetisch — für Mensch und Maschine gleichermaßen.

### Zone 3: Hermeneutik

Die historische Aussageabsicht und Interpretation — Beckers achter Schritt — ist die Synthese aller Ergebnisse und die Frage nach der Textbedeutung. Hier greift Gadamers Einsicht: Verstehen vollzieht sich als Horizontverschmelzung zwischen Text und Leser, nie voraussetzungslos, immer im Dialog.

Ein LLM kann diesen Schritt simulieren. Es kann eine kohärente Exegese generieren, mit Fußnoten, in akademischem Stil, unter Einbeziehung von Sekundärliteratur. Aber es halluziniert Referenzen, erfindet Konsense, und seine „Horizontverschmelzung" ist die statistische Mitte seines Trainingskorpus, nicht die Begegnung eines verstehenden Subjekts mit dem Text.

Die Frage, ob das ein prinzipieller oder nur ein gradueller Unterschied zur menschlichen Exegese ist, kann dieser Aufsatz nicht beantworten. Er kann sie nur stellen — und zeigen, dass sie sich durch die technische Entwicklung nicht erledigt, sondern verschärft.

---

## Die Korpus-Achse als Verstärker

Die Provokation steigert sich nicht nur über die methodische Komplexität der Algorithmen, sondern über eine zweite Achse: die Breite des einbezogenen Korpus.

| Korpus | Was der Algorithmus kann | Was vom Exegeten bleibt |
|--------|--------------------------|------------------------|
| Nur Primärtext (AT hebräisch) | Quellenscheidung, Stilometrie, Wortfrequenz | „Er kennt die Forschungsgeschichte nicht" |
| + Altorientalische Vergleichstexte | Religionsgeschichtlicher Vergleich, Parallelenerkennung | „Er versteht den kulturellen Kontext nicht" |
| + Sekundärliteratur (Kommentare, Aufsätze) | Konsensermittlung, Forschungstrends, Positionsvergleich | „Er kann nicht urteilen" |
| + Forschungsgeschichte (200 Jahre) | Paradigmenwechsel erkennen, blinde Flecken identifizieren | „Er kann nicht verstehen" |

Jede Erweiterung des Korpus entkräftet den vorherigen Einwand und zwingt den Kritiker auf die nächste Verteidigungslinie. Am Ende bleibt nur die philosophische Frage: Ist „Verstehen" an menschliche Kognition gebunden — oder ist es eine Eigenschaft, die aus hinreichend komplexer Textverarbeitung emergiert?

---

## Fazit

Die exegetischen Methoden der historisch-kritischen Bibelwissenschaft sind nicht, wie die Disziplin implizit voraussetzt, wesentlich hermeneutische Akte. Sie sind zu einem erheblichen Teil formale Operationen auf Text: Variantenvergleich, Konsistenzprüfung, Vokabularstatistik, Musterabgleich, Klassifikation. Dass sie von Menschen durchgeführt werden, ist historisch kontingent, nicht methodisch notwendig.

Diese Einsicht ist nicht neu in der Informatik — dort wird sie unter „Computational Source Criticism" verhandelt (Dershowitz 2015, Bühler 2024, Yoffe 2025). Sie ist aber neu in der Theologie, wo sie bislang nicht rezipiert wurde. Die Forschungslücke liegt nicht im Tool, sondern in der hermeneutischen Reflexion: Was bedeutet es für den Offenbarungsbegriff, wenn der Text algorithmisch besser durchdrungen werden kann als durch menschliche Lektüre? Was bedeutet es für die Exegese als Wissenschaft, wenn ihre Kernoperationen formalisierbar und automatisierbar sind?

Das Stufenmodell dieses Aufsatzes erzwingt eine Antwort, weil es den Leser Stufe für Stufe in die Zustimmung führt. Wer eine Konkordanz akzeptiert, kann TF-IDF nicht prinzipiell ablehnen — beides zählt Wörter. Wer TF-IDF akzeptiert, kann Clustering nicht prinzipiell ablehnen — beides gruppiert Befunde. Wer Clustering akzeptiert, kann Supervised ML nicht prinzipiell ablehnen — beides klassifiziert. Die Summe kleiner, jeweils rationaler Übergänge führt an einen Punkt, an dem die Maschine exegetische Arbeit leistet — und der Leser dem bereits implizit zugestimmt hat.

Die Grenze verläuft nicht zwischen Werkzeug und Hermeneutik. Sie verläuft zwischen Mustererkennung und Bedeutungszuschreibung. Aber diese Grenze ist nicht so stabil, wie die Theologie es sich wünscht. Denn die Ergebnisse der Mustererkennung — Quellenscheidung, Gattungszuweisung, Traditionsströme — *sind* das Material, aus dem Exegese ihre Schlüsse zieht. Wenn die Maschine das Material liefert, liefert sie dann nicht auch schon die Schlüsse?

Die ehrliche Antwort ist: teilweise ja. Und die Theologie muss sich entscheiden, ob sie das als Bedrohung oder als Erkenntnis versteht.
