# Skill „Behindertenhilfe Tirol (TTHG)“ – Kurzinfo

Version: Beta · Stand: 15.12.2026

## Worum es geht

Dieser Skill ist ein Regelwerk für KI-Anwendungen (Claude, ChatGPT, Gemini, Copilot u. a.) zur Behindertenhilfe in Tirol. Er unterstützt bei zwei Aufgaben:

1. **Fragen beantworten** zum Tiroler Teilhabegesetz (TTHG), zu den Verordnungen, Richtlinien und Leistungsbeschreibungen sowie zu den Bedarfs- und Entwicklungsplänen – mit Quellenangaben und unter Beachtung der Normenhierarchie.
2. **Dokumente erstellen und prüfen** (z. B. Konzepte, Stellungnahmen, Leistungsbeschreibungen) in einheitlicher Fachsprache.

Inhalt: Sprach- und Antwortregeln, Leistungskatalog mit Leistungscodes, Glossar, Eckdaten und Mustertext der Leistungsbeschreibungen, Kostenbeiträge und Tarife, Zusammenfassungen der beiden Bedarfs- und Entwicklungspläne sowie die Quelltexte (TTHG, Verordnungen samt Anlagen, Richtlinien, Pläne).

## Beta-Version

Die Beta-Version ist für alle frei zugänglich. Sie wird von mir (Stefan Salzgeber) gezielt an Personen verteilt, die damit arbeiten möchten und die bereit sind, Rückmeldung (siehe unten) zu geben. Gerne darf die Version an weitere Personen weitergegeben werden. Bitte nicht einfach nur streuen, sondern gezielt Personen geben, bei denen ihr damit rechnet, dass sie damit auch arbeiten. Breit informieren werde ich dann, wenn sich nach den ersten Rückmeldungen eine einigermaßen stabile Version abzeichnet.

## Zwei Varianten

**Markdown-Datei – alles in einer Datei, Quelltexte verlinkt**

- Die einfache Version für jede KI (ChatGPT, Gemini, Copilot, Claude u. a.) und für Personen mit wenig KI-Erfahrung
- Download: https://github.com/sts-ibk/skill_behindertenhilfe_tirol/releases/latest/download/skill_behindertenhilfe_tirol.md

**ZIP – Skill mit allen Dateien und Quelltexten**

- Die performantere Version (etwas schneller, braucht weniger Token) für Claude (als Skill hochladen); für andere KIs entpacken und Dateien einzeln hochladen.
- Download: https://github.com/sts-ibk/skill_behindertenhilfe_tirol/releases/latest/download/skill_behindertenhilfe_tirol.zip

Die Links liefern immer den aktuellen Stand. Der Stand steht in den Dateien selbst.

## So verwenden

- **Einfache Version:** Die Markdown-Datei zu Beginn eines Chats hochladen – oder dauerhaft hinterlegen, wo das möglich ist (z. B. Projekt, eigener GPT, Gem, Notizbuch). Dazuschreiben: „Arbeite nach diesem Regelwerk.“
- **Claude:** ZIP-Datei in Claude als Skill hochladen (in den Einstellungen, Bereich Skills bzw. Fähigkeiten). Der Skill wird dann bei passenden Fragen automatisch verwendet. Geht auch bei anderen KIs, ist aber leider nicht einheitlich.
- **Quellen zuerst:** Die KI soll jede Frage zuerst am Skill und an den Quelltexten prüfen – auch Fragen, die wie allgemeine Rechtsfragen wirken. Allgemein antwortet sie nur, wenn kein Bezug zu einer Quelle besteht, und sagt das dann ausdrücklich. Wo eigene Anweisungen hinterlegt werden können (Projekt, eigener GPT, Gem), den Satz „Jede Frage zuerst am Skill prüfen; allgemein nur ohne Quellenbezug und mit Hinweis.“ mit hinterlegen.
- **Rolle angeben:** Die KI richtet die Antwort nach der Rolle der Fragenden aus (z. B. Nutzerin, Erwachsenenvertreterin, Angehörige, Beratungsstelle, Dienstleisterin, Bezirksverwaltungsbehörde, Abteilung). Am besten in der Frage dazuschreiben, aus welcher Sicht gefragt wird.
- **Quelltexte:** In der Markdown-Datei sind Gesetz, Verordnungen, Richtlinien und Pläne verlinkt. Manche KIs öffnen Links nicht oder nur eingeschränkt; dann bei Bedarf die KI auffordern, den Link zur Quelle anzuzeigen.

## Wichtig

- **Keine personenbezogenen Daten** von Nutzerinnen, Angehörigen oder Mitarbeiterinnen in eine KI eingeben.
- Antworten der KI sind eine Arbeitshilfe, **keine Rechtsauskunft**. Vor Verwendung in verbindlichen Texten die Originalquelle prüfen (RIS bzw. Land Tirol). Die Quelltexte sind umgewandelte, für KI-Abfragen optimierte Fassungen; maßgeblich sind die Originale.
- Der Skill gibt den Stand des angegebenen Datums wieder. Die Rechtsquellen im RIS (TTHG und Verordnungen) werden wöchentlich automatisiert auf Änderungen geprüft.

## Rückmeldungen

Fehler, Lücken oder Praxiswissen (z. B. alternative Leistungsbezeichnungen) sind willkommen. Die KI erkennt mögliche Anlässe, fragt nach und bereitet auf Wunsch eine kurze Mail vor; abgeschickt wird sie von dir selbst. Adresse: tthg.skill@gmail.com. Es dürfen auch Wünsche geäußert werden.

Rückmeldungen, die zur Weiterentwicklung in den Skill eingearbeitet werden, werden als solche kenntlich gemacht. Expertise von Fachpersonen wird als solche benannt und ggf. mit dem Hinweis versehen, von welcher Organisation oder aus welchem Bereich sie kommt. Es werden keine Namen verwendet.

Diese Beta-Version wird recht schnell veraltet sein. Personen, von denen es Rückmeldung gibt, werden über neue Versionen informiert.

Alle Dateien und der Änderungsverlauf sind öffentlich einsehbar: https://github.com/sts-ibk/skill_behindertenhilfe_tirol. Ich verwende keinen Firmenaccount, weil Zugänge und Automatisierung dort zu stark eingeschränkt wären. Sollte jemand das Wissen (md-Dateien …) für andere Zwecke verwenden, dann gerne. Fair use (u. a. Quellenangabe, Info) wäre willkommen.
