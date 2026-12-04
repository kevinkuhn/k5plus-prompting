# Changelog

## [0.12.1] - 2026-12-04
### Fixed
- «KI-Tools im Überblick» trägt in der Übersicht und im Menü eine Foliennummer wie die Kapitel (Advanced: 21). In Beginner und Intermediate zählt die Seite ebenfalls mit; die Kapitel danach rücken um eins

## [0.12.0] - 2026-12-04
### Added
- Advanced: Seite «KI-Tools zum selber Experimentieren» (acht Tools mit Logo und Sitz des Anbieters, Kevins Go-to markiert) im Teil Governance, nach der Prompt-Bibliothek
### Removed
- Advanced: Kapitel «Checkliste vor dem Produktivstart». Die Verweise darauf in «Risiken», «Prompt-Bibliothek» und im Ablauf sind angepasst

## [0.11.2] - 2026-12-04
### Removed
- Advanced: Kapitel «Gleiche Bausteine, andere Namen» (Vergleichstabelle der vier Plattformen). Die Verweise darauf in «Bausteine» und «Anbindung» sind angepasst

## [0.11.1] - 2026-12-02
### Changed
- Intermediate, Übung 2: «Erst belegen, dann schreiben» ist die erste von acht aufklappbaren Übungen statt der aufgeklappte Hauptteil. So ist die ganze Auswahl sofort sichtbar; die Seite heisst neu «Übung 2: Such dir eine aus»
### Fixed
- Das Glossar steht wieder als Seite in jedem Deck, nach den Quellen. Inhalt in allen Stufen gleich (alle Begriffe, aus `src/content/glossar.html`); `glossar.html` im Root bleibt

## [0.11.0] - 2026-12-02
Rückmeldung «mehr konkrete Beispiele, am liebsten je Abteilung» (acht Nennungen in 175 Feedbacks).
### Added
- Übungsseiten aller Stufen: Auswahl «Deine Abteilung» (acht Bereiche). Die Beispielaufgabe, eine typische Anfrage oder der Agent richten sich danach; die Wahl bleibt im Browser gespeichert. Die Beispiele stehen in `src/abteilungen.py`
- «Weiter üben» unten auf der Seite von Übung 2 (Beginner, Intermediate) und der Übung (Advanced): aufklappbare, geführte Übungen mit Prompt zum Kopieren und einem Beispiel je Abteilung, für eigene Unterlagen
- Seite «KI-Tools zum selber Experimentieren» in Beginner und Intermediate: acht Tools mit Logo, Sitz des Anbieters und Link

## [0.10.0] - 2026-12-02
Umsetzung der Rückmeldungen aus den Durchführungen bis 2.12. (175 Feedbacks): weniger Stoff und weniger Bewegung im Intermediate.
### Changed
- Ein Glossar für alle drei Stufen unter `glossar.html`, mit Suchfeld und einer Marke pro Begriff, in welcher Stufe er vorkommt. Die Decks verlinken dorthin; die alten Adressen leiten weiter. Im PDF und im Markdown jeder Stufe steht das ganze Glossar
- Intermediate, Übung 2: «Erst belegen, dann schreiben» statt «Ein Prompt, zwei Tools». Eine Anfrage mit vier Fragen zu den Ladenöffnungszeiten von Ebikon, mit zwei Fallen und einer Frage, die die Mitteilung nicht beantwortet; dazu eine Auflösung
- «Sprechen statt tippen», «Lange Gespräche» und «Kontext mitgeben» ohne Animation: nur das Gespräch mit dem Team, nur der Zustand nach 60 Nachrichten, nur der Umschalter ohne und mit Dokumenten
### Removed
- Intermediate-Deck: Kapitel «Die KI baut den Prompt», «Vorlagen hinterlegen: der System-Prompt», «Derselbe Prompt in drei KIs» und «Gratis heisst: du zahlst mit Daten»

## [0.9.0] - 2026-12-01
### Removed
- Beginner-Deck: Kapitel «In Runden arbeiten» und «Ein Prompt, der fast immer passt». Der Teil «Was tippe ich ein?» geht von «Kleine Schritte» direkt zu «Rückfragen»; die Ablauf-Seite nennt die beiden Kapitel nicht mehr. Die Vorlage «Standard-Prompt» bleibt auf dem Spickzettel

## [0.8.0] - 2026-12-01
### Added
- Advanced-Deck: Kapitel «Auch die Instruktion braucht Kontext, keine Rolle» nach «Vier Stufen». Eine Instruktion nur mit Rolle steht neben einer mit Zweck, Regeln und Ablauf, geprüft an den drei Anfragen aus der Übung

## [0.7.0] - 2026-11-30
Umsetzung der Rückmeldungen aus den ersten vier Durchführungen (80 Feedbacks).
### Added
- Seite «Fragen bis hierhin?» in der Mitte des Inputs, in allen drei Decks
- Seite «Jetzt bist du dran» vor den Übungen: 5 Minuten Pause, 15 Minuten Übung, 5 Minuten Formular
- Glossar nach den Quellen, pro Stufe nur die dort verwendeten Begriffe
- Folieninhalt als Markdown-Datei, zum Herunterladen neben den PDFs
- Übungen mit Spracheingabe: Ausweg über Teams, wenn der Browser das Mikrofon sperrt
### Changed
- Ablauf-Seiten nennen die Teile des Decks und den roten Faden
- Advanced beginnt mit «Kontext schlägt Rolle» als Rückblick auf den guten Prompt; der erste Teil heisst neu «Prompts» statt «Formate»
- Fussnoten öffnen die Quelle direkt in einem neuen Tab statt auf der Quellenseite
- «Derselbe Prompt in drei KIs» und Übung 2 (Intermediate): Ladenöffnungszeiten 2027 von Ebikon statt der kurzen Baustellenmeldung von Horw
- «Gemeindealltag»: Horw mit dem neuen Fussweg Grüneggstrasse
- Übung 2 in Beginner und Intermediate ist als Zusatz für Schnelle markiert, die Übung im Advanced auf 15 Minuten ausgelegt

## [0.6.0] - 2026-11-25
### Added
- Kapitel «Drei Regeln, wenn ein Agent getäuscht wird» (Intermediate nach «Was ist ein Agent», Advanced nach «Risiken»): Entwurf statt Versand, minimale Rechte, Rückfrage nur bei unumkehrbaren Schritten, dazu die drei Kreise nach Simon Willison und die Regel «höchstens zwei» von Meta. Quellen am Original geprüft

## [0.5.0] - 2026-11-25
### Added
- Intermediate-Deck: Kapitel «Das Modell lernt nicht mit» aus dem Beginner-Deck übernommen, im Teil «Tool und Datenschutz» vor «Gratis oder bezahlt»

## [0.4.1] - 2026-11-25
### Fixed
- Diktat-Übungen (Intermediate, Advanced): Anleitung für den Mac korrigiert. Die Diktierfunktion muss zuerst eingeschaltet werden, einen festen Kurzbefehl mit fn gibt es nicht

## [0.4.0] - 2026-11-25
### Added
- Seite «Ein Experiment» vor der Ideensammlung (alle drei Decks): zehn Praktikantinnen und Praktikanten als Gedankenspiel, dazu vier Merkmale geeigneter Aufgaben

## [0.3.1] - 2026-11-25
### Changed
- Ideensammlung: QR-Code zum Formular verkleinert

## [0.3.0] - 2026-11-25
### Added
- Ideensammlung (alle drei Decks): Formular von K5Plus verlinkt, mit QR-Code zum Scannen

## [0.2.1] - 2026-11-24
### Fixed
- Beginner-Deck: Durchführung vom 26.11. ergänzt

## [0.2.0] - 2026-11-23
### Added
- Diktat-Übungen (Intermediate, Advanced): AudioProto-Demo verlinkt, um auf Schweizerdeutsch einzusprechen und das Transkript ins KI-Tool zu übernehmen

## [0.1.0] - 2026-11-22
### Added
- Kurs-Engine für drei Decks aus einem gemeinsamen Kapitelpool, Erscheinungsbild nach den Google-Slides-Vorlagen
- Beginner-Deck: 16 Kapitel, Ablauf, Umfrage, zwei Übungen, Ideensammlung, Spickzettel
- Figur «Grosse Aufgaben in kleine Schritte teilen»
- Beispiele aus aktuellen Mitteilungen von Ebikon, Emmen, Horw, Kriens und Luzern
- Intermediate-Deck: 19 Kapitel mit RAG-Schema, Prompt-Hilfe, Stil, Tool-Wahl, zwei Übungen
- Advanced-Deck: 20 Kapitel zu Markdown, HTML, Agenten, Anbindung, Prüfen und Governance, zwei Übungen
- Spickzettel und Handout als PDF pro Stufe
