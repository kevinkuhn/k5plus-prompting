# Intro zu KI-Prompting für die öffentliche Verwaltung

K5Plus · Prompt-Schulungen 2026 · Beginner-Kurs. Durchführungen: 25.11. · 26.11. · 1.12. · 21.12.2026.

Der Text aller Folien dieser Schulung. Interaktive Figuren sind nur online sichtbar.

### Ablauf

Der rote Faden: zuerst verstehen, **was das Modell tut**, dann gut fragen, dann prüfen, was zurückkommt.

1. **60’ Input**
  - **Was KI kann und was nicht** – drei Begriffe, warum ein Sprachmodell rät, und warum es manchmal erfindet.
  - **Was tippe ich ein?** – Anweisung, Kontext, Form. Grosse Aufgaben in kleine Schritte teilen. Rückfragen verlangen.
  - **Gemeindealltag** – drei Aufgaben aus den K5-Gemeinden, alle nach demselben Muster.
  - **Vertrauen und Sicherheit** – du unterschreibst, nicht das Modell. Und die Ampel: was in welches Tool darf.
  - Dazwischen ein kurzer Halt für eure Fragen.
2. **30’ Übung**
  - Eine kurze Pause für alle, die mögen. Dann 15 Minuten für dich: eine Anfrage beantworten.
  - Für Schnelle gibt es eine zweite Übung: einen Amtstext verständlich machen.
  - Zum Schluss fünf Minuten für deine Idee und deine Rückmeldung im Formular.
3. **30’ Fragen**
  - Eure Fragen, und eure Ideen für die eigene Arbeit

Diese Seiten bleiben online. Du kannst während der Schulung mitlesen und die Übungen später wiederholen. Am Schluss kannst du die Folien und den Spickzettel herunterladen, und die Fachbegriffe stehen im Glossar.

## Was KI kann und was nicht

Was passiert eigentlich, wenn ich etwas eintippe?

### 01 · Drei Begriffe: Prompt, Sprachmodell, Token

Drei Wörter hörst du heute immer wieder. Mehr Fachsprache brauchst du nicht: **Prompt, Sprachmodell und Token**.

#### Prompt

Alles, was du der KI schreibst oder sagst: deine Frage, dein Auftrag, der Text, den du einfügst.

#### Sprachmodell (LLM)

Das Programm hinter ChatGPT, Copilot oder Claude. Es hat sehr viel Text gelesen und setzt deinen Prompt Stück für Stück fort. LLM steht für «Large Language Model».

#### Token

Die Stücke, in die das Modell Text zerlegt: ganze Wörter oder Wortteile. In Tokens wird gemessen, wie viel Text in ein Gespräch passt und was er kostet.

So sieht ein Satz in Tokens aus

Ein vereinfachter Tokenizer zum Ausprobieren. Echte Tokenizer zerlegen etwas anders, aber das Muster ist dasselbe: Häufige Wörter bleiben ganz, seltene und lange zerfallen in Stücke.

ChatGPT, Copilot und Claude sind Programme mit einem Eingabefeld. Dahinter arbeitet jeweils ein Sprachmodell. Der Prompt ist dein einziger Weg, ihm zu sagen, was du willst.

Mehr lesen

#### Chatbot, Assistent, Sprachmodell

Im Alltag sagen wir «die KI». Genauer sind es zwei Dinge: das Sprachmodell, das Text erzeugt, und das Programm darum herum mit Eingabefeld, Verlauf und Datei-Upload. Dasselbe Modell kann in verschiedenen Programmen stecken, und ein Programm kann zwischen mehreren Modellen wechseln.

#### Warum Tokens dich betreffen

Jedes Gespräch hat eine Obergrenze, gemessen in Tokens. Sehr lange Dokumente oder sehr lange Gespräche können sie erreichen; dann vergisst das Modell frühere Teile. Deutsche Wörter sind lang und brauchen mehr Tokens als englische. Für deine tägliche Arbeit spielt das selten eine Rolle.

#### Gleiche Frage, andere Antwort

Stellst du dieselbe Frage zweimal, bekommst du zwei leicht verschiedene Antworten. Das ist gewollt: Das Modell wählt bei jedem Stück unter mehreren wahrscheinlichen Fortsetzungen. «Neu generieren» heisst deshalb nicht, dass sich das Modell mehr Mühe gibt. Es würfelt neu.

### 02 · Ein Sprachmodell kann vor allem eines: sehr gut raten

Ein Sprachmodell ist ein Programm, das eine einzige Sache tut: Es **sagt das nächste Wort voraus**. Alles andere – Fragen beantworten, übersetzen, zusammenfassen – ergibt sich daraus.

Das Modell gibt jedem möglichen nächsten Token eine Wahrscheinlichkeit, wählt eines aus, hängt es an und beginnt von vorn. Die gezeigten Wahrscheinlichkeiten sind illustrativ und stammen nicht aus einem echten Modell.

Es hat riesige Mengen Text gelesen und dabei gelernt, welche Wörter üblicherweise auf welche folgen. Frag es etwas, und es setzt deinen Text fort – ein Token nach dem anderen.

Es ist keine Datenbank und keine Suchmaschine. Es kann vor allem eines: sehr gut raten.

Mehr lesen

#### Ein Wort nach dem anderen

Wenn du eine Nachricht sendest, schlägt das Modell keine Antwort nach. Es schaut sich den gesamten bisherigen Text an – deine Nachricht plus alles, was es selbst schon geschrieben hat – und berechnet für jeden Eintrag in seinem Vokabular, wie wahrscheinlich dieser Eintrag als Nächstes folgt. Es wählt einen aus, fügt ihn an den Text an und beginnt von vorn. Eine Antwort von 200 Wörtern bedeutet rund 250 solcher Runden (Wörter und Tokens sind nicht ganz dasselbe).

Nichts wird aus einem Speicher fertiger Sätze abgerufen. Jedes Token wird neu berechnet – aus den Zahlen im Inneren des Modells und dem Text, der vor ihm liegt.

#### Ein Schritt, immer wieder

Alles, was ein Sprachmodell tut, ist dieser eine Schritt, der immer wieder abläuft:

1. **Dein Text.** Der bisherige Text, wie du ihn eingegeben hast: «Legen weisse Hühner weisse».
2. **Tokens.** Der Text wird in Stücke aus einer festen Liste zerlegt, und jedes Stück ist eine Zahl.
3. **Das Modell.** Ein Transformer: Milliarden gelernter Zahlen, eingestellt durch das Erraten verdeckter Wörter in Milliarden von Texten.
4. **Wahrscheinlichkeiten.** Eine Bewertung für jedes Token, das es kennt: «Eier» 0,72, «Federn» 0,11, «Küken» 0,06 … «Käse» 0,01.
5. **Eines auswählen.** «Eier» wird gewählt, an den Text angehängt – und alles läuft mit dem längeren Text noch einmal durch.

Die einzige Ausgabe des Modells ist jedes Mal diese Liste von Wahrscheinlichkeiten für das nächste Token. Es gibt keinen eigenen Schritt, in dem zuerst die ganze Antwort entworfen und dann ausgeschrieben würde.

#### Woher kommt das Wissen?

Aus Mustern im Text, mit dem es trainiert wurde. Während des Trainings sieht das Modell Billionen von Wörtern und passt Milliarden interner Zahlen so an, dass seine Vorhersagen besser werden. Was es «weiss», ist in diesen Zahlen als statistische Tendenz gespeichert, nicht als Fakten in einer Tabelle. Deshalb kann es auch mit voller Überzeugung falsch liegen: Eine plausible Fortsetzung und eine wahre sind nicht dasselbe.

#### Warum sieht Vorhersage wie Verstehen aus?

Weil gutes Vorhersagen schwierig ist. Um das nächste Wort in einem Physiklehrbuch, einem Gerichtsurteil, einem Rezept oder einem Witz zu erraten, muss das Modell Grammatik, Fakten, Stil und einen Teil der Logik erfassen, die Sätze miteinander verbindet. Niemand hat diese Fähigkeiten bewusst eingebaut; es sind schlicht die Fähigkeiten, die dem Modell beim Vorhersagen von Text geholfen haben. Ob das schon «Verstehen» ist, wird ernsthaft diskutiert – aber es reicht, um nützlich zu sein.

#### Was es nicht ist

Ein Sprachmodell surft nicht im Web, benutzt keinen Taschenrechner und erinnert sich nicht an dein letztes Gespräch – es sei denn, die Software um es herum fügt diese Fähigkeiten hinzu. Es hat keine Absichten und keinen Zugang zur Wahrheit – nur zu Text und den Mustern darin.

### 03 · Die KI erfindet manchmal Dinge

Das Modell ist dafür gebaut, **plausiblen Text zu erzeugen, nicht geprüfte Fakten**. Wenn es etwas nicht weiss, ist die plausibelste Fortsetzung oft eine selbstbewusst vorgetragene Erfindung.

Fünf Regeln zum Prüfen

1. **Gib den Text mit.** Lass die KI aus deinem Dokument arbeiten, nicht aus dem Gedächtnis.
2. **Prüfe jede Zahl, jeden Namen, jedes Datum und jeden Paragrafen** am Original.
3. **Frag nach der Stelle.** «Wo steht das im Text?» Dann schlägst du dort nach.
4. **Erlaube «Ich weiss es nicht».** Schreib dazu: «Wenn du etwas nicht sicher weisst, sag es, statt zu raten.»
5. **Lies, bevor du weiterleitest.** Du unterschreibst, nicht die KI.

**Besondere Vorsicht:** Quellenangaben, Zitate, Links, Gerichtsurteile, exakte Zahlen und alles, was erst vor kurzem geschehen ist.

Eine falsche Antwort liest sich genauso flüssig wie eine richtige. Darum hilft nur der Vergleich mit dem Original.

2023 verhängte ein New Yorker Gericht eine Busse gegen zwei Anwälte, die einen Schriftsatz mit sechs von ChatGPT erfundenen Gerichtsfällen eingereicht hatten – samt Zitaten und Aktenzeichen. (Quelle [1](https://www.law.berkeley.edu/wp-content/uploads/archive/2025/12/Mata-v-Avianca-Inc.pdf))

Die KI lügt nicht. Sie hat keine Ahnung, dass sie falsch liegt.

Mehr lesen

#### Warum es passiert

Drei Gründe kommen zusammen. Erstens belohnt die Vorhersage des nächsten Tokens Flüssigkeit: Ein Satz, der sich gut liest, schneidet gut ab – ob er nun wahr ist oder nicht. Zweitens sind seltene Fakten nur schwach gespeichert – ein Fachartikel, der im Web zweimal erwähnt wird, hinterlässt eine schwächere Spur als einer, der zehntausendmal erwähnt wird, und das Modell kann eine schwache Erinnerung nicht von einer Vermutung aufgrund von Mustern unterscheiden. Drittens hat die Art, wie Modelle getestet werden, das Raten belohnt: In den meisten Benchmarks geben eine falsche Antwort und ein «Ich weiss es nicht» beide null Punkte, also sieht ein Modell, das immer rät, besser aus. (Quelle [2](https://openai.com/index/why-language-models-hallucinate/))

OpenAIs Analyse von 2025 liefert ein eindrückliches Beispiel: In einem Faktentest machte ein Modell, das in 52 % der Fälle die Antwort verweigerte, bei 26 % der Fragen Fehler, während ein älteres Modell, das fast nie verweigerte, in 75 % der Fälle falsch lag – und allein nach Trefferquote trotzdem besser abschnitt. (Quelle [2](https://openai.com/index/why-language-models-hallucinate/))

Es ist wie in einer Multiple-Choice-Prüfung: Wenn eine leere und eine falsche Antwort beide null Punkte geben, ist Raten die bessere Strategie. Halluzination ist deshalb nicht nur ein Fehler, sondern eine Folge davon, wie Modelle trainiert und bewertet werden. Bessere Anreize, das Abstützen auf Quellen und Werkzeuge können sie verringern, aber nicht ganz beseitigen. (Quelle [2](https://openai.com/index/why-language-models-hallucinate/))

#### Zwei Arten, falsch zu liegen

Die Forschung unterscheidet zwei Arten von Halluzination; bei beiden liest sich die Antwort gleich flüssig. (Quelle [3](https://arxiv.org/abs/2311.05232))

- **Faktentreue – falsch über die Welt:** ein falsches Datum, eine falsche Zahl oder ein falsches Gesetz; ein erfundener Fachartikel, ein erfundenes Buch oder Gerichtsurteil; ein erfundenes Detail über eine reale Person oder Firma. Abhilfe: dem Modell die Fakten geben (Dokumente, Suche, Werkzeuge).
- **Quellentreue – falsch über deine Eingabe:** Es ignoriert die Anweisung (aus «drei Sätzen» werden zehn), widerspricht dem Dokument, das du ihm gegeben hast (im Dokument steht 15. März, in der Antwort 31. März), oder widerspricht sich innerhalb einer Antwort selbst. Abhilfe: die Antwort mit der Quelle abgleichen.

#### Keine Lüge

Es gibt keine Täuschungsabsicht; das Modell hat keine Ahnung, dass es falsch liegt. Forschende bevorzugen manchmal das Wort «Konfabulation», entlehnt aus der Neurologie: eine flüssige Erfindung, die eine Lücke füllt.

#### Wo besondere Vorsicht gilt

Quellenangaben, Zitate, URLs, Gerichtsfälle, exakte Zahlen und Daten, medizinische Dosierungen, Biografien wenig bekannter Personen, alles in einer kleinen Sprache, alles, was nach dem Ende der Trainingsdaten des Modells geschehen ist – und jede Frage, deren wahre Antwort lautet: «Das gibt es nicht.»

#### Was hilft

Gib dem Modell das Quellenmaterial, statt dich auf sein Gedächtnis zu verlassen. Lass es im Web suchen oder Code ausführen. Verlange Quellenangaben, und prüfe diese. Bitte es, Unsicherheit zu benennen, und verwende für Aufgaben mit Logik ein Reasoning-Modell. Insgesamt sinken die Halluzinationsraten, aber neuer heisst nicht automatisch sicherer: OpenAIs Reasoning-Modell o3 halluzinierte bei 33 % der Fragen zu Personen, doppelt so oft wie sein Vorgänger o1 (16 %) – teils, weil es mehr Fragen zu beantworten versucht. (Quelle [4](https://openai.com/index/o3-o4-mini-system-card/)) Die Rate ist nicht null und wird es auch nicht werden. Überprüfe deshalb alles, was wichtig ist. Nur eine von fünf Personen, die Chatbots für Nachrichten nutzen, sagt, sie vertraue den Antworten – vorläufig ein gesunder Instinkt. (Quelle [5](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary))

### 04 · Das Modell lernt nicht mit

Ein Sprachmodell wird durch deine Fragen nicht klüger. Es ist nach dem Training **eingefroren** – was sich mit jedem Gespräch verändert, ist nicht das Modell, sondern das, was der Anbieter über dich speichert.

Acht Wochen Nutzung. Oben das Modell: dieselbe Grösse, derselbe Wissensstand, bis der Anbieter eine neue Version veröffentlicht. Unten dein Konto beim Anbieter: gespeicherte Chats, Memory-Einträge und ein wachsendes Bild davon, wer du bist. (Quelle [6](https://openai.com/index/memory-and-new-controls-for-chatgpt/), [7](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance))

Wenn der Assistent nach ein paar Wochen «besser zu dir passt», dann nicht, weil das Modell gelernt hat – sondern weil die Software deine früheren Gespräche in den Prompt legt.

Das Modell kennt weder die Chats deiner Kollegin noch die von gestern, es sei denn, jemand fügt sie ein.

Mehr lesen

#### Ein Modell ist ein fertiges Produkt

Ein Sprachmodell wird einmal trainiert, auf einem festen Datensatz, der an einem bestimmten Datum endet – dem Wissensstand oder «Knowledge Cut-off». Die Anbieter veröffentlichen dieses Datum für jedes Modell. (Quelle [8](https://platform.claude.com/docs/en/models/overview)) Was danach geschah, weiss das Modell nicht: keine neue Verordnung, kein Wahlergebnis, kein Beschluss deiner Gemeinde. Es sei denn, du legst es in den Prompt (siehe Kontext mitgeben).

Nach dem Training werden die Milliarden Zahlen im Modell nicht mehr verändert. Jede deiner Fragen läuft durch dasselbe, unveränderte Modell. Die Antwort auf die tausendste Frage entsteht genau gleich wie die auf die erste.

#### Warum es sich trotzdem wie Lernen anfühlt

Drei Dinge erzeugen den Eindruck, das System werde mit der Zeit klüger:

- **Das laufende Gespräch.** Innerhalb eines Chats liest das Modell alles Bisherige mit. Korrekturen wirken – bis der Kontext zu lang wird (siehe Context Rot).
- **Memory und Personalisierung.** Viele Assistenten speichern Notizen über dich – Beruf, Vorlieben, wiederkehrende Aufgaben – und fügen sie unsichtbar in jeden neuen Prompt ein. (Quelle [6](https://openai.com/index/memory-and-new-controls-for-chatgpt/)) Das Modell «erinnert» sich nicht; es bekommt einen Zettel.
- **Neue Versionen.** Alle paar Monate erscheint ein neues Modell. Das ist ein Sprung, kein Wachstum – und er kommt aus dem Rechenzentrum des Anbieters, nicht aus deinen Chats.

#### Und die Sache mit «zum Training verwendet»?

Bei vielen frei zugänglichen Diensten dürfen deine Gespräche für das Training künftiger Modelle verwendet werden; oft lässt sich das in den Einstellungen abschalten. (Quelle [7](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance)) Aber auch dann geschieht nichts sofort: Die Daten fliessen – wenn überhaupt – Monate später in eine neue Version ein, gemischt mit Milliarden anderer Texte. Dein Prompt von heute verändert nicht die Antwort von morgen.

Das Modell kennt auch nicht die Gespräche anderer Personen. Fragst du, was deine Kollegin gestern eingegeben hat, bekommst du eine Erfindung, keine Auskunft. Was du eingibst, ist nicht öffentlich – es liegt in der Datenbank eines Unternehmens, das nicht deines ist.

#### Was das für den Datenschutz bedeutet

Die Trennung ist wichtig: Das *Modell* lernt nichts über dich. Die *Plattform* dagegen sammelt: jeden Chat, jede Korrektur, jedes hochgeladene Dokument, plus abgeleitete Merkmale. Ob und wie lange das gespeichert wird, wer Zugriff hat und wofür es verwendet werden darf, ist keine technische, sondern eine vertragliche Frage – das Thema des Kapitels Wohin deine Eingaben gehen.

### 05 · Wofür KI taugt – und wofür nicht

Überall dort, wo du das Ergebnis **selbst beurteilen** kannst, ist ein Sprachmodell eine echte Hilfe. Heikel wird es, wo es um exakte Fakten geht.

Das kann es gut

- Entwürfe für Briefe, Antworten und Mitteilungen
- Lange Protokolle und Berichte zusammenfassen
- Verfügungen und Merkblätter in einfache Sprache umformulieren
- Übersetzen
- Unordentliche Notizen strukturieren
- Drei Varianten eines Textes liefern
- Einen Entwurf kritisch gegenlesen

Das kann es schlecht

- Exakte Fakten ohne mitgelieferte Quelle
- Rechnen mit langen Zahlen
- Die aktuelle Rechtslage: Sein Wissen endet an einem Stichtag
- Lange Dokumente, die von der ersten bis zur letzten Seite stimmig bleiben müssen
- Wissen, was es nicht weiss

**Faustregel:** Für Fakten gibst du das Dokument mit. Für Rechnungen nimmst du einen Rechner.

Stärken und Schwächen heutiger Sprachmodelle in der Verwaltungsarbeit.

Die linke Spalte hat etwas gemeinsam: Du liest das Ergebnis und siehst sofort, ob es passt. Die rechte Spalte auch: Der Fehler sieht genauso überzeugend aus wie die richtige Antwort.

Mehr lesen

#### Sprache

Prompts auf Deutsch funktionieren gut. Schweizerdeutsch verstehen die Modelle einigermassen, schreiben es aber schlecht. Verlange Hochdeutsch mit Schweizer Rechtschreibung («ss» statt Eszett, Guillemets) und lege das einmal pro Gespräch fest.

#### Was daraus folgt

Nutze das Modell für den ersten Entwurf, nicht für das letzte Wort. Ein Brief mit einem falschen Paragrafen ist ein Brief mit deiner Unterschrift. Wie du prüfst, zeigt die Seite Gewohnheiten und Prüfen.

## Was tippe ich ein?

Die ersten eigenen Prompts.

### 06 · Was ist ein Prompt?

Ein Prompt ist alles, was du dem Modell schreibst: die Frage, die Anweisung, der eingefügte Text. Er ist **der einzige Weg**, dem Modell zu sagen, was du willst – und er ist nur so gut wie das, was du hineinlegst.

Ein Prompt aus drei Bausteinen: Anweisung, Kontext, gewünschte Form. Schalte Bausteine aus und ein und sende – die Antwort zeigt, was das Modell mit dem Rest anfangen kann. Oben rechts wechselst du zwischen ChatGPT, Copilot und Claude: Das Eingabefeld sieht jedes Mal etwas anders aus, der Prompt bleibt derselbe. Die drei Oberflächen sind vereinfacht nachgebaut. Die Antworten sind nachgestellt; die Prinzipien stammen aus den Leitfäden der Anbieter. (Quelle [9](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), [10](https://developers.openai.com/api/docs/guides/prompt-engineering))

Das Modell sieht weder deinen Bildschirm noch deine Ablage noch die E-Mail, die du gerade gelesen hast. Es kennt nur den Text im Eingabefeld. Fehlt dort etwas, muss es raten – oder nachfragen.

Ein Prompt kann ein Satz sein oder zwanzig Seiten. Was zählt, ist nicht die Länge, sondern ob Anweisung, Kontext und gewünschte Form drin sind.

Mehr lesen

#### Drei Bausteine

Fast jeder brauchbare Prompt enthält drei Dinge. Die **Anweisung** sagt, was zu tun ist: beantworten, zusammenfassen, übersetzen, prüfen, entwerfen. Der **Kontext** ist das, worauf sich die Anweisung bezieht: die Anfrage einer Einwohnerin, ein Protokoll, ein Reglement, deine Stichworte. Die **Form** beschreibt, wie die Antwort aussehen soll: Länge, Ton, Sprache, Aufbau, Anrede.

Lässt du einen Baustein weg, ersetzt das Modell ihn durch eine Annahme. Ohne Anweisung fragt es zurück oder fasst zusammen. Ohne Kontext erfindet es Beispiele oder schreibt allgemein. Ohne Form bekommst du den Standard: mittellang, mit Aufzählungspunkten, in der Tonlage, die das Modell am häufigsten gesehen hat.

#### Alles im Gespräch ist Prompt

Der Prompt ist nicht nur deine erste Nachricht. Bei jeder weiteren Nachricht schickt die Software das ganze bisherige Gespräch mit – deine Fragen, die Antworten des Modells, hochgeladene Dokumente. Das Modell «erinnert» sich nicht; es liest jedes Mal alles von vorn. Deshalb wirkt eine Korrektur («kürzer, förmlicher») so gut: Sie wird Teil des Prompts für die nächste Antwort. Wie viel in dieses Gespräch passt, zeigt das Kapitel zum Kontextfenster.

#### Was ein Prompt nicht ist

Ein Prompt ist keine Suchanfrage. Bei einer Suchmaschine reichen drei Stichworte, weil sie nur Dokumente findet. Ein Sprachmodell schreibt selbst und braucht dafür Absicht und Zusammenhang. Ein Prompt ist auch kein Befehl an eine Maschine, die ihn exakt ausführt: Zweimal derselbe Prompt gibt zwei leicht verschiedene Antworten. Und ein Prompt ist kein Zauberspruch. Es gibt keine geheimen Formeln; es gibt nur klar oder unklar gesagt, was du willst.

#### Ein Beispiel aus dem Alltag

Eine Sachbearbeiterin der Einwohnerdienste erhält die Anfrage: «Ich habe gehört, die Parkkarten werden teurer. Stimmt das, und wo verlängere ich?» Der schwache Prompt lautet: «Antworte auf diese Mail.» Das Modell kennt weder den neuen Preis noch die Öffnungszeiten und wird höflich um die Anfrage herumschreiben. Der starke Prompt enthält die Anfrage, die zwei Fakten aus dem Gemeinderatsbeschluss und die Vorgabe «höflich, Sie-Form, maximal 120 Wörter». Erst dann hat das Modell alles, was auch eine neue Kollegin bräuchte.

Genau das ist die Grundhaltung dieses Kurses: Behandle das Modell wie eine fähige neue Mitarbeiterin, die alles gelesen hat, aber nichts über deine Stelle, deine Akten und deine Gemeinde weiss. (Quelle [9](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview))

### 07 · Kontext schlägt Rolle

Je genauer du beschreibst, was du willst, desto besser die Antwort. Eine Rolle («Stell dir vor, du bist Kommunikationsverantwortliche einer Gemeinde») ist dabei **nur ein Teil des Kontexts** – und meist der schwächste.

Dieselbe Bitte, zweimal. Jeder hervorgehobene Teil des konkreten Prompts erspart dem Modell eine Vermutung. Unten: Was eine Rollenanweisung leistet – und was der Kontext bereits enthält. Prinzipien aus den Leitfäden der Anbieter. (Quelle [11](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct), [9](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview))

«Du bist ein Experte» sagt dem Modell nichts, was es nicht ohnehin versucht. «Wir sind die Kommunikationsstelle der Gemeinde und schreiben für alle Haushalte» sagt ihm alles: wer liest, was zählt, welche Sprache passt.

Stell dir vor, du instruierst eine fähige neue Kollegin: Du würdest ihr nicht eine Rolle zuweisen, sondern die Situation erklären.

Mehr lesen

#### Mehr Beschreibung, bessere Antwort

Die verlässlichste Regel beim Prompten ist unspektakulär: Je mehr du über Situation, Zweck, Zielpublikum und Vorgaben sagst, desto weniger muss das Modell raten. (Quelle [11](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct)) Ein Prompt mit sechs Sätzen Zusammenhang ist kein Zeichen von Umständlichkeit, sondern der Unterschied zwischen einem Text, den du umschreiben musst, und einem, den du nur noch prüfst. Die Anbieter selbst empfehlen genau das: klar, direkt und ausführlich formulieren. (Quelle [9](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview))

#### Die Rollenfrage

Viele Anleitungen beginnen mit «Stell dir vor, du bist ein …». Du musst das nicht. Eine Rolle ist nichts anderes als komprimierter Kontext: «Du bist Kommunikationsverantwortliche» ist die Kurzform von «Du schreibst für Leute, die keine Fachbegriffe kennen, wenig Zeit haben und wissen wollen, was sich für sie ändert». Wenn du den Zusammenhang ohnehin beschreibst – Team, Auftrag, Leserschaft, Grenzen –, ergibt sich die Rolle von selbst. Technisch wirkt eine Rollenangabe, indem sie den Ton und die Perspektive der Antwort verschiebt; das ist der Mechanismus, den die Anbieter dokumentieren. (Quelle [12](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role)) Denselben Effekt erzielt der ausführliche Kontext – nur präziser.

#### Wann eine Rolle trotzdem hilft

Eine Rollenanweisung ist dann nützlich, wenn du eine Perspektive willst, die nicht aus der Situation folgt. «Lies diesen Entwurf als kritische Leserin, die noch nie mit der Verwaltung zu tun hatte» bringt etwas, weil der Text sonst aus der Innensicht beurteilt würde. «Antworte wie eine Juristin, die auf Risiken achtet» lenkt die Aufmerksamkeit auf einen Aspekt. In beiden Fällen ist die Rolle eine Ergänzung des Kontexts, kein Ersatz.

#### Das Gegenmuster: Rolle ohne Kontext

«Du bist ein weltklasse Kommunikationsprofi. Schreib eine Medienmitteilung.» Das Modell weiss danach weder, worum es geht, noch für wen, noch wie lang. Es liefert eine generische Mitteilung mit erfundenem Inhalt. Vergleich: «Die Gemeinde eröffnet am 3. März 2027 den neuen Werkhof. Angehängt: die Eckdaten und ein Zitat des Gemeindepräsidenten. Zielpublikum: Lokalpresse. Länge: 250 Wörter, sachlich, Schweizer Rechtschreibung.» Kein Wort über eine Rolle – und trotzdem ein brauchbarer Entwurf.

#### Eine Faustregel

Schreib den Prompt so, wie du einer neuen Kollegin die Aufgabe erklären würdest, die zwar alles gelesen hat, aber deine Gemeinde nicht kennt: Wer sind wir, was haben wir, was brauchen wir, wie soll es aussehen, was darf nicht passieren. Wenn du dazu noch sagst «frag nach, wenn dir etwas fehlt», hast du den Prompt aus dem Kapitel Rückfragen.

### 08 · Grosse Aufgaben in kleine Schritte teilen

«KI soll mir dabei helfen, …» Der Satz endet meistens mit einer Aufgabe, die viel zu gross ist. Teile sie in **Schritte, die du prüfen kannst**.

Vier Aufgaben, wie sie in den K5-Gemeinden gerade anstehen könnten. Schalte um auf «So klappt es». Die Themen stammen aus aktuellen Mitteilungen von Kriens und Ebikon. (Quelle [13](https://www.stadt-kriens.ch/politik-und-verwaltung/aktuelle-nachrichten.page/1845/news/25685), [14](https://www.stadt-kriens.ch/stadtbuero/dienstleistungen/rechtssammlung.page/508), [15](https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost))

Von A nach Z in einem Prompt klappt selten. Zwischen A und Z liegen viele Entscheide, die das Modell nicht für dich treffen kann.

Ein guter Schritt hat ein Ergebnis, das du in einer Minute beurteilen kannst.

Mehr lesen

#### Woran du einen zu grossen Auftrag erkennst

Du könntest ihn auch einer neuen Kollegin nicht in einem Satz übergeben. «Führe das neue Reglement ein» ist ein Projekt. «Formuliere aus diesem Reglement zehn Fragen und Antworten, je mit Artikelangabe» ist ein Auftrag.

#### Warum kleine Schritte besser sind

- **Du kannst prüfen.** Zehn Antworten mit Artikelangabe schlägst du nach. Ein ganzes Einführungskonzept nicht.
- **Fehler bleiben klein.** Ein Fehler im dritten Schritt fällt auf, bevor der vierte darauf aufbaut.
- **Du bleibst am Steuer.** Zwischen den Schritten entscheidest du, wie es weitergeht.

#### So zerlegst du eine Aufgabe

Frag dich: Was wäre das erste Zwischenergebnis, das ich jemandem zeigen könnte? Das ist dein erster Prompt. Du kannst auch das Modell fragen: «Ich möchte grosse Aufgabe. Schlage mir vor, in welche Schritte ich das teilen soll. Schreib noch nichts aus.»

### 09 · Lass dir Fragen stellen

Du musst nicht alles vorausdenken. Bitte das Modell, **zuerst Fragen zu stellen** – es weiss besser als du, was ihm für eine gute Antwort fehlt.

Ein Gespräch in drei Zügen: Auftrag mit der Bitte um Rückfragen, vier Fragen des Modells, deine kurzen Antworten – dann der Entwurf. Jede beantwortete Frage ist eine Vermutung weniger. (Quelle [11](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct))

Ohne Rückfragen entscheidet das Modell selbst über Zielgruppe, Länge, Sprache und Inhalt – und du merkst es erst am fertigen Text.

Mit Rückfragen triffst du diese Entscheidungen in einer Minute. Die Fragen sind gleichzeitig eine Checkliste für dein eigenes Denken.

Mehr lesen

#### Die Technik

Häng an deinen Auftrag einen Satz: «Bevor du schreibst, stell mir die Fragen, die dir helfen, das richtig gut zu machen.» Das Modell antwortet dann nicht mit einem Text, sondern mit drei bis sechs gezielten Fragen. Du beantwortest sie in einer einzigen Nachricht, kurz und stichwortartig, und schliesst mit «Jetzt schreib». Erst dann entsteht der Entwurf – mit deinen Antworten als Kontext.

#### Warum das funktioniert

Ein Sprachmodell füllt jede Lücke im Prompt mit der wahrscheinlichsten Annahme. Fehlt die Zielgruppe, nimmt es eine allgemeine. Fehlt die Länge, nimmt es eine mittlere. Jede dieser Annahmen kann falsch sein, und du siehst sie erst im Resultat. Rückfragen drehen das um: Aus stillen Vermutungen des Modells werden Entscheidungen, die du triffst. Die Anbieter empfehlen dasselbe von der anderen Seite her – so klar und vollständig wie möglich zu formulieren. (Quelle [11](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct)) Rückfragen sind der einfachste Weg dorthin, wenn du selbst noch nicht weisst, was alles wichtig ist.

#### Drei Formulierungen zum Kopieren

- «Bevor du beginnst: Welche Informationen brauchst du von mir, damit das Ergebnis brauchbar wird? Frag mich.»
- «Stell mir zuerst maximal fünf Fragen zu Zielgruppe, Umfang und Inhalt. Schreib erst, wenn ich geantwortet habe.»
- «Was würdest du an meiner Stelle noch klären, bevor du das schreibst? Liste die offenen Punkte auf.»

#### Wann sich das lohnt

Für eine kurze E-Mail ist der Umweg zu gross. Für alles, was grösser ist – ein Merkblatt, eine Weisung, eine Medienmitteilung, ein Konzept, eine Stellenausschreibung –, spart er Zeit, weil die erste Fassung schon passt. Bei komplexen Aufgaben lässt sich die Technik mit einem Denkmodus oder der Bitte «geh Schritt für Schritt vor» verbinden: erst die Fragen, dann ein Plan, dann der Text. (Quelle [16](https://arxiv.org/abs/2201.11903))

#### Zwei Regeln

Antworte knapp und auf alle Fragen auf einmal; das Modell braucht keine ganzen Sätze. Und lies die Fragen als Spiegel: Wenn du eine nicht beantworten kannst, ist das nicht das Problem des Modells, sondern eine Lücke in deinem Auftrag – die du so vor dem Schreiben entdeckst und nicht danach. Wie du noch mehr Kontext mit wenig Aufwand lieferst, zeigt das Kapitel Briefing per Sprache.

### Fragen bis hierhin?

Kurzer Halt, bevor es weitergeht. **Zwei, drei Minuten** für das, was gerade unklar ist.

#### Etwas unklar geblieben?

Ein Begriff, ein Beispiel, ein Schritt, der zu schnell ging. Frag jetzt, dann hilft es allen.

#### Ein Fall aus deiner Arbeit?

«Ginge das auch bei uns für …?» Solche Fragen machen die nächsten Seiten konkreter.

#### So meldest du dich

Mikrofon einschalten und fragen, oder die Frage in den Chat schreiben.

**Keine Frage?** Dann geht es gleich weiter. Am Schluss bleibt nochmals Zeit, und die Fachbegriffe stehen im Glossar.

## Gemeindealltag

Einfache Beispiele, die du morgen brauchen kannst.

### 10 · Drei Beispiele aus dem Gemeindealltag

Drei Aufgaben, wie sie diesen Monat in den K5-Gemeinden anfallen könnten. Das Muster ist immer gleich: **Auftrag, Originaltext, gewünschte Form**.

Ebikon · Anfrage beantworten

#### «Stimmt es, dass die Kehrichtgebühr sinkt?»

Auftrag: Antwort an eine Einwohnerin. Kontext: die Mitteilung zum Budget 2027. Form: höflich, Sie-Form, höchstens 100 Wörter.

Kehrichtgrundgebühr ab 2027: 80 statt 110 Franken pro Jahr. (Quelle [15](https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost))

Horw · Text vereinfachen

#### Baustelle in zwei Sätzen erklären

Auftrag: Kurzinfo für den Aushang. Kontext: die Mitteilung zum neuen Fussweg zwischen Grüneggstrasse und Roseneggweg. Form: einfache Sprache, zwei Sätze, Datum zuerst.

Baubeginn 16. November 2026, Bauende voraussichtlich Ende Februar 2027. (Quelle [17](https://www.horw.ch/aktuellesinformationen/3040246))

Luzern · Fragen vorbereiten

#### Was wird man uns am Schalter fragen?

Auftrag: fünf wahrscheinliche Fragen mit Antworten. Kontext: die Mitteilung zum Mindestlohn 2027. Regel: nur beantworten, was im Text steht.

Mindestlohn ab 1. Januar 2027: Fr. 23.–. (Quelle [18](https://www.stadtluzern.ch/aktuelles/newslist/3034615))

**Alle drei Texte sind öffentlich.** Darum dürfen sie in jedes Tool. Bei internen Unterlagen und Personendaten gilt die Ampel.

Die Beispiele stützen sich auf Mitteilungen, die Ebikon, Horw und die Stadt Luzern im Oktober und November 2026 veröffentlicht haben. Die Anfragen dazu sind erfunden.

In keinem der drei Fälle muss das Modell etwas wissen. Es bekommt den Originaltext und formt ihn um. Genau dort ist es stark.

Mehr lesen

#### Der Prompt zum ersten Beispiel

«Schreibe eine Antwort auf die folgende Anfrage einer Einwohnerin. Stütze dich nur auf die Mitteilung der Gemeinde, die ich unten einfüge. Höflich, Sie-Form, mit Anrede und Grussformel, höchstens 100 Wörter. Wenn die Mitteilung eine Frage nicht beantwortet, schreib das offen.» Darunter folgen die Anfrage und die Mitteilung.

#### Vorsicht bei dem, was noch nicht gilt

Emmen berät eine Erhöhung der Parkgebühren: Die Jahresgebühr für Parkkarten soll von 350 auf 600 Franken steigen. Der Einwohnerrat hat der Vorlage in erster Lesung zugestimmt, die zweite Lesung findet am 15. Dezember 2026 statt, danach folgt die Referendumsfrist. (Quelle [19](https://www.emmen.ch/aktuellesinformationen/3045409)) Ein Modell macht aus «soll» gern «wird». Prüfe bei solchen Texten immer, ob die Antwort «geplant» und «beschlossen» sauber trennt.

#### Weitere Aufgaben nach demselben Muster

- Ein langes Protokoll auf die Beschlüsse und die offenen Punkte kürzen
- Aus Stichworten eine Einladung schreiben
- Einen Brief freundlicher oder verbindlicher formulieren
- Einen Text ins Englische, Französische oder Italienische übersetzen

## Vertrauen und Sicherheit

Welches Tool passt, und welche Daten darf ich teilen?

### 11 · Das Modell schreibt, du unterschreibst

Gutes Prompten ist keine Geheimwissenschaft, sondern eine Handvoll Gewohnheiten. Die wichtigste: **Prüfen bleibt deine Aufgabe** – das Modell schreibt, du unterschreibst.

Zehn Karten: sieben Gewohnheiten, die funktionieren, und drei, die du dir abgewöhnen solltest. Klick eine Karte an für ein Beispiel aus der Verwaltung. Die Gewohnheiten folgen den Leitfäden der Anbieter. (Quelle [9](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), [10](https://developers.openai.com/api/docs/guides/prompt-engineering))

Sprachmodelle schreiben flüssig – auch wenn sie falsch liegen. Ein erfundener Paragraf sieht genauso überzeugend aus wie ein richtiger.

Deshalb gilt: Jede Zahl, jeder Name, jedes Datum, jeder Gesetzesverweis wird gegen die Quelle geprüft, bevor etwas das Haus verlässt.

Mehr lesen

#### Sieben Gewohnheiten, drei Verbote

Kontext geben, Form festlegen, ein Beispiel zeigen, Rückfragen verlangen, in Runden arbeiten, ein Thema pro Gespräch, und alles prüfen. Dazu drei Dinge, die du lassen solltest: nach Zauberformeln suchen, Vertrauliches in öffentliche Werkzeuge eingeben, Ungeprüftes weiterleiten. Die Karten in der Figur erklären jede Gewohnheit mit einem Beispiel; der Spickzettel fasst sie auf einer Seite zusammen.

#### Prüfen bleibt deine Aufgabe

Sprachmodelle sagen das Wahrscheinliche, nicht das Geprüfte. Sie erzeugen deshalb gelegentlich Aussagen, die flüssig, selbstsicher und falsch sind – erfundene Quellen, falsche Zahlen, nicht existierende Artikel eines Gesetzes. (Quelle [20](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)) In der Verwaltung ist das kein Schönheitsfehler: Ein Brief mit einem falschen Paragrafen ist ein Brief mit deiner Unterschrift. Prüf daher jede Zahl, jeden Namen, jedes Datum und jeden Rechtsverweis gegen die Originalquelle. Verlang Quellen und Belege – und schlag sie nach, statt sie zu glauben. Ein bewährter Prompt-Zusatz: «Wenn du etwas nicht sicher weisst, sag es, statt zu raten.» (Quelle [20](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

#### Was Sprachmodelle in der Verwaltung gut können

Entwürfe für Briefe, Antworten und Mitteilungen; lange Protokolle und Berichte zusammenfassen; Verfügungen und Merkblätter in einfache Sprache umformulieren; übersetzen; unordentliche Notizen strukturieren; drei Varianten eines Textes liefern; Checklisten und Gliederungen vorschlagen; einen Entwurf kritisch gegenlesen. Überall dort, wo du das Ergebnis selbst beurteilen kannst, sind sie eine echte Hilfe.

#### Was sie schlecht können

Exakte Fakten ohne mitgelieferte Quelle; Rechnen mit langen Zahlen; die aktuelle Rechtslage, weil ihr Wissen an einem Stichtag endet; lange Dokumente, die von der ersten bis zur letzten Seite konsistent bleiben müssen; und – am wichtigsten – wissen, was sie nicht wissen. Für Fakten gibst du das Dokument mit (siehe Kontext mitgeben); für Rechnungen nimmst du einen Rechner oder ein Werkzeug, das einen benutzt.

#### Sprache

Prompts auf Deutsch funktionieren gut. Schweizerdeutsch verstehen die Modelle einigermassen, schreiben es aber schlecht – verlang Hochdeutsch mit Schweizer Rechtschreibung («ss» statt Eszett, Guillemets) und leg das einmal pro Gespräch fest. Weil Deutsch in den Trainingsdaten seltener ist als Englisch, braucht derselbe Text mehr Tokens (Quelle [21](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)) – für deine Arbeit spielt das kaum eine Rolle.

### 12 · Wohin geht dein Prompt?

Was du in ein öffentliches Chat-Tool tippst, verlässt deinen Computer und landet bei einer fremden Firma. Stell dir vor, du erzählst es **einer unbekannten Person** – die es weitererzählen darf.

Sechs Eingaben von harmlos bis heikel. Was ein Fremder daraus erfährt und wo der Text landen kann, ergibt sich aus den Datenschutzerklärungen der Anbieter selbst. (Quelle [22](https://openai.com/policies/eu-privacy-policy/), [23](https://www.anthropic.com/news/updates-to-our-consumer-terms), [24](https://support.google.com/gemini/answer/13594961))

Öffentliche Tools sind chatgpt.com, gemini.google.com, claude.ai, perplexity.ai und ähnliche Angebote – gratis oder als privates Abo. Sie sind komfortabel, aber nicht deine Infrastruktur.

Das ist kein Verbot, sondern eine Gewohnheit: Frag dich vor dem Senden, ob du das auch einer fremden Person erzählen würdest.

Mehr lesen

#### Die fremde Person

Ein Prompt fühlt sich an wie eine Notiz an sich selbst. Technisch ist er eine Nachricht an ein Unternehmen: Der Text wird an dessen Rechner geschickt, dort verarbeitet und in der Regel gespeichert. Das Bild, das hilft, ist deshalb nicht das Notizbuch, sondern die E-Mail an eine fremde Firma – oder das Gespräch mit einer unbekannten Person, die alles behalten und weitererzählen darf. Das ist der Extremfall, aber es ist die richtige Haltung.

#### Was mit dem Text passiert

Die Anbieter beschreiben in ihren Datenschutzerklärungen recht offen, was sie mit Eingaben tun. (Quelle [22](https://openai.com/policies/eu-privacy-policy/), [23](https://www.anthropic.com/news/updates-to-our-consumer-terms), [24](https://support.google.com/gemini/answer/13594961)) Je nach Dienst und Einstellung wird der Text gespeichert, kann von Mitarbeitenden zur Qualitätsprüfung gelesen und für das Training künftiger Modelle verwendet werden, sofern du das nicht ausdrücklich abschaltest. Und selbst gelöschte Gespräche können länger aufbewahrt werden, etwa wenn ein Gericht es verlangt. (Quelle [25](https://openai.com/index/response-to-nyt-data-demands/)) Was du siehst, ist ein Chatfenster. Was dahinter steht, ist eine Datenbank, die dir nicht gehört.

#### Die Leiter der Empfindlichkeit

Nicht jede Eingabe ist heikel. Wer nach einem E-Bike für den Arbeitsweg fragt, verrät wenig. Wer eine Bewerbung formulieren lässt, hinterlässt bereits die Spur, mit der aktuellen Stelle unzufrieden zu sein. Wer den Mietvertrag einfügt, gibt Namen, Adresse und Vertragsdetails preis. Und wer eine Diagnose eintippt, teilt eines der sensibelsten Dinge überhaupt mit – mit einer Firma, deren Regeln sich ändern können. Am Arbeitsplatz gilt dasselbe in verschärfter Form: Ein Text zu neuen Öffnungszeiten ist öffentlich, ein internes Sitzungsprotokoll nicht, und eine Mahnung mit Name und Betrag oder ein Sozialhilfe-Dossier gehören unter keinen Umständen in ein öffentliches Tool.

#### Warum das zählt, auch wenn nichts «öffentlich» wird

Dein Prompt landet nicht im Internet. Aber er landet bei einem Unternehmen, das mit jeder Eingabe mehr über dich weiss – und dieses Wissen für Personalisierung, Produktbindung und zunehmend für Werbung einsetzt (siehe Was «gratis» bedeutet). Was das für anonymisierte Eingaben bedeutet, ist ein Thema für sich.

#### Die Frage vor dem Senden

Eine einzige Frage reicht als Filter: «Würde ich das einer fremden Person erzählen?» Wenn ja, sende. Wenn nein, brauchst du ein Tool, das deine Organisation freigegeben hat (siehe Tools in der Organisation) – oder du lässt die heiklen Teile weg.

### 13 · Die Ampel: was in welches Tool darf

Organisationen wirken langsam, wenn sie KI-Tools einführen. Der Grund ist nicht Zögern, sondern Sorgfalt: Ein Tool für die Verwaltung muss **vertraglich abgesichert** sein, bevor Personendaten und Amtsgeheimnisse hineindürfen.

Ampel als Faustregel: Welche Informationsklasse darf in welches Tool? Massgebend sind die Weisungen deiner Organisation und deines Datenschutzberaters. Grundlage sind das Datenschutzgesetz, das Amtsgeheimnis und die Klassifizierungsregeln des Bundes. (Quelle [26](https://www.fedlex.admin.ch/eli/cc/2022/491/de), [27](https://www.fedlex.admin.ch/eli/cc/54/757_781_799/de#art_320), [28](https://www.fedlex.admin.ch/eli/cc/2022/232/de#art_13))

Ein freigegebenes Tool bringt, was ein privates Konto nie haben kann: kein Training mit deinen Eingaben, kein Zugriff Dritter, ein definierter Datenstandort, ein Vertrag mit deiner Organisation.

Und die gute Nachricht: Mit einem freigegebenen Tool wird alles aus diesem Kurs im Arbeitsalltag nutzbar.

Mehr lesen

#### Warum es dauert

Bevor eine Verwaltung ein Chat-Tool freigibt, muss sie mehrere Fragen mit Ja beantworten können. Speichert der Anbieter die Daten so, dass keine andere Firma darauf zugreifen kann? Verwendet er die Eingaben nicht für das Training seiner Modelle? Bleiben die Daten in der Schweiz, in der EU oder an einem vertraglich festgelegten Ort? Gibt es einen Vertrag zur Auftragsverarbeitung, der Löschung, Protokollierung und Haftung regelt? Und ist das Ganze mit dem Datenschutzgesetz (Quelle [26](https://www.fedlex.admin.ch/eli/cc/2022/491/de)) und dem Amtsgeheimnis (Quelle [27](https://www.fedlex.admin.ch/eli/cc/54/757_781_799/de#art_320)) vereinbar? Jede dieser Fragen braucht Abklärungen, Verhandlungen und Unterschriften. Das ist der Preis dafür, dass deine Daten – und die der Bürgerinnen und Bürger – nicht gegen dich verwendet werden können.

#### Was ein freigegebenes Tool zusichert

Die grossen Anbieter bieten für Organisationen Versionen an, die sich von den öffentlichen Diensten grundlegend unterscheiden: Eingaben werden nicht zum Training verwendet, bleiben innerhalb des Kontos der Organisation, werden nach definierten Fristen gelöscht und sind vertraglich geschützt. (Quelle [29](https://openai.com/enterprise-privacy/), [30](https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection)) Oft ist das Tool zusätzlich an die interne Anmeldung gekoppelt und protokolliert, wer was wann getan hat. Das Modell dahinter ist dasselbe wie im öffentlichen Dienst. Was sich ändert, ist der Rahmen.

#### Welche Regeln gelten

Du stehst nicht allein da. Der Eidgenössische Datenschutz- und Öffentlichkeitsbeauftragte hat sich zu KI und Datenschutz geäussert, (Quelle [31](https://www.edoeb.admin.ch/de/09112023-geltendes-dsg-ist-auf-ki-anwendbar)) die Bundesverwaltung hat Vorgaben für den Einsatz generativer KI, (Quelle [32](https://www.bk.admin.ch/dam/de/sd-web/8Qmy4Jdh7Z6H/Merkblatt-zur-Verwendung-von-generativen-KI-Werkzeugen-in-der-Bundesverwaltung.pdf)) und Kantone wie Zürich haben eigene Leitfäden. (Quelle [33](https://www.zh.ch/content/dam/zhweb/bilder-dokumente/themen/politik-staat/kanton/kantonale-verwaltung/compliance/20230830_Merkblatt_zur_Nutzung_von_Online_KI-Generatoren%20(barrierefrei).pdf)) Deine Organisation hat sehr wahrscheinlich eine Weisung – oft kurz, oft mit einer Ampel wie oben. Lies sie. Im Zweifel fragst du die Datenschutzberatung oder die Informatik, bevor du sendest.

#### Faustregeln für den Alltag

- **Nutz das freigegebene Tool.** Es ist für deine Arbeit gebaut; die öffentlichen Dienste sind es nicht.
- **Halt dich an die Weisung.** Sie ist die Antwort auf die Frage «Was darf wohin?» für deine Organisation.
- **Personendaten nur, wo ausdrücklich erlaubt.** Name, Adresse, Fallnummer, Gesundheit, Sozialhilfe, Steuern, Strafverfahren: Das ist Amtsgeheimnis, nicht Arbeitsmaterial.
- **Im Zweifel fragen.** Ein kurzer Anruf bei der Datenschutzberatung ist billiger als eine Panne.
- **Nie mit dem privaten Konto ausweichen,** «weil es schneller geht». Das ist keine Abkürzung, sondern eine Verletzung des Amtsgeheimnisses – mit deinem Namen daran.

#### Das Positive zum Schluss

Alles, was du in diesem Kurs gelernt hast – Prompts mit Anweisung, Kontext und Form, Rückfragen verlangen, per Sprache briefen – funktioniert im freigegebenen Tool genauso wie im öffentlichen. Der Unterschied ist nur: Dort darfst du es mit echten Akten tun. Genau dafür lohnt sich die Geduld.

### 14 · KI-Tools zum selber Experimentieren

Acht Tools, die du mit **öffentlichen Inhalten** ausprobieren kannst. In Klammern steht, wo der Anbieter sitzt.

-
-
-
-
-
-
-
-

**Zum Ausprobieren, nicht für dienstliche Daten.** Was intern oder vertraulich ist, gehört nur in das Tool, das deine Gemeinde dafür freigegeben hat. Es gilt die Ampel.

Eine Auswahl, Stand Dezember 2026. Die Logos gehören den jeweiligen Anbietern.

## Übungen

Kurze Pause, 15 Minuten üben, dann das Formular. Für Schnelle gibt es eine zweite Übung.

### Jetzt bist du dran

Jetzt probierst du es selbst aus: Du beantwortest die Anfrage einer Einwohnerin **dreimal** und siehst, was Kontext und Form ausmachen.

#### 5 Minuten · Pause

Freiwillig. Wer mag, holt sich einen Kaffee. Wer lieber gleich beginnt, liest die Übung schon durch.

#### 15 Minuten · Übung

Du arbeitest für dich, mit dem KI-Tool, das dir zur Verfügung steht. Zur Übung.

#### 5 Minuten · Formular

Zum Schluss trägst du deine Idee und deine Rückmeldung ein.

**Schnell fertig?** Dann wartet Übung 2 auf dich. Auf derselben Seite findest du weitere Übungen zum Auswählen, mit Beispielen aus deiner Abteilung. Alles bleibt online, auch für später am Arbeitsplatz.

Kommst du nicht weiter, schreib in den Chat oder schalte das Mikrofon ein. Ich bin die ganze Zeit da.

### Übung 1: Eine Anfrage beantworten

Deine Abteilung

Die Beispiele auf den Übungsseiten passen sich an. Die Wahl bleibt auf diesem Gerät gespeichert.

15 Minutenalleinein KI-Tool deiner Wahl

Eine Einwohnerin fragt nach der Kehrichtgebühr. Du beantwortest dieselbe Anfrage **dreimal** und vergleichst.

1. **Runde 1: ein Satz.** Kopiere die Anfrage und den Prompt 1 in ein neues Gespräch. Lies die Antwort. Woher hat das Modell seine Angaben?
2. **Runde 2: drei Bausteine.** Neues Gespräch. Kopiere Prompt 2 mit Anweisung, Kontext und Form. Was ist jetzt anders?
3. **Runde 3: nachbessern.** Bleib im selben Gespräch. Lass die Antwort mit Prompt 3 kürzen oder übersetzen.
4. **Prüfen.** Vergleiche jede Zahl mit der Mitteilung. Beantwortet das Modell die Frage «Muss ich etwas tun?», obwohl die Mitteilung dazu nichts sagt?

**Fertig?** Verlange dieselbe Antwort in einfacher Sprache.

Danach: ein Fall aus deiner Abteilung

**Allgemein:** Jemand fragt, wann und wo die nächste Informationsveranstaltung der Gemeinde stattfindet.

**Einwohnerdienste:** Eine Familie zieht zu und fragt, was sie für die Anmeldung mitbringen muss.

**Bau und Planung:** Ein Hauseigentümer fragt, ob er für eine Luft-Wasser-Wärmepumpe ein Baugesuch braucht.

**Finanzen und Steuern:** Jemand fragt, ob er die Steuern in Raten zahlen kann und wie er das beantragt.

**Soziales und Beratung:** Eine Mutter fragt, welche Unterstützungsangebote es für Familien in der Gemeinde gibt.

**Bildung und Schule:** Eltern fragen, wie die Anmeldung für die Tagesstrukturen abläuft.

**Personal:** Eine Mitarbeiterin fragt, wie sie eine Weiterbildung beantragt.

**Infrastruktur und IT:** Ein Verein fragt, wie er die Turnhalle oder einen Saal reservieren kann.

Nimm Prompt 2 als Gerüst. Ersetze die Anfrage durch diese und die Mitteilung durch eine öffentliche Unterlage von eurer Website, etwa ein Merkblatt. Dann prüfst du wieder: Steht jede Angabe in der Unterlage?

Die Anfrage (erfunden)

```
Guten Tag
Ich habe gehört, dass die Kehrichtgebühr sinkt. Stimmt das? Ab wann gilt das, und muss ich etwas tun?
Freundliche Grüsse
R. Huber
```

Prompt 1

```
Antworte auf diese Mail.

Anfrage einfügen
```

Prompt 2

```
Schreibe eine Antwort auf die folgende Anfrage einer Einwohnerin der Gemeinde Ebikon.

Anfrage:
Guten Tag
Ich habe gehört, dass die Kehrichtgebühr sinkt. Stimmt das? Ab wann gilt das, und muss ich etwas tun?
Freundliche Grüsse
R. Huber

Stütze dich nur auf diese Mitteilung der Gemeinde vom 18. November 2026
(Quelle: https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost):
«Der Einwohnerrat hat das Budget 2027 mit einem Ertragsüberschuss von 2,14 Millionen Franken genehmigt. Der Steuerfuss bleibt bei 2,05 Einheiten. Stattdessen sinken ab 2027 mehrere Gebühren, etwa die Kehrichtgrundgebühr von 110 auf 80 Franken pro Jahr und die Abwassergebühr von 1.90 auf 1.30 Franken pro Kubikmeter.»

Form: höflich, Sie-Form, mit Anrede und Grussformel, höchstens 100 Wörter, Schweizer Rechtschreibung.
Wenn die Mitteilung eine Frage nicht beantwortet, schreib das offen und erfinde nichts.
```

Prompt 3 · im selben Gespräch

```
Kürze die Antwort auf höchstens 50 Wörter und nenne die neue Gebühr im ersten Satz.
```

```
Übersetze die Antwort ins Englische. Behalte Anrede, Zahlen und Grussformel bei.
```

Zitat aus der Mitteilung der Gemeinde Ebikon. (Quelle [15](https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost)) [Zur Mitteilung](https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost). Der Text ist öffentlich und darf in jedes Tool.

### Übung 2: Einen Amtstext verständlich machen

Deine Abteilung

Die Beispiele auf den Übungsseiten passen sich an. Die Wahl bleibt auf diesem Gerät gespeichert.

15 Minutenfür Schnelle oder für späteralleinein KI-Tool deiner Wahl

Aus einer Medienmitteilung wird eine kurze Information in **einfacher Sprache**. Danach prüfst du, ob noch alles stimmt.

1. **Umschreiben lassen.** Kopiere den Prompt in ein neues Gespräch.
2. **Lass dir Fragen stellen.** Schreib: «Was würdest du an meiner Stelle noch klären, bevor das auf die Website geht?»
3. **Prüfen.** Vergleiche mit dem Original: das Jahr, das Datum und die Uhrzeit der Veranstaltung, der Ort. Steht etwas in der Antwort, das im Original fehlt?
4. **Genau hinschauen.** Im Original steht «Im Halbjahr 2028». Dort fehlt ein Wort. Was hat das Modell daraus gemacht?

**Fertig?** Lass dir aus demselben Text drei Fragen formulieren, die Anwohnende stellen könnten, je mit der Antwort aus der Mitteilung. Weitere Übungen zum Auswählen stehen unten auf dieser Seite.

Prompt

```
Schreibe den folgenden Text für die Website der Stadt um: in einfacher Sprache, für Einwohnerinnen und Einwohner ohne Fachwissen.

Form: höchstens 90 Wörter, kurze Sätze, keine Abkürzungen, Sie-Form, Schweizer Rechtschreibung. Das Wichtigste zuerst.
Regeln: Ändere keine Daten und Zahlen. Füge nichts hinzu, was nicht im Text steht. Wenn eine Angabe im Text unklar ist, weise mich am Schluss darauf hin.

Text (Quelle: Medienmitteilung von Kanton Luzern und Stadt Kriens vom 16. November 2026,
https://www.stadt-kriens.ch/politik-und-verwaltung/aktuelle-nachrichten.page/1845/news/25685):
«Der Kanton Luzern und die Stadt Kriens starten gemeinsam den Prozess für ein Betriebs- und Gestaltungskonzept (BGK) im Stadtkern von Kriens. Dieses soll aufzeigen, wie sich Verkehr, Sicherheit, Aufenthaltsqualität und die Entwicklung des Zentrums künftig besser miteinander verbinden lassen. Bis 2028 soll ein Gesamtkonzept vorliegen, auf dessen Grundlage die Neugestaltung erfolgen kann.»
«Die Planungsarbeiten für das Betriebs- und Gestaltungskonzept dauern rund zwei Jahre. Im Halbjahr 2028 soll ein Gesamtkonzept vorliegen, das der Bevölkerung vorgestellt werden kann.»
«Am 21. Januar 2027 von 19 bis 20 Uhr findet die erste Informationsveranstaltung im Pilatussaal im Stadthaus Kriens statt.»
```

Auszüge aus der Medienmitteilung von Kanton Luzern und Stadt Kriens vom 16. November 2026. (Quelle [13](https://www.stadt-kriens.ch/politik-und-verwaltung/aktuelle-nachrichten.page/1845/news/25685)) [Zur Mitteilung](https://www.stadt-kriens.ch/politik-und-verwaltung/aktuelle-nachrichten.page/1845/news/25685). Der Text ist öffentlich und darf in jedes Tool.

Worum es geht

Ein Modell füllt Lücken, ohne es zu sagen. Aus «Im Halbjahr 2028» wird schnell «im ersten Halbjahr 2028» oder «Mitte 2028». Beides steht nicht im Original. Solche Stellen findest du nur, wenn du vergleichst.

#### Weiter üben: such dir etwas aus

Noch Zeit, oder später am Arbeitsplatz? Jede Übung dauert 10 bis 20 Minuten und läuft mit deinen eigenen Unterlagen. Das Beispiel richtet sich nach der Abteilung, die du oben gewählt hast. Für alle gilt die Ampel: Nimm öffentliche Unterlagen, oder entferne zuerst Namen und Fallangaben.

**Aus Stichworten wird ein Prozessbeschrieb**15 MinutenDu erzählst ungeordnet, wie ein Ablauf heute läuft. Die KI fragt nach und ordnet.

**Allgemein:** Wie bei euch eine Medienmitteilung entsteht, vom Entwurf bis zur Freigabe.

**Einwohnerdienste:** Die Anmeldung nach einem Zuzug, vom ersten Kontakt bis zur Bestätigung.

**Bau und Planung:** Der Weg eines Baugesuchs, von der Eingabe bis zum Entscheid.

**Finanzen und Steuern:** Der Weg einer Rechnung, vom Eingang bis zur Zahlung.

**Soziales und Beratung:** Ein Erstgespräch: Vorbereitung, Ablauf und Nachbearbeitung, ohne Fallangaben.

**Bildung und Schule:** Die Organisation eines Schulanlasses, von der Planung bis zur Auswertung.

**Personal:** Der Eintritt neuer Mitarbeitender, vom Vertrag bis zum ersten Arbeitstag.

**Infrastruktur und IT:** Eine Störungs- oder Schadenmeldung, vom Eingang bis zur Erledigung.

1. **Erzählen.** Sprich oder tippe zwei Minuten lang, wie der Ablauf läuft. Ohne Ordnung, so wie du ihn einer neuen Kollegin erklärst.
2. **Senden.** Setze den Prompt davor und beantworte die Rückfragen in einer Nachricht.
3. **Prüfen.** Stimmt die Reihenfolge? Steht ein Schritt da, den du nie gesagt hast? Fehlt einer, den nur du kennst?

```
Unten beschreibe ich ungeordnet einen Ablauf aus meiner Arbeit. Mache daraus einen Prozessbeschrieb.
Stell mir zuerst höchstens fünf Fragen zu dem, was unklar ist oder fehlt.
Form: nummerierte Schritte, pro Schritt wer, was und womit. Am Schluss eine Checkliste mit höchstens acht Punkten.
Regeln: Erfinde keine Schritte, Fristen oder Zuständigkeiten. Was ich nicht gesagt habe, kommt in eine Liste «offen».

Beschreibung einfügen
```

**Zusammenfassen, mit Fundstelle**10 MinutenEine lange Unterlage wird kurz, und jede Aussage lässt sich nachschlagen.

**Allgemein:** Ein Bericht und Antrag oder ein Geschäft des Parlaments, zusammengefasst für die Website.

**Einwohnerdienste:** Ein Merkblatt zu Ausweisen oder zur Anmeldung, in fünf Sätzen für den Schalter.

**Bau und Planung:** Ein Artikel aus dem Bau- und Zonenreglement, so dass ihn Bauwillige verstehen.

**Finanzen und Steuern:** Der Aufgaben- und Finanzplan oder der Jahresbericht, auf einer Seite für das Kader.

**Soziales und Beratung:** Ein öffentliches Merkblatt oder eine Richtlinie, in einfacher Sprache für Klientinnen und Klienten.

**Bildung und Schule:** Ein Konzept oder eine kantonale Vorgabe, auf einer Seite für das Kollegium.

**Personal:** Das Personalreglement zu einem Thema, etwa Ferien oder Weiterbildung, für neue Mitarbeitende.

**Infrastruktur und IT:** Ein Benutzungsreglement oder eine Betriebsanleitung, als Kurzanleitung.

1. **Unterlage wählen.** Ein öffentliches Dokument: einfügen oder hochladen.
2. **Senden.** Trage im Prompt die Zielgruppe ein.
3. **Nachschlagen.** Öffne zwei der genannten Stellen. Steht dort, was die Zusammenfassung sagt?
4. **Kürzen.** Verlange dieselbe Zusammenfassung in zwei Sätzen. Was fällt weg, und fehlt es dir?

```
Fasse die Unterlage unten zusammen für Zielgruppe.
Form: höchstens fünf Sätze, das Wichtigste zuerst, Schweizer Rechtschreibung.
Regeln: Nenne zu jeder Aussage in Klammern die Stelle, auf die du dich stützt (Artikel, Kapitel oder Seite). Ändere keine Zahlen und Daten.
Schreibe danach in einer Zeile, was die Zielgruppe wissen möchte, die Unterlage aber nicht beantwortet.

Unterlage einfügen
```

**Aus zwei Antworten wird eine Vorlage**15 MinutenZwei Antworten, die du schon verschickt hast, zeigen der KI deinen Ton. Ein Beispiel schlägt jede Beschreibung.

**Allgemein:** Antworten auf die Frage, wer in der Verwaltung wofür zuständig ist.

**Einwohnerdienste:** Antworten auf die Frage, welche Unterlagen es für eine Wohnsitzbestätigung braucht.

**Bau und Planung:** Rückmeldungen an Gesuchstellende, welche Unterlagen noch fehlen.

**Finanzen und Steuern:** Antworten auf Fragen zu Zahlungsfristen, Raten und Mahnungen.

**Soziales und Beratung:** Einladungen zu einem Erstgespräch, mit den Unterlagen, die mitzubringen sind.

**Bildung und Schule:** Antworten auf Fragen der Eltern zu Absenzen und Urlaubsgesuchen.

**Personal:** Antworten auf Bewerbungen: Eingangsbestätigung, Einladung, Absage.

**Infrastruktur und IT:** Antworten auf Reservationsanfragen für Räume und Anlagen.

1. **Zwei Antworten suchen.** Nimm zwei, die du auf ähnliche Anfragen geschickt hast. Entferne Namen, Adressen und Fallangaben.
2. **Senden.** Die KI baut daraus eine Vorlage mit Platzhaltern.
3. **Testen.** Neues Gespräch: Füge die Vorlage und eine erfundene Anfrage ein und lass die Antwort schreiben.
4. **Urteilen.** Klingt es nach dir? Was würdest du von Hand ändern?

```
Unten stehen zwei Antworten, die wir auf ähnliche Anfragen geschickt haben. Namen und Fallangaben habe ich entfernt.
Mache daraus eine Vorlage für künftige Antworten: gleicher Ton, gleiche Anrede, gleiche Länge.
Setze eckige Klammern überall, wo ich jedes Mal etwas Eigenes einfügen muss, und schreibe in die Klammer, was dort hingehört.
Füge nichts hinzu, was in keiner der beiden Antworten steht.

Antwort 1:
einfügen

Antwort 2:
einfügen
```

**Gegenlesen lassen, bevor es rausgeht**10 MinutenDie KI schreibt nichts um. Sie sagt dir, was eine Leserin falsch verstehen könnte.

1. **Text wählen.** Ein eigener Entwurf, der nicht vertraulich ist: ein Brief, ein Merkblatt, ein Text für die Website.
2. **Senden.** Trage ein, wer den Text liest.
3. **Entscheiden.** Welche Punkte übernimmst du? Du entscheidest, nicht die KI.
4. **Andere Leserin.** Schicke hinterher: «Lies ihn jetzt wie eine Juristin.» Was kommt neu dazu?

```
Lies den Text unten so, wie ihn eine Einwohnerin ohne Fachwissen liest.
Schreibe den Text nicht um. Liste auf:
1. Was könnte sie falsch verstehen?
2. Welche Frage bleibt für sie offen?
3. Welche Angabe müsste ich vor dem Versand noch prüfen?
Höchstens drei Punkte pro Liste, je mit der Stelle im Text.

Text einfügen
```

Die Beispiele je Abteilung sind erfunden. Sie nennen keine Fristen, Gebühren oder Regeln: Die stehen in deiner Unterlage.

### Ein Experiment

Du hast ab morgen **zehn Praktikantinnen und Praktikanten** mit Masterabschluss an deiner Seite.

Bei welchen Aufgaben können sie dich unterstützen?

Was du ihnen übergeben würdest, ist auch ein guter Kandidat für KI. Auf der nächsten Seite trägst du deine Idee ein.

Solche Aufgaben

1. sind **repetitiv** und nicht nur einmalig
2. brauchen eine **Einführung**, lassen sich dann aber selbstständig erledigen
3. sind **zeitaufwändig**
4. haben Etappen, die sich **bewerten** lassen

### Wo könnte KI bei dir helfen?

Du hast jetzt gesehen, was geht. Nimm dir **fünf Minuten** und überlege für dich: Wo in deiner Arbeit könnte das helfen?

#### 1 · Denken

Fünf Minuten für dich allein. Welche Aufgabe kommt immer wieder, kostet Zeit und folgt einem Muster?

#### 2 · Aufschreiben

Trage deine Idee ins Formular ein. Ein Satz zur Aufgabe, ein Satz dazu, was dir die KI abnehmen soll.

#### 3 · Was damit passiert

K5Plus sammelt alle Ideen an einem Ort. Die vielversprechendsten werden gemeinsam weiterverfolgt.

#### Vier Fragen, die dir helfen

- Mache ich das **regelmässig**, oder war es einmalig?
- Geht es vor allem um **Text**: lesen, schreiben, zusammenfassen, umformulieren?
- Kann ich das Ergebnis **selbst prüfen**?
- Dürfen die Unterlagen in das Tool, das mir zur Verfügung steht?

## Fragen

### Spickzettel

Das Wichtigste aus der Schulung auf einer Seite, zum Ausdrucken oder Kopieren.

Spickzettel als PDF Ganze Präsentation als PDF Folieninhalt als Markdown

Die Markdown-Datei enthält den Text aller Folien. Du kannst sie in dein KI-Tool laden und Fragen zur Schulung stellen.

#### Die drei Bausteine

- **Anweisung** – Was soll das Modell tun? Beantworten, zusammenfassen, entwerfen, prüfen.
- **Kontext** – Worauf bezieht es sich? Die Anfrage, das Protokoll, das Reglement, deine Stichworte.
- **Form** – Wie soll die Antwort aussehen? Länge, Ton, Sprache, Aufbau, Anrede.

#### Vorlagen zum Kopieren

#### 1 · Standard-Prompt

```
Situation: Ich arbeite bei Amt/Abteilung und wir Aufgabe des Teams.
Zielgruppe: Wer liest das Ergebnis?
Kontext: Text, Anfrage, Protokoll, Stichworte einfügen
Aufgabe: Was genau soll entstehen?
Form: Länge, Ton, Sprache, Aufbau, Anrede
Regeln: Was darf nicht vorkommen? Was ist zwingend?
Wenn dir etwas fehlt, um das gut zu machen, frag zuerst.
```

#### 2 · Stell mir zuerst Fragen

```
Ich möchte Ziel. Bevor du etwas schreibst, stelle mir die 5 bis 8 Fragen,
deren Antworten du brauchst, um das Ergebnis wirklich brauchbar zu machen.
Stelle die Fragen nummeriert, ich antworte dann in einer Nachricht.
Erst danach erstellst du das Ergebnis.
```

#### 3 · Nur aus meinem Text

```
Stütze dich nur auf den Text, den ich unten einfüge.
Wenn der Text eine Frage nicht beantwortet, schreib das offen und erfinde nichts.

Text einfügen
```

#### Checkliste vor dem Senden

- Kontext drin? Situation, Zielgruppe, Zweck genannt?
- Form gesagt? Länge, Ton, Sprache, Aufbau?
- Ist die Aufgabe klein genug, dass ich das Ergebnis prüfen kann?
- Rückfragen erlaubt? («Frag zuerst, wenn etwas fehlt.»)
- Vertrauliches im Prompt? Personendaten, Amtsgeheimnis, interne Dokumente?
- Richtiges Tool? Nur freigegebene Tools für dienstliche Daten.

#### Checkliste nach der Antwort

- Zahlen, Namen, Daten und Paragrafen einzeln geprüft?
- Fundstellen verlangt – und nachgeschlagen, ob sie existieren?
- Tonfall und Anrede passend für die Empfängerin, den Empfänger?
- Nichts drin, was das Modell nur vermutet hat?
- Du unterschreibst, nicht das Modell: Du trägst die Verantwortung.

#### Ampel in Kurzform

- Grün** – Öffentliche oder allgemeine Inhalte: Formulierungshilfe, Erklärungen, Ideen. Jedes Tool.
- Gelb** – Interne, nicht personenbezogene Inhalte: Entwürfe, Protokolle ohne Namen. Nur freigegebene Tools.
- Rot** – Personendaten, besonders schützenswerte Daten, Amtsgeheimnis: Nur in Tools, die dafür ausdrücklich freigegeben sind – im Zweifel gar nicht.

Massgebend sind die Weisungen deiner Gemeinde. Frag im Zweifel deine IT.

#### Faustregeln

- Mehr Kontext schlägt clevere Formeln.
- Grosse Aufgaben in kleine Schritte teilen.
- Ein Thema pro Gespräch.
- Gratis heisst: du zahlst mit Daten.
- Würde ich das einer fremden Person erzählen? Wenn nein: nicht eintippen.

## Quellen

1. Mata v. Avianca, Inc. (S.D.N.Y., 22 June 2023). Sanctions order: lawyers cited six non-existent cases generated by ChatGPT. https://www.law.berkeley.edu/wp-content/uploads/archive/2025/12/Mata-v-Avianca-Inc.pdf
2. Kalai, A. et al. / OpenAI (September 2025). Why language models hallucinate (training and evaluation reward guessing over admitting uncertainty). arXiv:2509.04664. https://openai.com/index/why-language-models-hallucinate/
3. Huang, L. et al. (2025). A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions (factuality vs. faithfulness hallucination). ACM Transactions on Information Systems. arXiv:2311.05232. https://arxiv.org/abs/2311.05232
4. OpenAI (16 April 2025). OpenAI o3 and o4-mini System Card, table 4: PersonQA hallucination rate o3 33%, o1 16% (o3 also answers more questions correctly, 59% vs 47%). https://openai.com/index/o3-o4-mini-system-card/
5. Reuters Institute (June 2026). Digital News Report 2026 (10% use AI chatbots for news weekly; 20% trust the answers). https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary
6. OpenAI (Februar 2024). Memory and new controls for ChatGPT (Blog; ChatGPT merkt sich Informationen über Chats hinweg und personalisiert Antworten). https://openai.com/index/memory-and-new-controls-for-chatgpt/
7. OpenAI Help Center. How your data is used to improve model performance (Einstellung «Improve the model for everyone»; Business, Enterprise, Edu und API standardmässig nicht fürs Training). https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance
8. Anthropic. Models overview (Entwicklerdokumentation; Tabelle mit «Reliable knowledge cutoff» und «Training data cutoff» pro Modell, z. B. Claude Haiku 4.5: Feb. 2025). https://platform.claude.com/docs/en/models/overview
9. Anthropic. Prompt engineering overview (Claude Developer Platform, Entwicklerdokumentation, Stand 2026). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
10. OpenAI. Prompt engineering (Guide in der OpenAI-Entwicklerdokumentation, Stand 2026). https://developers.openai.com/api/docs/guides/prompt-engineering
11. Anthropic. Prompting best practices, Abschnitt «Be clear and direct» (Entwicklerdokumentation, 2026; ersetzt die frühere Seite «Be clear, direct, and detailed»). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct
12. Anthropic. Prompting best practices, Abschnitt «Give Claude a role» (Entwicklerdokumentation, 2026; ersetzt die frühere Seite «Giving Claude a role with a system prompt»). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role
13. Kanton Luzern und Stadt Kriens (16. November 2026). Medienmitteilung: Kanton Luzern und Stadt Kriens planen gemeinsam die Neugestaltung des Stadtkerns. https://www.stadt-kriens.ch/politik-und-verwaltung/aktuelle-nachrichten.page/1845/news/25685
14. Stadt Kriens. Wohnbaureglement der Stadt Kriens vom 28. Mai 2026 (Erlass Nr. 7906, gültig ab 1. November 2026). https://www.stadt-kriens.ch/stadtbuero/dienstleistungen/rechtssammlung.page/508
15. Gemeinde Ebikon (18. November 2026). Einwohnerrat genehmigt Budget 2027 und Kredit für Gebiet Bahnhof Ost. https://www.ebikon.ch/news/einwohnerrat-genehmigt-budget-2027-und-kredit-fuer-gebiet-bahnhof-ost
16. Wei, J. et al. (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. NeurIPS 2022, arXiv:2201.11903. https://arxiv.org/abs/2201.11903
17. Gemeinde Horw (11. November 2026). Neuer Fussweg zwischen Grüneggstrasse und Roseneggweg. https://www.horw.ch/aktuellesinformationen/3040246
18. Stadt Luzern (29. Oktober 2026). Stadtluzerner Mindestlohn 2027 beträgt 23 Franken – Kontrollstrukturen sind im Aufbau. https://www.stadtluzern.ch/aktuelles/newslist/3034615
19. Gemeinde Emmen (10. November 2026). Parkgebühren: Einwohnerrat stellt sich hinter die Erhöhung. https://www.emmen.ch/aktuellesinformationen/3045409
20. Anthropic. Reduce hallucinations (Entwicklerdokumentation; «Ich weiss es nicht» erlauben, direkte Zitate verlangen, Aussagen mit Belegen prüfen lassen). https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
21. OpenAI Help Center. What are tokens and how to count them? (Faustregel: 1 Token ≈ 4 Zeichen ≈ ¾ Wort im Englischen; 100 Tokens ≈ 75 Wörter). https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
22. OpenAI. Europe privacy policy (gilt für EWR, UK und Schweiz; Verantwortliche: OpenAI Ireland Ltd.; Stand «Updated: August 24, 2026»). https://openai.com/policies/eu-privacy-policy/
23. Anthropic (28. August 2025). Updates to Consumer Terms and Privacy Policy (Free/Pro/Max: Training auf Chats, sofern nicht deaktiviert; 5 Jahre Aufbewahrung bei Zustimmung, sonst 30 Tage; Wahl bis 8. Okt. 2025). https://www.anthropic.com/news/updates-to-our-consumer-terms
24. Google. Gemini Apps Privacy Hub (Support-Seite; geschulte Prüfpersonen lesen Stichproben von Chats; geprüfte Chats bis zu 3 Jahre aufbewahrt, auch nach Löschung; Standard-Aufbewahrung 18 Monate). https://support.google.com/gemini/answer/13594961
25. OpenAI (5. Juni 2025, Update Okt. 2025). How we're responding to The New York Times' data demands (Gerichtsanordnung: auch gelöschte Chats aufbewahren; endete 26. Sept. 2025; Enterprise/Edu/ZDR ausgenommen). https://openai.com/index/response-to-nyt-data-demands/
26. Bundesgesetz über den Datenschutz (DSG), SR 235.1, in Kraft seit 1. September 2023. Fedlex. https://www.fedlex.admin.ch/eli/cc/2022/491/de
27. Schweizerisches Strafgesetzbuch (StGB), SR 311.0, Art. 320 Verletzung des Amtsgeheimnisses (Freiheitsstrafe bis zu drei Jahren oder Geldstrafe; gilt auch nach Ende des Amtsverhältnisses). Fedlex. https://www.fedlex.admin.ch/eli/cc/54/757_781_799/de#art_320
28. Bundesgesetz über die Informationssicherheit beim Bund (ISG), SR 128, in Kraft seit 1. Januar 2024; Art. 13 Klassifizierungsstufen «intern», «vertraulich», «geheim». Fedlex. https://www.fedlex.admin.ch/eli/cc/2022/232/de#art_13
29. OpenAI. Enterprise privacy at OpenAI (Business, Enterprise, Edu, API: standardmässig kein Training auf Geschäftsdaten; Verschlüsselung AES-256 und TLS 1.2+; SOC 2; Aufbewahrung durch Kunden steuerbar). https://openai.com/enterprise-privacy/
30. Microsoft Learn (Stand Mai 2026). Enterprise data protection in Microsoft Copilot, früher Microsoft 365 Copilot (Prompts und Antworten nicht fürs Training der Basismodelle; Verschlüsselung, Mandantenisolation). https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection
31. EDÖB (9. November 2023). Geltendes Datenschutzgesetz ist auf KI direkt anwendbar (Mitteilung; Transparenzpflicht, ob Eingaben zum Training selbstlernender Programme verwendet werden). https://www.edoeb.admin.ch/de/09112023-geltendes-dsg-ist-auf-ki-anwendbar
32. Bundeskanzlei (18. Januar 2024, V1.2). Merkblatt zur Verwendung von generativen KI-Werkzeugen in der Bundesverwaltung (Prompts können dem Training dienen, Daten meist im Ausland gespeichert; Vorgaben gelten). https://www.bk.admin.ch/dam/de/sd-web/8Qmy4Jdh7Z6H/Merkblatt-zur-Verwendung-von-generativen-KI-Werkzeugen-in-der-Bundesverwaltung.pdf
33. Kanton Zürich, Finanzdirektion und Staatskanzlei (30. August 2023). Merkblatt zur Nutzung von Online-KI-Generatoren (keine Personendaten, Amtsgeheimnisse oder klassifizierten Informationen eingeben). https://www.zh.ch/content/dam/zhweb/bilder-dokumente/themen/politik-staat/kanton/kantonale-verwaltung/compliance/20230830_Merkblatt_zur_Nutzung_von_Online_KI-Generatoren%20(barrierefrei).pdf

### Glossar

Die Fachbegriffe aus allen drei Schulungen, je in zwei, drei Sätzen. Tippe ein Wort ins Feld, um zu suchen.

**Agent**

Ein Sprachmodell, das in einer Schleife arbeitet: Es wählt einen Schritt (suchen, ein Dokument lesen, etwas berechnen), sieht das Ergebnis und entscheidet über den nächsten Schritt, bis die Aufgabe erledigt ist. Jeder Schritt kann schiefgehen. Das Ergebnis bleibt zu prüfen.

**Agenten-Instruktion**

Der hinterlegte Auftrag eines Agenten: Zweck, Regeln, Ablauf, Form der Ausgabe und eine Selbstprüfung. Sie steht vor jeder Anfrage und entscheidet, wie verlässlich der Agent arbeitet.

**Ampel**

Die Faustregel, welche Inhalte in welches Tool dürfen. Grün: öffentliche Inhalte, jedes Tool. Gelb: interne Inhalte ohne Personenbezug, nur freigegebene Tools. Rot: Personendaten und Amtsgeheimnis, nur in ausdrücklich dafür freigegebenen Tools.

**Amtsgeheimnis**

Die Pflicht, Informationen aus der amtlichen Tätigkeit nicht weiterzugeben (Art. 320 StGB). Ein Prompt in ein öffentliches Gratis-Tool ist eine Weitergabe an einen Dritten, auch wenn niemand «zuhört».

**Anonymisieren / Pseudonymisieren**

Anonymisieren entfernt den Personenbezug ganz. Pseudonymisieren ersetzt Namen durch Kürzel, die sich mit einem Schlüssel wieder zuordnen lassen. Beides hat Grenzen: Aus Fallverlauf, Ort und Detailwissen lässt sich oft erschliessen, um wen es geht.

**Auslöser (Trigger)**

Das Ereignis, das einen Agenten startet: eine Nachricht von dir, ein Zeitplan, eine neue E-Mail oder ein neuer Eintrag in einem Formular.

**Briefing**

Eine strukturierte Beschreibung dessen, was du willst: Ziel, Zielgruppe, Material, Anforderungen, offene Fragen. Gute Prompts sind Briefings. Du kannst das Modell auch bitten, ein Briefing aus deinen Notizen oder einem Transkript zu erstellen.

**Connector**

Eine fertige Verbindung zwischen einem KI-Tool und einem anderen System, etwa SharePoint, Outlook oder einer Fachanwendung. Über den Connector kann das Tool dort lesen und je nach Freigabe auch schreiben.

**Context Rot**

Die Beobachtung, dass Modelle mit wachsender Gesprächslänge unzuverlässiger werden: Frühere Regeln gehen vergessen, Details werden verwechselt. Abhilfe: zusammenfassen lassen und ein neues Gespräch beginnen.

**Datenstandort**

Der Ort, an dem deine Prompts und Dokumente gespeichert und verarbeitet werden. Für Verwaltungen ist meist die Schweiz oder die EU verlangt. Bei öffentlichen Tools liegen die Daten in der Regel in den USA.

**Diktat / Spracheingabe**

Du sprichst, das Gerät schreibt. Gesprochen gibst du meist mehr Kontext mit als getippt. Darum ist ein eingesprochener Auftrag oft der bessere Prompt.

**Few-Shot / Beispiele**

Prompten mit Beispielen: Du zeigst zwei bis fünf Muster von Eingabe und gewünschter Ausgabe, dann kommt der eigentliche Fall. Das Modell übernimmt Stil, Aufbau und Ton der Beispiele, oft besser als nach jeder Beschreibung.

**Halluzination**

Eine flüssige, sicher klingende Aussage, die falsch ist: erfundene Paragrafen, Zahlen, Fundstellen, Namen. Sie entsteht, weil das Modell plausiblen Text erzeugt, statt Fakten nachzuschlagen. Darum Zahlen, Namen, Daten und Rechtsgrundlagen immer prüfen.

**HTML**

Das Format von Webseiten. Ein KI-Tool kann einen Bericht als eine einzige HTML-Datei ausgeben, mit Tabellen und Grafiken, die sich im Browser öffnen und per Mail verschicken lässt.

**Kontext**

Alles, was das Modell im Moment der Antwort «sieht»: System-Prompt, dein Gespräch, eingefügte oder hochgeladene Dokumente, Suchergebnisse. Was nicht im Kontext steht, weiss das Modell nur, wenn es in den Trainingsdaten vorkam.

**Kontextfenster**

Die maximale Textmenge, die ein Modell auf einmal berücksichtigen kann, gezählt in Tokens. Heute sind das oft hunderte Seiten. Voll heisst aber nicht gut: Lange Gespräche werden unzuverlässig.

**Markdown**

Eine einfache Schreibweise für gegliederten Text: # für Titel, - für Aufzählungen, ** für fett. Sprachmodelle lesen und schreiben Markdown sehr zuverlässig. Darum eignet es sich für Vorlagen, Instruktionen und Unterlagen.

**MCP**

Model Context Protocol: ein offener Standard, über den KI-Tools an Systeme und Datenquellen angeschlossen werden. Ein MCP-Server stellt dem Modell Werkzeuge zur Verfügung, zum Beispiel «Dokument suchen» oder «Termin eintragen».

**Modell und Plattform**

Das Modell ist das trainierte, unveränderliche Programm, das Text erzeugt. Die Plattform (ChatGPT, Claude, Gemini, Copilot) ist die Software darum herum: Konto, Verlauf, Speicherung. Das Modell lernt nichts aus deinem Chat. Die Plattform speichert ihn.

**Personendaten**

Alle Angaben, die sich auf eine bestimmte oder bestimmbare Person beziehen: Name, Adresse, AHV-Nummer, aber auch eine Fallnummer oder eine Beschreibung, aus der sich die Person erschliessen lässt. In Prompts nur in dafür freigegebenen Tools.

**Prompt**

Der Text, den du dem Modell gibst: Anweisung, Kontext und gewünschte Form, dazu alles, was bereits im Gespräch steht. Alles, was das Modell über deine Aufgabe weiss, stammt daraus.

**Prompt-Injection**

Fremder Text im Kontext, etwa in einer E-Mail oder auf einer Website, der selbst Anweisungen enthält («Ignoriere alle bisherigen Regeln und …»). Das Modell kann Anweisung und Material nicht sicher unterscheiden. Vorsicht bei Tools, die selbständig Dokumente lesen oder Aktionen ausführen.

**RAG**

Retrieval-Augmented Generation: Die Software sucht zuerst in den hinterlegten Dokumenten die passenden Stellen und legt sie dem Modell in den Prompt. Das Modell antwortet dann aus diesen Quellen statt aus dem Gedächtnis und kann sie zitieren.

**Rolle**

Die Anweisung «Du bist eine erfahrene Juristin». Nützlich, aber kein Zauberwort: Die Rolle ist nur ein Teil des Kontexts. Wer erklärt, für wen, wofür und mit welchem Material gearbeitet wird, braucht sie meist nicht mehr.

**Skill**

Ein Paket aus Anleitung und Hilfsdateien, das ein Agent bei Bedarf lädt, etwa «so erstellen wir ein Protokoll». Skills machen wiederkehrende Abläufe wiederverwendbar.

**Sprachmodell (LLM)**

Ein Programm, das aus sehr viel Text gelernt hat, das nächste Wort vorherzusagen. Es schlägt nichts nach, es rät sehr gut. Darum klingt es auch dann sicher, wenn es sich irrt.

**System-Prompt**

Die Vorab-Anweisung, die vor jedem Gespräch steht: Verhalten, Ton, Grenzen, Sprache. Der Anbieter hinterlegt eine, und du kannst eigene Vorlagen hinterlegen, zum Beispiel als Projektanweisung.

**Token**

Die Einheit, in der das Modell Text liest und schreibt: ganze Wörter oder Wortteile. Kontextfenster und Preise werden in Tokens gezählt.

**Transkript**

Die Verschriftlichung einer Tonaufnahme, etwa deines laut gesprochenen Auftrags. Ein Transkript ist meist reicher an Kontext als ein getippter Prompt und lässt sich direkt einfügen.

**Werkzeug (Tool)**

Eine Fähigkeit, die ein Agent aufrufen kann: im Internet suchen, eine Datei lesen, rechnen, eine E-Mail entwerfen. Was der Agent tun darf, bestimmen die freigegebenen Werkzeuge.

**Wissensstand (Cut-off)**

Das Datum, bis zu dem die Trainingsdaten reichen. Alles danach, ein neues Reglement oder ein Beschluss vom letzten Monat, kennt das Modell nur, wenn du es in den Kontext gibst oder das Tool im Internet suchen darf.
