"""Beispiele je Abteilung für die Übungen.

In einem Kapitel steht {{abt:picker}} für die Auswahl und {{abt:<feld>}} für die Beispiele eines Feldes.
build.py setzt dafür alle Varianten ein; das Widget «dept» zeigt nur die gewählte Abteilung.
Alle Beispiele sind erfunden und nennen keine Zahlen, Fristen oder Regeln: Die liefert die eigene Unterlage.
"""

ABTEILUNGEN = [
    ("allgemein", "Allgemein"),
    ("einwohner", "Einwohnerdienste"),
    ("bau", "Bau und Planung"),
    ("finanzen", "Finanzen und Steuern"),
    ("soziales", "Soziales und Beratung"),
    ("bildung", "Bildung und Schule"),
    ("personal", "Personal"),
    ("betrieb", "Infrastruktur und IT"),
]

BEISPIELE = {
    # Übung 1 Intermediate: eine Aufgabe zum Einsprechen
    "aufgabe": {
        "allgemein": "Die Stadt Kriens lädt zur ersten Informationsveranstaltung zur Neugestaltung des Stadtkerns ein: 21. Januar 2027, 19 bis 20 Uhr, Pilatussaal im Stadthaus Kriens.[[ref:kriens-stadtkern]] Du brauchst einen Text für die Website und einen kurzen Beitrag für die sozialen Medien.",
        "einwohner": "Ab nächstem Monat gelten am Schalter neue Öffnungszeiten, und Termine lassen sich neu online buchen. Du brauchst einen Text für die Website und einen Aushang für die Tür.",
        "bau": "Eine Quartierstrasse wird drei Wochen lang saniert, die Zufahrt ist zeitweise gesperrt. Du brauchst eine Anwohnerorientierung und einen Text für die Website.",
        "finanzen": "Das Budget für das nächste Jahr ist genehmigt. Du brauchst eine Zusammenfassung für die Mitarbeitenden und fünf Fragen mit Antworten für die Website.",
        "soziales": "Ihr bietet neu eine offene Sprechstunde für Familien an. Du brauchst ein Merkblatt für Eltern und einen Text für die Website.",
        "bildung": "Die Schule lädt zum Elternabend über den Übertritt in die Oberstufe ein. Du brauchst die Einladung und eine Kurzinformation für die Website der Schule.",
        "personal": "Ihr schreibt eine Stelle in der Sachbearbeitung neu aus. Du brauchst das Inserat und einen Kurztext für LinkedIn.",
        "betrieb": "Am Samstag wird die Informatik gewartet, mehrere Anwendungen sind einige Stunden nicht erreichbar. Du brauchst eine Information für die Mitarbeitenden und eine Kurzfassung für das Intranet.",
    },
    # Übung 1 Beginner: eine typische Anfrage
    "anfrage": {
        "allgemein": "Jemand fragt, wann und wo die nächste Informationsveranstaltung der Gemeinde stattfindet.",
        "einwohner": "Eine Familie zieht zu und fragt, was sie für die Anmeldung mitbringen muss.",
        "bau": "Ein Hauseigentümer fragt, ob er für eine Luft-Wasser-Wärmepumpe ein Baugesuch braucht.",
        "finanzen": "Jemand fragt, ob er die Steuern in Raten zahlen kann und wie er das beantragt.",
        "soziales": "Eine Mutter fragt, welche Unterstützungsangebote es für Familien in der Gemeinde gibt.",
        "bildung": "Eltern fragen, wie die Anmeldung für die Tagesstrukturen abläuft.",
        "personal": "Eine Mitarbeiterin fragt, wie sie eine Weiterbildung beantragt.",
        "betrieb": "Ein Verein fragt, wie er die Turnhalle oder einen Saal reservieren kann.",
    },
    # Übung Advanced und «Weiter üben»: ein Agent
    "agent": {
        "allgemein": "Der Agent kürzt Medienmitteilungen der Gemeinde zu einer Kurzinformation für den Newsletter und markiert, was unklar ist.",
        "einwohner": "Der Agent beantwortet Anfragen zu Zuzug, Wegzug und Ausweisen aus den Merkblättern, als Entwurf für den Schalter.",
        "bau": "Der Agent prüft eingehende Baugesuche auf vollständige Unterlagen und listet auf, welche Beilagen fehlen.",
        "finanzen": "Der Agent vergleicht jeden Monat Budget und Ist-Zahlen und entwirft einen Kommentar zu den grössten Abweichungen.",
        "soziales": "Der Agent führt aus öffentlichen Angebotsseiten eine aktuelle Übersicht der Unterstützungsangebote für Familien.",
        "bildung": "Der Agent entwirft aus Terminliste und Protokollen den monatlichen Elternbrief.",
        "personal": "Der Agent beantwortet wiederkehrende Fragen der Mitarbeitenden aus dem Personalreglement, als Entwurf für das HR.",
        "betrieb": "Der Agent weist Schadenmeldungen aus dem Formular der zuständigen Stelle zu und führt die Übersicht.",
    },
    # «Weiter üben»
    "prozess": {
        "allgemein": "Wie bei euch eine Medienmitteilung entsteht, vom Entwurf bis zur Freigabe.",
        "einwohner": "Die Anmeldung nach einem Zuzug, vom ersten Kontakt bis zur Bestätigung.",
        "bau": "Der Weg eines Baugesuchs, von der Eingabe bis zum Entscheid.",
        "finanzen": "Der Weg einer Rechnung, vom Eingang bis zur Zahlung.",
        "soziales": "Ein Erstgespräch: Vorbereitung, Ablauf und Nachbearbeitung, ohne Fallangaben.",
        "bildung": "Die Organisation eines Schulanlasses, von der Planung bis zur Auswertung.",
        "personal": "Der Eintritt neuer Mitarbeitender, vom Vertrag bis zum ersten Arbeitstag.",
        "betrieb": "Eine Störungs- oder Schadenmeldung, vom Eingang bis zur Erledigung.",
    },
    "zusammenfassen": {
        "allgemein": "Ein Bericht und Antrag oder ein Geschäft des Parlaments, zusammengefasst für die Website.",
        "einwohner": "Ein Merkblatt zu Ausweisen oder zur Anmeldung, in fünf Sätzen für den Schalter.",
        "bau": "Ein Artikel aus dem Bau- und Zonenreglement, so dass ihn Bauwillige verstehen.",
        "finanzen": "Der Aufgaben- und Finanzplan oder der Jahresbericht, auf einer Seite für das Kader.",
        "soziales": "Ein öffentliches Merkblatt oder eine Richtlinie, in einfacher Sprache für Klientinnen und Klienten.",
        "bildung": "Ein Konzept oder eine kantonale Vorgabe, auf einer Seite für das Kollegium.",
        "personal": "Das Personalreglement zu einem Thema, etwa Ferien oder Weiterbildung, für neue Mitarbeitende.",
        "betrieb": "Ein Benutzungsreglement oder eine Betriebsanleitung, als Kurzanleitung.",
    },
    "vorlage": {
        "allgemein": "Antworten auf die Frage, wer in der Verwaltung wofür zuständig ist.",
        "einwohner": "Antworten auf die Frage, welche Unterlagen es für eine Wohnsitzbestätigung braucht.",
        "bau": "Rückmeldungen an Gesuchstellende, welche Unterlagen noch fehlen.",
        "finanzen": "Antworten auf Fragen zu Zahlungsfristen, Raten und Mahnungen.",
        "soziales": "Einladungen zu einem Erstgespräch, mit den Unterlagen, die mitzubringen sind.",
        "bildung": "Antworten auf Fragen der Eltern zu Absenzen und Urlaubsgesuchen.",
        "personal": "Antworten auf Bewerbungen: Eingangsbestätigung, Einladung, Absage.",
        "betrieb": "Antworten auf Reservationsanfragen für Räume und Anlagen.",
    },
    "listen": {
        "allgemein": "Die Traktandenliste und das Protokoll: Fehlt zu einem Traktandum der Beschluss?",
        "einwohner": "Zwei Fassungen eines Strassen- oder Formularverzeichnisses: Was fehlt in welcher?",
        "bau": "Die Liste der eingereichten Pläne und die Checkliste der verlangten Unterlagen.",
        "finanzen": "Zwei Auswertungen desselben Monats: Welche Konten oder Kostenstellen weichen ab?",
        "soziales": "Zwei Übersichten der Unterstützungsangebote: Was ist neu, was fehlt?",
        "bildung": "Der Jahresplan und der Raumplan: Wo überschneiden sich Anlässe?",
        "personal": "Die Stellenbeschreibung und das Inserat: Fehlt eine Anforderung?",
        "betrieb": "Das Geräteverzeichnis und die Inventarliste.",
    },
    "pruefen": {
        "allgemein": "Ein Entwurf für die Website, geprüft gegen eure Schreibweisungen.",
        "einwohner": "Ein Formular, geprüft gegen das Merkblatt: Wird alles abgefragt, was verlangt ist?",
        "bau": "Ein Baubeschrieb oder ein Konzept, geprüft gegen einen Artikel des Reglements.",
        "finanzen": "Ein Kreditantrag, geprüft gegen die Vorgaben eures Finanzreglements.",
        "soziales": "Ein Merkblatt, geprüft gegen die Regeln für einfache Sprache.",
        "bildung": "Ein Konzept, geprüft gegen die Vorgaben, die dafür gelten.",
        "personal": "Ein Stelleninserat, geprüft gegen eure Vorgaben für Sprache und Aufbau.",
        "betrieb": "Eine Offerte, geprüft gegen das Pflichtenheft: Was ist nicht abgedeckt?",
    },
    "recherche": {
        "allgemein": "Wie informieren drei andere Gemeinden über Baustellen und Anlässe?",
        "einwohner": "Welche Schalterdienste bieten vergleichbare Gemeinden online an?",
        "bau": "Wie regeln andere Gemeinden Solaranlagen oder die Kurzzeitvermietung?",
        "finanzen": "Was verlangen vergleichbare Gemeinden für dieselbe Gebühr oder Leistung?",
        "soziales": "Welche Unterstützungsangebote gibt es in der Region für Kinder, Jugendliche und Familien?",
        "bildung": "Wie organisieren andere Schulen die Tagesstrukturen oder die Elterninformation?",
        "personal": "Welche Angebote für betriebliches Gesundheitsmanagement gibt es, und was kosten sie?",
        "betrieb": "Wie lösen andere Gemeinden die Raumreservation oder die Störungsmeldung?",
    },
}
