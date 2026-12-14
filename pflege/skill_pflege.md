# Pflege des Skills „Fachsprache Behindertenhilfe Tirol“

Stand: 14.12.2026. Nur für die Pflege im Projekt „tthg“. Nicht Teil des Skills, wird nicht weitergegeben. Liegt im öffentlichen GitHub-Repo sts-ibk/skill_behindertenhilfe_tirol im Ordner `pflege/`; dieser Ordner gehört nicht zum Weitergabepaket. Öffentlich lesbar – keine vertraulichen Angaben eintragen.

## Trennung der Ebenen
- Nutzungsebene = `SKILL.md`, `references/*` und `quellen/*` im Repo (wird weitergegeben bzw. verlinkt). Enthält nur Inhalte, Grundlagen mit Fassung, Quelltexte, nicht berücksichtigte Quellen und bekannte Fehler in Quellen.
- Pflegeebene = `pflege/*` und die Projektanweisungen: Bearbeitungsstatus, Zuordnung zu Skill-Dateien, Projektdateien, offene Aufgaben.
- Verweise laufen nur von hier auf den Skill, nie umgekehrt. Keine Inhalte doppelt führen: Fassungen und Quellenliste stehen nur in references/quellen.md, Status und Zuordnung nur hier.
- Im Skill keine Projekt-Dateinamen und keine Arbeitsvermerke verwenden; auf die Quelltexte in `quellen/` (Links in references/quellen.md) und die Originalquelle (RIS bzw. Land Tirol) verweisen. Der Skill verweist nie auf `pflege/`.

## Schreibregeln für die Skill-Dateien
- Generisches Femininum wie im TTHG (z. B. Nutzerin, Dienstleisterin, Mitarbeiterin, Sachverständige, Bearbeiterin) – auch in den Skill-Dateien selbst, nicht nur in den Texten, die mit dem Skill entstehen. Ausnahme: wörtliche Zitate in Originalschreibweise.
- Keine Gesamtüberarbeitung: Bestehende Dateien werden nicht auf einmal umgeschrieben. Immer wenn eine md-Datei ohnehin geändert wird, die ganze Datei auf generisches Femininum prüfen und angleichen.

## Ablauf bei neuen Quellen
1. Betroffene Skill-Dateien und Änderungen kurz auflisten.
2. Nach Freigabe: Quelltext als Markdown in `quellen/` ablegen (siehe „Quelltexte“), Änderungen in den Skill-Dateien vornehmen und ins Repo committen (Commit-Nachricht: was und warum).
3. Status in dieser Datei aktualisieren; references/quellen.md (inkl. Link auf den Quelltext) und Stand-Datum in allen geänderten Skill-Dateien aktualisieren.

## Quelltexte (`quellen/`)
- Ordner: `gesetz/` (auch Auszüge aus Bundesgesetzen), `verordnungen/`, `richtlinien/`, `plaene/`, `qualifikationen/`, `vereinbarungen/` (Protokolle und Vereinbarungen mit der Abteilung), `fachpositionen/` (Positionspapiere der argeSODiT, Fachpositionen einzelner Dienstleisterinnen), `formulare/` (Formulare des Landes, nur Struktur ohne Platzhalter), `un-ausschuss/` (Allgemeine Bemerkungen, Leitlinien und Abschließende Bemerkungen des UN-Ausschusses; deutsche Fassung, Original verlinkt; seit 12.12.2026).
- Einmalige Dokumente (z. B. Besprechungsprotokolle) tragen das Datum im Namen (`protokoll-…-JJJJ-MM-TT.md`), weil das Datum das Dokument bezeichnet und keine Fassung.
- Nicht veröffentlichte Dokumente: nur als Markdown ohne Personennamen, kein PDF im Repo; im Dokumentkopf Originalname und Bezugsquelle angeben.
- **Herkunft protokollieren (seit 11.12.2026):** Bei jedem als Quelle hochgeladenen PDF festhalten, wer es wann bereitgestellt hat – im Dokumentkopf des Quelltexts, in references/quellen.md und im Bearbeitungsstatus hier. Formulierung: „Bereitgestellt von Fachperson [Kürzel] ([Organisation]) am TT.MM.JJJJ“, z. B. „Fachperson sts (Lebenshilfe Tirol/argeSODiT)“. Nur Kürzel, keine vollen Namen (Kürzel-Zuordnung unter „Wissensstand von Fachpersonen“).
- Öffentliche Dokumente ohne eigene Web-Ablage (seit 11.12.2026; z. B. Positionspapiere der argeSODiT, deren Verteilung Stefan freigibt): zusätzlich zum Markdown-Quelltext das Original als PDF im selben Ordner ablegen, gleicher Dateiname mit Endung `.pdf` (z. B. `fachpositionen/positionspapier-fachpflege-argesodit.pdf`). Namen bleiben im Quelltext. In references/quellen.md als „Original (PDF)“ verlinken: `https://github.com/sts-ibk/skill_behindertenhilfe_tirol/blob/main/quellen/…pdf`. Neue Fassung: PDF und Markdown ersetzen (Dateinamen bleiben). Wird das Dokument später im Web veröffentlicht, zusätzlich dorthin verlinken.
- Gesetzesauszüge (nur einzelne Paragraphen, z. B. GuKG, ÄrzteG): nur die für den Skill relevanten Bestimmungen; im Dokumentkopf Auszug, Fassung je Paragraph und RIS-Link. Erzeugt aus den RIS-OGD-HTML-Dateien (Textblock ohne Vorleseteile `sr-only`), danach Vollständigkeitsprüfung (alle Wörter des RIS-Texts im Quelltext).
- Dateinamen klein, ohne Umlaute und Leerzeichen, ohne Fassungsangabe (z. B. `leistungs-vo-anlage-09-tagesstruktur.md`); Fassung und Abrufdatum stehen im Dokumentkopf. So bleiben die Links stabil.
- Neue Fassung: Inhalt derselben Datei ersetzen, nie eine neue Datei anlegen. Frühere Fassungen bleiben in der Git-Historie abrufbar; kein Archivordner nötig.
- Erste Zeile jeder Datei: Hinweis „Quelltext zum Skill … · aus Word umgewandelt am … · Maßgeblich ist die Originalquelle“.
- Umwandlung aus Word mit pandoc (`-t gfm`, Bilder entfernen); verschachtelte Tabellen bleiben HTML-Tabellen. Nach der Umwandlung Tabellen (v. a. Beträge) stichprobenartig gegen das Original prüfen.
- Links im Skill zeigen auf `https://raw.githubusercontent.com/sts-ibk/skill_behindertenhilfe_tirol/main/quellen/…`.

## Bearbeitungsstatus
✔ = eingearbeitet · ◐ = teilweise · ✖ = noch nicht eingearbeitet. In Klammer: Quelltext in `quellen/` und Fundstelle im Skill. Fassungen und Links → references/quellen.md.

### Staatsvertrag und Auslegung durch den UN-Ausschuss
- ✔ UN-BRK, Auszug Art. 3, 19 (Quelltext: gesetz/un-brk-auszug.md, aus dem RIS am 12.12.2026, Vollständigkeitsprüfung ok; neue Datei references/un-brk.md, SKILL.md, glossar.md, quellen.md, bep.md). Fassung BGBl. III Nr. 105/2016 (korrigierte Übersetzung); quellen.md nannte vorher nur BGBl. III Nr. 155/2008. Anlass: neues Thema UN-BRK/Deinstitutionalisierung (Auftrag sts, 12.12.2026). Umfang laut Entscheidung sts: Art. 3 und 19; weitere Artikel (5, 12, 14) nur erwähnt
- ✔ Allgemeine Bemerkung Nr. 5 (CRPD/C/GC/5): Quelltext un-ausschuss/allgemeine-bemerkung-5.md (nichtamtliche deutsche Fassung, PDF vom Deutschen Institut für Menschenrechte, aus PDF am 12.12.2026; Fußnoten 1–9 ans Ende, Wortabgleich ok). Herkunft: PDF bereitgestellt von Fachperson sts (Lebenshilfe Tirol/argeSODiT) am 12.12.2026. Absatzangaben in un-brk.md und glossar.md am Wortlaut geprüft und ergänzt (Abs. 16, 17, 20, 21, 36, 38, 39, 42–45, 49, 51, 57, 58, 67, 89, 91, 92). Entscheidung sts 12.12.2026 (Variante 1): deutsche Fassungen als Quelltext, englisches Original verlinkt
- ◐ Leitlinien zur Deinstitutionalisierung (CRPD/C/5): in un-brk.md und glossar.md eingearbeitet ✔; Quelltext ✖. Hochgeladen wurde am 12.12.2026 nur die Zusammenfassung „Information Nr. 47“ des Deutschen Instituts für Menschenrechte (Oktober 2023, CC BY-NC-ND 4.0) – nur verlinkt, nicht abgelegt. Sie bestätigt Ziff. 9, 13, 19, 21, 30, 32, 34 und die Merkmalsliste (laut BEP Ziff. 14). Offen: deutsche Übersetzung CRPD-C-5 (DIMR, 24 Seiten) hochladen → Quelltext un-ausschuss/leitlinien-deinstitutionalisierung.md, Ziff. 6–8, 15–17, 77 am Wortlaut prüfen
- ◐ Abschließende Bemerkungen Staatenprüfung Österreich 2023 (CRPD/C/AUT/CO/2-3): Ziff. 7, 8, 47, 48 kurz in un-brk.md (Entscheidung sts 12.12.2026); kein Quelltext (un.org gesperrt); Ziffern am Original prüfen. Wortlaut von Ziff. 7, 8 und 47, 48 auch im SELMA-Quelltext (Kap. 5.1) zitiert
- Leitlinie sts 12.12.2026: UN-BRK ist Vorgabe und Herausforderung – Spannungsfeld zwischen UN-Ausschuss und TTHG offen und getrennt darstellen (Tabelle in un-brk.md)

### Gesetz
- ✔ TTHG (Quelltext: gesetz/tthg.md; alle Skill-Dateien)
- ✔ Meldegesetz 1991, nur § 1 (Quelltext: gesetz/meldegesetz.md, aus dem RIS am 30.11.2026; quellen.md, Stand-Zeile SKILL.md). Glossar „Hauptwohnsitz, dauernder Aufenthalt“ ✔ (09.12.2026: § 1 Abs. 7, 8 MeldeG, § 4 Abs. 1 lit. c, § 26 Abs. 5, § 28 Abs. 3 TTHG, EB, Praxiswissen sts inkl. Kurzzeitunterbringung). Bezug zu §§ 34, 35 TTHG und häuslichem Umfeld (§ 3 lit. d) geprüft, bewusst nicht aufgenommen (09.12.2026). Hauptwohnsitz-Regeln der Richtlinien (Sucht, sozialpädiatrische Versorgung, Förderung) mit deren Einarbeitung

- ✔ GuKG, Auszug §§ 3a, 3c, 5, 14, 15, 83, 83a (Quelltext: gesetz/gukg-auszug.md, aus dem RIS am 11.12.2026; pflege.md, glossar.md, qualifikationen.md, quellen.md). Anlass: Positionspapier Fachpflege
- ✔ ÄrzteG 1998, Auszug §§ 3, 49 Abs. 3, 50a, 50b (Quelltext: gesetz/aerzteg-auszug.md, aus dem RIS am 11.12.2026; pflege.md, quellen.md)
- ✔ FLAG, Auszug §§ 2, 6, 8, 10, 12a, 14 (Quelltext: gesetz/flag-auszug.md, aus dem RIS am 11.12.2026; einkommen.md, glossar.md, quellen.md). Anlass: Thema Einkommen
- ✔ ASVG, Auszug § 8 Abs. 1 Z 3 lit. m, §§ 123, 252, 255, 273 (Quelltext: gesetz/asvg-auszug.md, aus dem RIS am 11.12.2026, §§ 255, 273 ergänzt am 11.12.2026; § 123 im Wortlaut geprüft, ergänzt: Erwerbslosigkeit 24 Monate, keine eigene Krankenversicherung; § 255 Abs. 7 eingebrachte Invalidität; § 8 nur als Auszug mit […]; einkommen.md, glossar.md, quellen.md)
- ✔ ABGB, Auszug § 231 (Quelltext: gesetz/abgb-auszug.md, aus dem RIS am 11.12.2026; einkommen.md). Unterhaltsdetails bewusst nicht aufgenommen (Entscheidung Stefan, 11.12.2026)
- ✔ TMSG, Auszug §§ 2, 5a–5e, 15–18, 23 (Quelltext: gesetz/tmsg-auszug.md, aus dem RIS am 11.12.2026, § 16 ergänzt am 11.12.2026; einkommen.md, glossar.md, quellen.md, SKILL.md)
- ◐ Reform Sozialhilfe-Grundsatzgesetz 2026 (RV 734 d. B. XXVIII. GP, NR-Beschluss 10.12.2026, von Stefan geprüft): Eckpunkte nach RV-Text (§ 5a, § 6a Abs. 2 Z 5/7, Abs. 3, § 7 Abs. 4, § 5 Abs. 3 Z 5) und laut Berichterstattung in einkommen.md (11.12.2026); Abänderungsantrag Sozialausschuss 02.12.2026 nicht gelesen; nach Kundmachung Text im BGBl. prüfen und einarbeiten; nach Umsetzung im TMSG Auszug und einkommen.md aktualisieren
- ✔ AlVG, Auszug § 7 Abs. 1, 2, 4, § 8, § 81 Abs. 17 und AMSG, Auszug § 38a (Quelltexte: gesetz/alvg-auszug.md, gesetz/amsg-auszug.md, aus dem RIS am 11.12.2026; einkommen.md mit Tabellenzeile Arbeitsfähigkeit, Abschnitt „Arbeitsfähig bis 25“, Beratungshinweis Punkte 4–7, § 16 TMSG; glossar.md; quellen.md; SKILL.md). FAQ AF25 (Stand Feber 2026) und AMS-Meldung Arbeitsübereinkommen Tirol nur als Webquellen. Entscheidungen Stefan 11.12.2026: Subsidiarität (§ 2 Abs. 2 TTHG) und keine feste Antragsreihenfolge beide nennen; kein zusätzlicher Pflichtpunkt in SKILL.md. Taschengeld vs. Lohn: siehe Wissensstand 11.12.2026
- ✖ Tiroler Sozialbetreuungsberufegesetz (TSBBG) und Art.-15a-Vereinbarung Sozialbetreuungsberufe: bewusst nur Verweis in quellen.md (Entscheidung Stefan, 11.12.2026)

### Verordnungen
- ✔ Tarif- und Abrechnungs-Verordnung samt Anlage Tarife (Quelltext: verordnungen/tarif-vo.md, verordnungen/tarife.md; finanzierung.md, leistungskatalog.md). VBl. Tirol Nr. 62/2025 ändert nur § 5 (in Kraft 06.06.2025, im Quelltext enthalten); Anlage Tarife zuletzt VBl. Tirol Nr. 92/2024 = Stand verordnungen/tarife.md
- ✔ Kostenbeitrags-Verordnung (Quelltext: verordnungen/kostenbeitrags-vo.md; finanzierung.md)
- ◐ TTHG-Leistungs-Verordnung: Stammtext ✔ (Quelltext: verordnungen/leistungs-vo.md; lb-eckdaten.md, quellen.md) · Anlagen 1–5, 7–21 ✔ (lb-eckdaten.md, lb-mustertext.md) · Anlage 6 ✖ (Quelltext vorhanden: verordnungen/leistungs-vo-anlage-06-eltern-kind-gruppe.md)
- ✖ Erläuterungen zur Änderung der Tarif- und Abrechnungs-Verordnung (kein Quelltext; Original beim Land, Link in quellen.md seit 09.12.2026)
- ✖ Arbeitsplatzzuschuss-Verordnung, Aufwertungszahl-Verordnung 2026, Schlichtungsstelle-Verordnung (nicht vorhanden)
- ✔ Verordnung nach § 15 Abs. 2 TMSG (nicht anrechenbare Leistungen), LGBl. Nr. 21/2025 i. d. F. LGBl. Nr. 44/2026, §§ 1–6 (Quelltext: verordnungen/tmsg-vo-nicht-anrechenbare-leistungen.md, aus dem RIS am 11.12.2026; einkommen.md)
- ✖ Erläuterungen zur TMSG-Novelle LGBl. Nr. 38/2026 (nicht gefunden; Frage: Zuschlag § 5d beim stationären Satz § 5b Abs. 2)
- ✖ Heimaufenthaltsgesetz (HeimAufG, Bundesrecht; fbM, Meldepflicht) – nicht vorhanden, in quellen.md als fehlend vermerkt (08.12.2026)

### Richtlinien
- ◐ TTHG-Leistungs-Richtlinie: Stammtext ✖ (kein Quelltext; Original beim Land, Link in quellen.md seit 09.12.2026) · Anlagen 3, 4, 11 ✔ (lb-eckdaten.md, lb-mustertext.md) · Anlagen 1, 2, 5–10 ✖ (Quelltexte vorhanden) · Anlage 11 = Anlage 21 zur VO, daher nicht gesondert in quellen/
- ✔ Kostenbeitrags-Richtlinie (Quelltext: richtlinien/rl-kostenbeitrag.md; finanzierung.md)
- ✔ Förder-Richtlinie (sonstige Zuschüsse nach § 20 TTHG, Fassung 10.07.2018; Quelltext: richtlinien/rl-foerderung.md): Verfahren (§§ 2, 15–17) eingearbeitet am 14.12.2026 (Anlass: Antragsformular Förderung, Rollenregel Leistung vs. Förderung); Systematik §§ 1–14, 18–19 eingearbeitet am 14.12.2026 (antragstellung.md neue Abschnitte „Voraussetzungen, Berechnung, Grenzen“ und „Vorrang anderer Kostenträgerinnen“, schnittstellen.md neuer Abschnitt Hilfsmittel, glossar.md Subsidiarität, quellen.md, SKILL.md). Anlass: Frage zum Elektrorollstuhl, Vorgabe Stefan 14.12.2026: allgemein als Systemwissen, nicht fallbezogen; Höchstbeträge nicht im Skill, nur Verweis auf den Quelltext (Beträge ändern sich, § 20 Abs. 3). Hinweis: Abs.-/lit.-Nummerierung im Quelltext durch die Umwandlung teils verloren (fortlaufende Ziffern) → im Skill überwiegend nur §-genau zitiert; bei Bedarf am Original prüfen
- ✖ Quelltext vorhanden: Sozialpädiatrische Versorgungs-Richtlinie · Persönliches Budget-Richtlinie · Sucht-Richtlinie
- ✔ Richtlinie Förderung der Kurzzeitpflege und Kurzzeitbetreuung (Quelltext: richtlinien/rl-kurzzeit.md; finanzierung.md, glossar.md)
- ✖ kein Quelltext (Original beim Land, Link in quellen.md seit 09.12.2026): Schulassistenz-Richtlinie · Therapien-Richtlinie (offen, ob noch eigenständig; Ergotherapie, Logopädie, Physiotherapie liegen als Anlagen 8–10 zur TTHG-Leistungs-Richtlinie vor; Therapien für Kinder und Jugendliche in Zentren auch über die Sozialpädiatrische Versorgungs-Richtlinie) · Begleitmaterial Persönliches Budget (Flyer, Infoheft, Leicht Lesen)

### Gesetzesmaterialien
- ✔ Erläuternde Bemerkungen zum TTHG, Stammfassung 2018 (Quelltext: gesetz/tthg-erlaeuternde-bemerkungen.md; skill.md, glossar.md, finanzierung.md, leistungskatalog.md). OCR-Scan: „§“ fehlt oder erscheint als „S“, „1“ teils als „I“ oder „l“ → Zitate am Original prüfen
- ✖ Erläuterungen zu späteren TTHG-Novellen (nicht vorhanden)

### Fachpositionen einzelner Dienstleisterinnen (fachpositionen/)
- ✔ SELMA – Modell- und Positionspapier der Lebenshilfe Tirol, März 2024 (Quelltext: fachpositionen/selma-lebenshilfe-tirol.md, aus PDF am 12.12.2026 mit pdftotext und Nachbearbeitung: Kopf-/Fußzeilen entfernt, Tabelle S. 33 nach PDF-Ansicht neu gesetzt, Abbildungen S. 45 und 58 als Text, Literaturverzeichnis neu gesetzt; Absatzgrenzen innerhalb einer Seite gehen teils verloren; Wortabgleich ok bis auf Trennfragmente). Öffentlich im Web (selma.at), daher kein PDF im Repo. Herkunft: PDF bereitgestellt von Fachperson sts (Lebenshilfe Tirol/argeSODiT) am 12.12.2026. Allgemeine Bemerkung Nr. 5 wird im Papier nicht zitiert (Leitlinien und Staatenprüfung schon). Eingearbeitet: un-brk.md (Abschnitt Fachposition, Spannungsfeld), glossar.md (Persönliches Team), SKILL.md (Einordnung Fachpositionen einzelner Dienstleisterinnen)
- Im Papier zitierte Quellen (Tiroler Aktionsplan 2022, Handreichung Monitoringausschuss 2021, Studie Flieger 2023): nur in quellen.md unter „Nicht im Skill berücksichtigt“

### Vereinbarungen mit der Abteilung
- ✔ Protokoll Besprechung Betriebsbewilligungen Abteilung – argeSODiT, 20.03.2026 (Quelltext: vereinbarungen/protokoll-betriebsbewilligung-2026-03-20.md, aus PDF am 04.12.2026, Namen entfernt; betriebsbewilligung.md, finanzierung.md, glossar.md, SKILL.md). PDF nicht im Repo (nicht veröffentlicht). Offene Punkte laut Protokoll: Formulierung „planmäßig“ bei der Auflage zu unqualifiziertem Personal; Datenauswertung der Lebenshilfe Tirol zu Aufnahme-/Beendigungsanzeigen – bei Ergebnis nachtragen.

### Positionspapiere (fachpositionen/)
- ◐ ASVG-Auszug um § 151 (medizinische Hauskrankenpflege) ergänzt 14.12.2026 (schnittstellen.md, glossar.md)
- ✔ ASVG-Auszug um §§ 137, 154 (Heilbehelfe, Hilfsmittel der Krankenversicherung) ergänzt 14.12.2026, aus dem RIS über den Connector (Wortlaut vollständig übernommen; antragstellung.md, schnittstellen.md, quellen.md, SKILL.md). Auftrag Stefan 14.12.2026. Satzungen/Krankenordnungen der Krankenversicherungsträger bewusst nicht aufgenommen
- ◐ Richtlinien der Abteilung Pflege (Mobile Pflege und Betreuung, beschlossen 01.04.2025; Tagespflege, Fassung 08.03.2024): Webquellen ohne Quelltext (Download in die Arbeitsumgebung gesperrt), Inhalt aus Webabruf 14.12.2026 in schnittstellen.md
- ✔ Erhebung des Unterstützungsbedarfs Mobile Begleitung (Formular des Landes, nicht veröffentlicht; Quelltext: formulare/ub-erhebung-mobe.md, aus Word am 14.12.2026, nur Struktur ohne Platzhalter; bereitgestellt von Fachperson sts (Lebenshilfe Tirol/argeSODiT) am 14.12.2026; pflege.md „Mobile Leistungen“)
- ✔ Antrag auf Gewährung einer Förderung (Kfz, bauliche Adaptierung, Hilfsmittel), Formular des Landes, öffentlich auf der Formularseite, Stand Oktober 2026 (Quelltext: formulare/antrag-foerderung-adaptierungen-hilfsmittel.md, aus Word am 14.12.2026, nur Struktur, Erklärungen im Wortlaut; kein PDF im Repo, Original verlinkt; antragstellung.md, quellen.md, SKILL.md). Herkunft: Word bereitgestellt von Fachperson sts (Lebenshilfe Tirol/argeSODiT) am 14.12.2026, identisch mit dem Download des Landes. Frage „Wer entscheidet?“ geklärt über § 15 Abs. 1 Förder-Richtlinie i. V. m. § 26 Abs. 2 TTHG (Bezirksverwaltungsbehörde als Förderstelle). Formularseite des Fachbereichs (alle Formulare) in quellen.md als Website geführt, Abruf 14.12.2026 (Auftrag Stefan: als Quelle merken)
- ✔ Positionspapier argeSODiT „Versorgung und Fachpflege in der Behindertenhilfe Tirol“, V 3.0, 07.12.2023 (Quelltext: fachpositionen/positionspapier-fachpflege-argesodit.md, aus Word am 11.12.2026, mit Namen; neue Datei references/pflege.md, SKILL.md, glossar.md, qualifikationen.md, quellen.md). Öffentlich (Freigabe sts 11.12.2026), im Web nicht abgelegt (Suche 11.12.2026: argesodit.at/positionen, tirol.gv.at). V 3.0 dem Land zur Kenntnis gebracht, keine formelle Rückmeldung. Vorgaben sts: Abgrenzung nur Pflege im Rahmen der Behindertenhilfe; Tätigkeitslisten nur im Quelltext, bei Bezug Hinweis „Orientierung, ersetzt nicht die Beurteilung im Einzelfall“; Zitate mit den §§ des Papiers plus Hinweis auf geänderte Rechtslage (GuKG-Novelle BGBl. I Nr. 109/2024). PDF ✔ (fachpositionen/positionspapier-fachpflege-argesodit.pdf, 26 Seiten). Herkunft: Word und PDF bereitgestellt von Fachperson sts (Lebenshilfe Tirol/argeSODiT) am 11.12.2026. Markdown aus Word, mit PDF abgeglichen: Kapitelnummern 4., 5., 5.1 aus dem PDF ergänzt
- Im Papier zitierte Ministeriumsschreiben (BMG 2009–BMSGPK 2020) und Arbeitshilfe Pflegedokumentation 2017: werden nicht beschafft; es reichen die Zitate im Positionspapier (Entscheidung sts, 11.12.2026); in quellen.md als nicht berücksichtigt vermerkt

### Planungsdokumente
- ✔ BEP Behindertenhilfe 2027–2031 (Quelltext: plaene/bep-behindertenhilfe-2027-2031.md; bep.md). Offizielle, vom Land versandte Fassung; Stand 09.12.2026 noch nicht im Web → Original-Link in quellen.md nachtragen, sobald veröffentlicht
- ✔ BEP psychosoziale Versorgung 2025–2035 (Quelltext: plaene/bep-psychosozial-2025-2035.md; bep-psychosozial.md)

### Qualifikationen
- ✔ Ausbildungs-/Qualifikationsmatrix, Entwurf 27.11.2026 (Version 0.1, für AG Qualität, nicht beschlossen) (Quelltext: qualifikationen/qualifikationsmatrix.md; qualifikationen.md, glossar.md). Erzeugt aus der normalisierten Excel-Fassung (Blätter Matrix_Zuordnung, Ausbildungen, Vorgaengerausb., abgelehnte Ausb., Fussnoten, Gruppen, Leistungen) mit `pflege/matrix2md.py`; einleitende Anmerkungen und Tabelle „Nicht mehr anerkannte Ausbildungen“ aus der Word-Fassung (nicht in Excel). Nicht übernommen: Versionen, Matrix (Kreuztabelle, Kontrolle: 381 Zellen = 381 Einträge), Matrix_Historie, KI-Protokoll, Prüfungen, Hilf_Fussnoten, Bearbeiternamen. Excel und Word nicht im Repo.
- Künftig: Word-Fassung von der Seite der Abteilung; bei neuer Fassung Word-Strukturprüfung (W1–W7 laut Kapitel „Datenpflege und -integrität“ der Word-Datei), Quelltext neu erzeugen, Abweichungen zur Vorversion melden. Pflege der Excel weiterhin in Excel (KI-Protokoll, Office.js), nicht hier.

### Dienstleisterinnen und Leistungsangebot
- ✔ Liste sts (Lebenshilfe Tirol, argeSODiT) 2026, Excel mit Blättern „Dienstleister“ und „Leistungen_Dienstleister“ (nicht im Repo; dienstleisterinnen.md, leistungsangebot.md). Erzeugt mit `pflege/dienstleisterinnen2md.py` (Aufruf: Excel-Pfad, Stand). Doppelte Rechtsträgerinnen zusammengeführt (gleiche Kurzbezeichnung und Mail-Domain: AufBauWerk, pro mente, PSP); Codes der Quelle auf Leistungscodes laut leistungskatalog.md abgebildet, Abweichungen in Klammer; Dolmetschleistungen ohne Code → BGD. Lücken der Quelle (u. a. BWH/BWHI, BKEK/BKEL ohne Dienstleisterin) nicht ergänzt.
- ✔ Manuelle Ergänzungen in leistungsangebot.md (08.12.2026, nicht im Skript): PABI/PATH getrennt (PATH: aurea; PABI: pro mente, PSP, start pro mente), PWG und PWGG: pro mente, PSP (BEP psychosoziale Versorgung, Kap. 6.5.3); PWGI ohne Dienstleisterin. **Bei Neuerzeugung mit `dienstleisterinnen2md.py` werden diese Ergänzungen überschrieben → danach wieder nachtragen.**

### Trägerspezifische Bezeichnungen
- ✔ Lebenshilfe Tirol, interne Dienstleistungsliste, Stand 19.11.2026 (interne Liste, nicht in quellen/; traegerbezeichnungen.md)

### Websites
- ✔ argeSODiT (argesodit.at, abgerufen 08.12.2026; Statuten-PDF für Abrufe gesperrt; Langform von sts), Nutzer:innen-Vertretung Tirol (tirol.gv.at), ArGe ANiT (argeanit.ev.at), VertretungsNetz (vertretungsnetz.at; Bewohnervertretung und Erwachsenenschutzverein getrennt), Volksanwaltschaft Kommission 1/OPCAT (volksanwaltschaft.gv.at) → glossar.md, Abschnitt Organisation; nur Kurzinfo
- ✔ AMB – Angehörige von Menschen mit Behinderungen (amb.ev.at, abgerufen 09.12.2026; Hinweis auf AMB von sts) → glossar.md, Abschnitt Organisation; nur Kurzinfo. Offen: Verhältnis AMB – ArGe ANiT (Mitgliedschaft) bestätigen lassen; argeanit.ev.at war am 09.12.2026 nicht abrufbar
- ✔ TIPSI und HPE Tirol (Hinweis auf TIPSI von sts, 12.12.2026; tipsi.at abgerufen 12.12.2026, Unterseite „Über uns“ nicht abrufbar; Beschreibung beider im BEP psychosoziale Versorgung, Kap. Angebote; Presseaussendung Land Tirol zur Trialogischen Beratung) → glossar.md, Abschnitt Organisation; nur Kurzinfo. Rechtsform und Sitz von TIPSI offen
- ✔ Tiroler Monitoringausschuss (Hinweis sts, 12.12.2026: wichtige Institution, Website mit vielen rechtlichen Stellungnahmen) → glossar.md, quellen.md; Rechtsgrundlage §§ 79, 80 TGADG aus dem RIS (nur Metadaten/Wortlaut gelesen, kein Quelltext). Veröffentlichungsseite für Abrufe gesperrt (robots); Stellungnahmen nicht ausgewertet – bei Bedarf einzelne Stellungnahmen als Quelle aufnehmen
- ✔ Öffentliche Sitzungen des Monitoringausschusses 2017 (Wohnen) und 2023 (UN-Leitlinien) nur verlinkt (Entscheidung sts, 12.12.2026); Wissensstand sts: Monitoringausschuss hat Deinstitutionalisierung nach Tirol gebracht → un-brk.md, quellen.md

### Erhebungen
- ◐ BIB-Erhebung argeSODiT (LB-Gruppe, Frühjahr 2025, Datenstand 2024; Excel, nicht in quellen/): Angabe BIB zu BVW ✔ (leistungskatalog.md, lb-eckdaten.md, quellen.md) · Gesamtauswertung ✖

## Wissensstand von Fachpersonen
- Standardformulierung für Angaben von Fachpersonen ohne schriftliche Quelle: „(Wissensstand [Organisation] ([Kürzel]), [Datum])“, z. B. „(Wissensstand LHT (sts), 20.11.2026)“. Kennzeichnung je Aussage; Angaben aus Normen nicht vermischen.
- Im Skill keine vollen Namen, nur Organisation und Kürzel. Kürzel-Zuordnung nur hier: sts – Lebenshilfe Tirol/argeSODiT.
- Neue Angaben in references/quellen.md unter „Wissensstand von Fachpersonen“ eintragen.
- ✔ Wissensstand LHT (sts), 20.11.2026: Erprobung (Schnuppern) und Kurzzeitunterbringung (glossar.md, finanzierung.md)
- ✔ Wissensstand LHT (sts), 04.12.2026: Organisation Abteilung/Fachbereich Behindertenhilfe mit Links, Rollen Sachbearbeiterinnen/Sozialarbeiterinnen der BVB, Zuständigkeit Betriebsbewilligung, argeSODiT (glossar.md Abschnitt Organisation, betriebsbewilligung.md)
- ✔ Wissensstand LHT (sts), 08.12.2026: PABI/PATH = zwei Tarife derselben Leistung mit verschiedener Zielgruppe (PATH ab 15 Jahren mit Autismus), getrennte Einrichtungen; PABI = Psychiatrie, Arbeit, Beschäftigungsinitiativen; Zielgruppensatz Anlage 11 (erster Teil PABI, zweiter Teil PATH); Zuordnung der Dienstleisterinnen laut BEP psychosoziale Versorgung bestätigt (leistungskatalog.md Fn. 5, finanzierung.md Fn. 2, leistungsangebot.md, bep-psychosozial.md)
- ✔ Wissensstand LHT (sts), 08.12.2026: PN = Psychiatrische Nachsorge (leistungskatalog.md Legende); MOHI bietet PN seit der Zeit nach 2023 an, genauer Beginn öffentlich nicht dokumentiert (leistungsangebot.md, bep-psychosozial.md); BEP-Angaben zu PN bestätigt: TAFIE (Projekt IST) und Chwatal (Einpersonenunternehmen, Autismus) in leistungsangebot.md und dienstleisterinnen.md ergänzt
- ✔ Wissensstand LHT (sts), 11.12.2026: Einkommen – Familienbeihilfe in der Praxis, 21-Jahres-Grenze, Beratungshinweis Übergang mit 18 (Pflichtpunkt, auch in SKILL.md), ÖGK informiert vor 18, Waisenpension bei Mitversicherung, Behörde legt Unterhaltshöhe fest, stationärer Satz ohne Zuschlag, Gründe für Nichtinanspruchnahme, SH-GG-Reform (einkommen.md, finanzierung.md)
- ✔ Wissensstand LHT (sts), 11.12.2026: Tagesstruktur = Taschengeld (geltende Rechtslage), politische Bestrebungen v. a. Lebenshilfe Österreich „Gehalt statt Taschengeld“ (Forderungspapier März 2026 nur verlinkt; einkommen.md, quellen.md). Später: WU-Studie „Lohn statt Taschengeld“ (NPO-Kompetenzzentrum 2023, Endbericht https://www.wu.ac.at/fileadmin/wu/d/cc/npocompetence/Studie_Lohn_statt_Taschengeld.pdf), Ministerratsvortrag 91/9 (2024), Forderungspapier inhaltlich
- ✔ Wissensstand LHT (sts), 11.12.2026: Nationalratsbeschluss SH-GG-Novelle am 10.12.2026 (einkommen.md, quellen.md, SKILL.md Grenzen)
- ✔ Diskussion 11.12.2026 (sts): Mindestsicherung ist Einkommen nach § 3 lit. i Z 2 TTHG laut EB; Kostenbeitrag aus Einkommen (80 % bei stationärem Wohnen ohne Existenzminimum); Auslegungsfrage § 23 Abs. 2/3 bei getrenntem Haushalt (§ 3 lit. i Z 3) mit Fallbeispielen; Eintrag „TTHG-Kostenbeitrag aus Unterhalt bleibt“ zur offenen Frage umformuliert; EB-Ungenauigkeit zu Z 3 (finanzierung.md, einkommen.md, quellen.md). Offen: Praxis der BVB zur Auslegungsfrage erheben
- ✔ Wissensstand LHT (sts), 11.12.2026: Praxisbegriffe Wohnhaus (Verbund von Wohnungen mit Assistenzeinheit, Nachtbereitschaft, Rufsystem), Werkstätte/Werkstatt (glossar.md, Unterpunkt zu Einrichtung)
- ✔ Wissensstand LHT (sts), 11.12.2026: Mindestsicherung zum stationären Satz nach SH-GG-Reform – TTHG-Kostenbeitrag aus Unterhalt bleibt, da Unterhaltsanspruch ohne gemeinsamen Haushalt Einkommen ist (§ 3 lit. i Z 3 TTHG); offen: Mindestsicherung als Einkommen nach TTHG, Minderung des Unterhalts (einkommen.md)
- ✔ Wissensstand LHT (sts), 10.12.2026: Antragstellung (Einbringung, Stellungnahme der Dienstleisterin, Bindung an Dienstleisterin, Zustellung, Bescheid/Genehmigung, Leistungsbeginn vor Genehmigung, Schnupperscheck, Ablauf Kurzzeitunterbringung, Einbringung oft durch Dienstleisterin, Hinweis Rechtsschutz) → neue Datei references/antragstellung.md, glossar.md, finanzierung.md (Querverweis), SKILL.md (Referenzliste; Zitat Antragstellerin auf § 27 Abs. 1 korrigiert), quellen.md (inkl. Formularseite Land Tirol)

- ✔ Wissensstand LHT (sts), 12.12.2026: Entschließung 83/24 von allen Landtagsparteien mitgetragen; Wortlaut aus dem BEP Behindertenhilfe reicht als Quelle (Entscheidung sts, amtliche Fundstelle im Landtagsportal nicht nötig) → un-brk.md, quellen.md

## Aktualisierung der RIS-Quellen

Teil der Pflege. Betrifft nur Rechtsvorschriften im RIS (TTHG und Verordnungen, nur Paragraphen). Bei Verordnungen kann die Änderung auch im Boten für Tirol bzw. Verordnungsblatt (VBl. Tirol) statt im LGBl. kundgemacht sein. Anlagen zur TTHG-Leistungs-Verordnung, Richtlinien und BEP sind im RIS nicht als Text verfügbar und werden manuell gepflegt (erst nach Aufforderung); für die Anlagen zur Verordnung gibt es einen Fassungsabgleich (siehe unten).

### Auslöser
- Wöchentlich als geplante Aufgabe „RIS-Prüfung Skill Behindertenhilfe Tirol“ (montags 06:47, Push-Benachrichtigung; eingerichtet 20.11.2026; ändert keine Skill-Dateien)
- Auf Aufforderung, z. B. „Prüfe die RIS-Quellen“

### Ablauf
1. Prüfen (nur Metadaten): Je Quelle über den RIS-Connector die Angabe „zuletzt geändert durch LGBl. Nr. …“ abfragen und mit der Spalte „Zuletzt geändert durch“ unten vergleichen. Kein Textvergleich.
2. Keine Änderung: Nur „Zuletzt geprüft“ unten aktualisieren.
3. Änderung: Inkrafttretensdatum der Novelle feststellen. Alle Paragraphen der Quelle als RTF über ogd.ris.bka.gv.at herunterladen (Dokumentnummern über den Connector, Suche mit law_id), zu einer Word-Datei zusammenführen. Den Quelltext in `quellen/` (Spalte „Quelltext“ unten) vollständig durch die neue Fassung ersetzen, Dokumentkopf (Fassung, Abrufdatum) anpassen und committen. Dateiname bleibt gleich; die bisherige Fassung bleibt in der Git-Historie. Rückfall ohne Domain-Freigabe: Wortlaut über den Connector abrufen.
4. Dokumentkopf mit maßgeblicher Fassung: „Fassung: zuletzt geändert durch LGBl. Nr. [Nr]/[Jahr] · abgerufen am TT.MM.JJJJ“.
Werkzeug: Skript `pflege/build_docx.py` baut aus den RIS-HTML-Dateien eine Word-Datei (inkl. Betragsaufzählungen und Tabellen), die dann mit pandoc in Markdown umgewandelt wird. Anlagen-Dokumente ohne Text nicht mit einlesen. Danach immer Vollständigkeit prüfen: alle Wörter der RIS-Texte müssen im Quelltext vorkommen (Lehre aus 20.11.2026: Absätze ohne Absatznummer wurden anfangs übersehen).
5. Tabelle unten aktualisieren; Stefan benachrichtigen mit: Quelle, neue LGBl.-Nummer, Inkrafttreten, voraussichtlich betroffene Skill-Dateien.
6. Änderungen an Skill-Dateien erst nach Freigabe (Ablauf bei neuen Quellen).

### Voraussetzungen
- Schreibzugriff auf das GitHub-Repo sts-ibk/skill_behindertenhilfe_tirol (GitHub-Connector mit installierter Claude GitHub App)
- RIS-Connector „RIS Austria“: eigener Connector unter Anpassen → Konnektoren, URL https://ris-austria.caseyjhand.com/mcp (Drittangebot, kann ausfallen; keine offizielle Lösung)
- Einstellungen → Funktionen: Code-Ausführung und Dateierstellung aktiviert; erlaubte Domain ogd.ris.bka.gv.at (die RIS-Website www.ris.bka.gv.at ist für automatische Zugriffe gesperrt)
- Geplante Aufgabe: Jeder Lauf startet ohne Gedächtnis an frühere Chats, muss diese Datei lesen und braucht dieselben Connectoren und Funktionen
- Hinweis: Konsolidierte RIS-Texte sind informativ; verbindlich ist das Landesgesetzblatt

### RIS-Quellen
| Quelle | Gesetzesnummer | Zuletzt geändert durch | Quelltext | Zuletzt geprüft |
|---|---|---|---|---|
| TTHG | 20000709 | LGBl. Nr. 18/2026 | gesetz/tthg.md | 23.11.2026 |
| Meldegesetz 1991 (Bundesrecht, nur § 1; Angabe „zuletzt geändert“ des § 1 prüfen) | 10005799 | BGBl. I Nr. 173/2022 | gesetz/meldegesetz.md | 30.11.2026 |
| Tarif- und Abrechnungs-Verordnung (nur Paragraphen; Anlage 1 Tarife nicht im RIS) | 20000728 | VBl. Tirol Nr. 62/2025 | verordnungen/tarif-vo.md | 23.11.2026 |
| Kostenbeitrags-Verordnung | 20000730 | LGBl. Nr. 84/2018 (Stammfassung, bisher nicht geändert) | verordnungen/kostenbeitrags-vo.md | 23.11.2026 |
| TTHG-Leistungs-Verordnung (nur Paragraphen; Anlagen 1–21 nicht im RIS) | 20000963 | LGBl. Nr. 35/2026 | verordnungen/leistungs-vo.md | 23.11.2026 |
| GuKG (Bundesrecht; nur §§ 3a, 3c, 5, 14, 15, 83, 83a je Paragraph prüfen) | 10011026 | §§ 3a, 5, 15, 83, 83a: BGBl. I Nr. 109/2024; § 3c: BGBl. I Nr. 59/2018; § 14: BGBl. I Nr. 75/2016 | gesetz/gukg-auszug.md | 11.12.2026 |
| FLAG (Bundesrecht; nur §§ 2, 6, 8, 10, 12a, 14 je Paragraph prüfen; Beträge in § 8 jährlich) | 10008220 | § 2: BGBl. I Nr. 84/2026; §§ 6, 8: BGBl. I Nr. 25/2025; § 10: BGBl. I Nr. 50/2015; § 12a: BGBl. I Nr. 152/2002; § 14: BGBl. I Nr. 135/2022 | gesetz/flag-auszug.md | 11.12.2026 |
| ASVG (Bundesrecht; nur § 8 Abs. 1 Z 3 lit. m, §§ 123, 252, 255, 273 je Paragraph prüfen) | 10008147 | § 8: BGBl. I Nr. 14/2026; § 123: BGBl. I Nr. 105/2025; § 252: BGBl. I Nr. 106/2024; § 255: BGBl. I Nr. 162/2015; § 273: BGBl. I Nr. 122/2011 | gesetz/asvg-auszug.md | 11.12.2026 |
| ABGB (Bundesrecht; nur § 231) | 10001622 | BGBl. I Nr. 15/2013 | gesetz/abgb-auszug.md | 11.12.2026 |
| TMSG (nur §§ 2, 5a–5e, 15–18, 23 je Paragraph prüfen; SH-GG-Umsetzung beachten) | 20000455 | überwiegend LGBl. Nr. 38/2026; § 16: LGBl. Nr. 52/2017; § 17: LGBl. Nr. 16/2025; § 23: LGBl. Nr. 205/2021 | gesetz/tmsg-auszug.md | 11.12.2026 |
| Verordnung nach § 15 Abs. 2 TMSG | 20001009 | § 1: LGBl. Nr. 44/2026; §§ 2–6: Stammfassung LGBl. Nr. 21/2025 | verordnungen/tmsg-vo-nicht-anrechenbare-leistungen.md | 11.12.2026 |
| AlVG (Bundesrecht; nur §§ 7, 8, 81 [Abs. 17] je Paragraph prüfen) | 10008407 | § 7: BGBl. I Nr. 28/2020; § 8: BGBl. I Nr. 174/2023; § 81: BGBl. I Nr. 25/2025 | gesetz/alvg-auszug.md | 11.12.2026 |
| AMSG (Bundesrecht; nur § 38a) | 10008905 | BGBl. I Nr. 174/2023 | gesetz/amsg-auszug.md | 11.12.2026 |
| UN-BRK (Staatsvertrag; nur Art. 3, 19) | 20006062 | BGBl. III Nr. 105/2016 | gesetz/un-brk-auszug.md | 12.12.2026 |
| ÄrzteG 1998 (Bundesrecht; nur §§ 3, 49 [Abs. 3], 50a, 50b je Paragraph prüfen) | 10011138 | § 3: BGBl. I Nr. 21/2024; § 49: BGBl. I Nr. 65/2026; § 50a: BGBl. I Nr. 75/2016; § 50b: BGBl. I Nr. 108/2023 | gesetz/aerzteg-auszug.md | 11.12.2026 |

Weitere Verordnungen erst aufnehmen, wenn sie im Skill berücksichtigt sind.

Umwandlung der RIS-Paragraphen: `pflege/ris2md.py datei.html` (RIS-OGD-HTML eines Paragraphen → Markdown ohne Vorleseteile, mit Listenebenen; gibt JSON mit meta, md und raw für die Vollständigkeitsprüfung aus).

### Anlagen zur TTHG-Leistungs-Verordnung (Abgleich)

Die Anlagen werden von Stefan manuell von PDF in Word umgewandelt; Claude wandelt sie in Markdown um und legt sie in `quellen/verordnungen/` ab; ihr Text wird nicht automatisch ersetzt. Geprüft wird nur, ob jede hochgeladene Anlage zur geltenden Verordnung passt.

- Prüfmerkmal: Kopfzeile der Anlage (Word bzw. Quelltext) „Tir. LGBl. – Kundgemacht am … – Nr. …“ gegen die RIS-Metadaten der jeweiligen Anlage („zuletzt geändert durch LGBl. Nr. …“; im RIS ist jede Anlage ein eigenes Dokument ohne Text).
- Wöchentlich mitprüfen: Ändert sich die LGBl.-Nummer einer Anlage im RIS, Stefan melden, welche Anlagen neu umzuwandeln sind (Nummer, Titel, neue LGBl.-Nummer, Inkrafttreten). Keine Dateien ändern.
- Bei neu hochgeladenen Anlagen: Kopfzeile gegen RIS prüfen und Ergebnis melden; passt sie nicht, ist es eine alte Fassung.
- Anlagen zur TTHG-Leistungs-Richtlinie: nicht im RIS, kein automatischer Abgleich.

| Anlagen | RIS: zuletzt geändert durch | in Kraft seit | Kopfzeile Quelltexte | Zuletzt geprüft |
|---|---|---|---|---|
| 1–20 | LGBl. Nr. 32/2026 | 01.05.2026 | Nr. 32 (kundgemacht 30.04.2026) – alle passend | 23.11.2026 |
| 21 (Gewaltschutz) | LGBl. Nr. 35/2026 | 13.05.2026 | Nr. 35 (kundgemacht 12.05.2026) – passend | 23.11.2026 |

## Dateinamen von Vorlagen
Ziffern in Klammern am Ende von Word-Dateinamen (z. B. „(8).docx“) stammen von Mehrfach-Downloads und bezeichnen keine Version. Namen im Repo: siehe „Quelltexte“.

## Neue Dienstleisterin in traegerbezeichnungen.md ergänzen
Zeilen mit eigenem Kürzel in derselben Tabelle beim passenden Leistungscode einreihen; Kürzel und Quelle in der Legende von traegerbezeichnungen.md und in references/quellen.md eintragen; Status hier ergänzen; Stand-Datum aktualisieren.

## Nutzungsregeln im Skill
- Quellenbezug zuerst (SKILL.md, „Fragen beantworten“, seit 30.11.2026): Fragen nie vorab als allgemeine Rechtsfrage behandeln, immer zuerst im Skill und in den Quelltexten nachschlagen und den Bezug herstellen. Allgemein nur, wenn kein Bezug besteht – mit ausdrücklichem Hinweis darauf (ersetzt die frühere Rückfrage „Allgemeinwissen nur nach Rückfrage“). Derselbe Satz steht in den Projektanweisungen und in LIESMICH (pflege/readme_vorlage.md, „So verwenden“), damit er auch bei der Weitergabe mitgeht. Anlass: Praxisfrage zum Hauptwohnsitz in einer Wohneinrichtung wurde ohne Skill-Prüfung beantwortet, obwohl §§ 3, 4, 26, 31, 34, 35 TTHG einschlägig waren.

- Rolle der Fragenden (SKILL.md, eigener Abschnitt nach „Zielgruppe“, seit 14.12.2026; ersetzt „Wer fragt – und für wen“ vom 30.11.2026, dessen Inhalt – Weitergabekette, Adressatin, Antragsberechtigte nach §§ 27, 31 TTHG, Datenschutz – dort aufgegangen ist): Antworten rollen- und interessensbasiert, aber sachlich und nicht parteiisch. Acht Rollen laut Vorgabe Stefan 14.12.2026: Nutzerin bzw. Bezieherin von Leistung oder Förderung (eine Rolle), Erwachsenenvertreterin bzw. gesetzliche Vertretung, Angehörige ohne EV, Beratungsstelle, Dienstleisterin als Leistungserbringerin, Dienstleisterin bei Konzeptentwicklung, Bezirksverwaltungsbehörde, Abteilung IKJ im ATLR. Bei unklarer Rolle neutral antworten bzw. nachfragen. Zielgruppe in SKILL.md entsprechend erweitert (Grundlagen für Nutzerinnen, EV und Angehörige kurz erklären).

## Rückmeldungen
- Zweistufiges Verfahren im Skill (SKILL.md, Abschnitt „Rückmeldungen zum Skill“): KI äußert Vermutung und fragt (Ja/Nein/Später), bei Ja Mailvorschlag an tthg.skill@gmail.com, Betreff-Präfix „[Skill TTHG]“; Anwenderin sendet selbst; keine Frage nach Identität (Absender ersichtlich).
- Empfindlichkeit derzeit 6 (Skala 1–10, Start 30.11.2026); nach Rückmeldung von Stefan anpassen (Zahl und Beschreibung im Skill).
- Auswertung: Mails im Postfach tthg.skill@gmail.com (Filter „[Skill TTHG]“); Gmail-Connector verbunden; geplante Aufgabe „Rückmeldungen Skill TTHG – Wochenüberblick“ montags 07:13 (liest, fasst zusammen, Label „Skill TTHG/gelesen“, ändert nichts am Skill).

## Weitergabe
Releases: Jede Änderung in `zum_weitergeben/` löst die GitHub-Action `.github/workflows/release.yml` aus (Skript `pflege/release.sh`): neuer Stand → neues Release „beta-JJJJ-MM-TT“, gleicher Stand → Dateien im Release ersetzt (Download-Zähler dieser Dateien beginnt neu). Download-Links in LIESMICH zeigen auf `releases/latest/download/…`. Releases kann diese Claude-Umgebung nicht selbst anlegen, daher die Action.
Nutzungsstatistik: `pflege/statistik.sh` hängt wöchentlich Release-Downloads (Summe je Datei über alle Releases) und GitHub-Traffic (Aufrufe, Besucherinnen, Klone der letzten 14 Tage; GitHub speichert Traffic nur 14 Tage) an `pflege/statistik.csv` an; wöchentliche geplante Aufgabe „Nutzungsstatistik Skill TTHG“ noch einzurichten (sonst bei Bedarf hier im Projekt ausführen). Live-Ansicht: github.com/sts-ibk/skill_behindertenhilfe_tirol/graphs/traffic. Keine personenbezogenen Daten.
Aktualitätsprüfung: `zum_weitergeben/stand.txt` („Version · Stand“ aus der Stand-Zeile von SKILL.md, vom Skript erzeugt); der Skill vergleicht damit einmal pro Chat, sofern die KI Links öffnen kann. Stand-Zeile in SKILL.md daher bei jeder inhaltlichen Änderung aktualisieren. Versionskennzeichnung derzeit „Beta“ (seit 30.11.2026, geschlossener Test); steht in SKILL.md (Stand-Zeile) und pflege/readme_vorlage.md – bei Wechsel beide anpassen.
`zum_weitergeben/` enthält ein ZIP (SKILL.md, references/, quellen/ im Ordner fachsprache-behindertenhilfe-tirol/) und eine Gesamt-Markdown-Datei (SKILL.md und alle references/*.md; Quelltexte nur verlinkt), mit festen Dateinamen ohne Datum (verschickte Links bleiben gültig, Stand steht in den Dateien), dazu LIESMICH.md als Begleitinfo zum Verschicken (Vorlage: `pflege/readme_vorlage.md`). Erzeugen mit `pflege/build_weitergabe.sh` (aus dem Repo-Hauptordner); nach jeder Skill-Änderung neu erzeugen und mitcommitten.

## Original-Links
Seit 09.12.2026 führt references/quellen.md neben dem Quelltext-Link („Quelltext“, für die KI) möglichst auch das Original („Original“ beim Land Tirol bzw. „RIS“, für Menschen). Anlagen zur TTHG-Leistungs-Verordnung und zur TTHG-Leistungs-Richtlinie nur als Link auf die jeweilige Unterseite des Landes (hält die Gesamt-Markdown-Datei schlank). Hauptquelle: Seite „Gesetze, Verordnungen und Richtlinien“ (Behindertenhilfe) des Landes; BEP psychosoziale Versorgung auf der Seite „Psychosoziale Versorgung“. Download-Links des Landes ändern sich gelegentlich → bei neuen Fassungen mitprüfen.

## Schnittstellen zu anderen Systemen (Festlegung 14.12.2026)
Anlass (Hinweis sts, 14.12.2026): Leistungen nach dem TTHG sind von Leistungen anderer Systeme abzugrenzen; die Schnittstellen sind im Skill noch zu wenig ausgeleuchtet. Fünf Schnittstellen: Alter, Therapien, berufliche Integration, Gesundheitssystem (Pflege), Suchterkrankungen (ergänzt sts 14.12.2026).

### Umgang im Skill
- **Ein Prüfschema für alle Abgrenzungsfragen**, in dieser Reihenfolge:
  1. Subsidiarität (§ 2 Abs. 2 TTHG): gleichartige oder ähnliche Ansprüche nach anderen Rechtsvorschriften gehen vor; laut EB keine Wahlfreiheit der Rechtsgrundlage, strenger Maßstab v. a. bei Arbeit (ASVG, BEinstG) und Therapien.
  2. Zweck der Leistung (EB zu § 2): bei negativem Kompetenzkonflikt entscheidet der Zweck – Teilhabe (TTHG) oder Versorgung, Pflege, Unterstützung alter Personen (TMSG).
  3. Anspruchsvoraussetzung Stärkung der Teilhabe (§ 4 Abs. 1 lit. d) bzw. Einstellung, wenn die Teilhabe nicht gestärkt werden kann (§ 35 Abs. 4 lit. a; EB: Pflegebedürftigkeit im Vordergrund → TMSG).
  4. Leistungsumfang laut Leistungsbeschreibung: Was ist in der konkreten Leistung enthalten, was nicht?
- **Eine gemeinsame Referenzdatei** `references/schnittstellen.md`, je Schnittstelle ein Abschnitt mit gleicher Gliederung: Abgrenzungskriterium · Rechtsgrundlage TTHG und EB · zuständiges anderes System mit Rechtsgrundlage · Praxiswissen (Wissensstand) · Lücken. Vorhandenes nicht doppeln, sondern verweisen: Pflege → pflege.md, Einkommen und Sozialversicherung → einkommen.md, psychische Krisen → bep.md.
- **Rahmen wie bei Pflege und Einkommen:** Das andere System nur so weit darstellen, wie es für die Abgrenzung nötig ist (Auszüge, Verweise); in SKILL.md unter „Grenzen“ festhalten.
- **Übergangsregel bis zur Einarbeitung** (für SKILL.md, „Fragen beantworten“): Prüfschema anwenden; offen sagen, dass die Schnittstelle im Skill noch nicht vollständig ausgearbeitet ist; das andere System als nicht im Skill hinterlegt kennzeichnen; Anlass „Unbeantwortete Frage“ für Rückmeldungen.
- Praxisangaben von sts aus dem Hinweis vom 14.12.2026 bei Übernahme als „Wissensstand LHT (sts), 14.12.2026“ kennzeichnen.
- Status: Grundstruktur umgesetzt 14.12.2026 (Freigabe sts): references/schnittstellen.md (Prüfschema, Übersichtstabelle, je Schnittstelle Abgrenzungskriterium · Rechtsgrundlage · Noch nicht im Skill), SKILL.md („Fragen beantworten“: Abgrenzung zu anderen Systemen; „Grenzen“; Referenzliste), glossar.md (Subsidiarität, „altersbedingte Behinderung“), quellen.md (Wissensstand 14.12.2026).
- **Einarbeitung kommender Hinweise und Quellen:** Neuer Hinweis von sts → im passenden Abschnitt von schnittstellen.md unter „Abgrenzungskriterium“ mit „(Wissensstand LHT (sts), Datum)“ ergänzen, Eintrag in quellen.md. Neue Quelle → Ablauf bei neuen Quellen; im Abschnitt unter „Rechtsgrundlage“ einarbeiten und den Punkt unter „Noch nicht im Skill“ streichen; Spalte „Stand im Skill“ der Übersichtstabelle nachziehen. Ist ein Abschnitt vollständig, Hinweis „Im Aufbau“ und die Übergangsformulierung in SKILL.md anpassen. Wächst ein Abschnitt stark, eigene Datei (wie pflege.md) und in schnittstellen.md nur verweisen.
- Wissensstand sts 14.12.2026 (umgesetzt): „altersbedingte Behinderung“ kommt in den Quellen nicht vor, ist aber gängige Praxisformulierung; aufgrund rein altersbedingter Beeinträchtigungen keine TTHG-Leistungen. „Überwiegend pflegebedürftig“ (EB zu § 2) ist ein schwieriger Begriff, weil auch Personen mit höchstem Pflegebedarf ein Recht auf Teilhabe haben → im Skill kein eigenes Ausschlusskriterium, immer mit Teilhabe-Kriterium verbinden.

### Offene Punkte je Schnittstelle
1. **Alter** – Abgrenzung laut sts v. a. über „altersbedingte Behinderungen“ (Praxisbegriff, geklärt 14.12.2026). Vorhanden: EB zu § 2 (vorrangiger Zweck Unterstützung alter Personen oder überwiegende Pflegebedürftigkeit, Teilhabe vernachlässigbar gering → TMSG, z. B. mobile Dienste, Pflegeheime), EB zu § 35 (Einstellung nach Abs. 4 lit. a), BEP Behindertenhilfe Empfehlung 43 („Weiterentwicklung der Versorgung von älteren Personen an der Nahtstelle Behindertenhilfe und Pflege“). Offen: Menschen mit Behinderungen, die in Leistungen der Behindertenhilfe alt werden (Weiterführung oder Wechsel in die Pflege); BEP-Empfehlung 43 auswerten.
2. **Therapien** – laut sts: Krankenbehandlung ist Sache der Sozialversicherung (Beispiel: Mensch mit Behinderungen mit Bänderriss erhält Physiotherapie wie alle über die Sozialversicherung); medizinische Rehabilitation = Wiederherstellung = Sozialversicherung. Vorhanden: EB zu § 2 und § 8 (Therapien primär Leistungen der Sozialversicherung, Subsidiarität eingehend prüfen, ko-finanzierte Projekte nach § 46 Abs. 3). Offen: Abgrenzungskriterium TTHG-Therapie ↔ Krankenbehandlung aus den Anlagen 8–10 zur TTHG-Leistungs-Richtlinie herausarbeiten (Quelltexte vorhanden, nicht eingearbeitet); Therapien-Richtlinie (fehlt); Sozialpädiatrische Versorgungs-Richtlinie; ASVG-Bestimmungen zu Krankenbehandlung und medizinischer Rehabilitation nur als Auszug, falls nötig (Fundstellen im RIS prüfen).
3. **Berufliche Integration** – laut sts: Zuständigkeit beim Bund (Sozialministeriumservice), maßgeblich v. a. die Richtlinien des Sozialministeriumservice; abzugrenzen ist besonders die Persönliche Assistenz am Arbeitsplatz (BBA, § 11 Abs. 2 lit. h TTHG) von der PA des Sozialministeriumservice. Hängt zusammen mit den offenen Aufgaben „Persönliche Assistenz“ und „berufliche Integration“ unten. Offen: Richtlinien des Sozialministeriumservice (PAA, NEBA) beschaffen; Leistungsbeschreibung BBA auswerten; EB zu § 2 (BEinstG, Einschätzung nach § 14 Abs. 3 BEinstG bei Lohnkostenzuschüssen); Arbeitsplatzzuschuss-Verordnung (fehlt).
4. **Gesundheitssystem (Pflege)** – laut sts: In manchen Leistungen ist Pflege voll umfasst (Wohnen exklusive Tagesstruktur), in anderen Pflegelaientätigkeit ja, Fachpflege nein (Persönliche Assistenz, Mobile Begleitung). Vorhanden: pflege.md (Grenzziehung Pflegelaientätigkeit/Fachpflege, Positionspapier argeSODiT; Anlage 18 zur VO „professionelle pflegerische Versorgung“). Offen: Übersicht Pflegeumfang ✔ 14.12.2026 (leistungskatalog.md, Abschnitt „Leistungsumfang“: Wohnraum, Pflege V/L/T, Mahlzeiten; Kriterien sts: V = Kostenbeitrag aus Pflegegeld 80 %, Arbeit 25 % = V während Anwesenheit; Mahlzeiten Wohnen 2/3, Arbeiten ambulant 1) – offene Zellen („?“) mit sts klären (Nachfrageliste an sts übergeben 14.12.2026); Abgrenzung L ↔ T: für mobile Leistungen geklärt 14.12.2026 (pflege.md „Mobile Leistungen“: negative Abgrenzung, Pflegedienstleisterin erbringt selbst oder delegiert, Grenzziehung bei Beantragung), offen nur noch Unterschied L ↔ T; Verhältnis zum Pflegegeld.
   - **Eigener offener Punkt: Finanzierung der Pflegedienstleisterin** bei mobilen Leistungen – laut sts einerseits über das Pflegegeld, andererseits über Antrag und Unterstützung von Pflege beim Land. ◐ 14.12.2026: Richtlinie Mobile Pflege und Betreuung (Webquelle, Inhalt aus Webabruf, kein Quelltext – tirol.gv.at in der Arbeitsumgebung gesperrt), § 151 ASVG (Auszug ergänzt), Tagespflege-RL (Ausschluss TTHG) und Praxiswissen sts (Hauskrankenpflege, medizinische HKP, Hauswirtschaftsdienst ↔ MOBE) in schnittstellen.md, pflege.md, glossar.md. Offen: Volltext der Richtlinie als Quelltext (PDF von sts hochladen lassen), Normkostensätze/Selbstbehalt-Tabellen, THPG, Verfahren Hauswirtschaftsdienst in der Abteilung IKJ; Hinweis sts zur Hauskrankenpflege („Basis ist Pflegeassessment und damit …“) war unvollständig – nachfragen.
5. **Suchterkrankungen** (Hinweis sts 14.12.2026, noch ohne Details) – Vorhanden: Sucht-Richtlinie (Quelltext richtlinien/rl-sucht.md, nicht eingearbeitet; Leistungen außerhalb des TTHG, Präambel: Aufnahme ins TTHG vorgesehen); BEP psychosoziale Versorgung. Offen: Hinweise sts abwarten; Sucht-Richtlinie einarbeiten (steht auch unter Offene Aufgaben); Abgrenzung zur Sozialpsychiatrie nach TTHG und zum Gesundheitssystem; Zusammentreffen von Suchterkrankung und Behinderungen.

## Offene Aufgaben
- Schnittstellen zu anderen Systemen (Alter, Therapien, berufliche Integration, Gesundheitssystem, Suchterkrankungen): Grundstruktur steht (14.12.2026); offene Punkte je Schnittstelle siehe Abschnitt „Schnittstellen zu anderen Systemen“
- BEP Behindertenhilfe 2027–2031: Original-Link nachtragen, sobald das Land ihn veröffentlicht
- Fassungen beim Land prüfen (09.12.2026 aufgefallen): Dateien mit 2025er-Präfix „db…“ (Kostenbeitrags-RL db080725, Kurzzeit-RL db270825, Sozialpädiatrie db270525, Persönliches Budget db280525, Therapien db220525, Schulassistenz db080725) – nur neu hochgeladen oder neuere Fassung als im Skill angegeben? Sucht-Richtlinie liegt in zwei Dateien vor (Seite Behindertenhilfe: db170725_Sucht-Richtlinie.pdf; Seite Psychosoziale Versorgung: Suchtrichtlinie07072020.pdf) – Unterschied prüfen
- Einkommen: Waisenpension (eigene Krankenversicherung, Ausgleichszulage), Erläuterungen TMSG-Novelle LGBl. Nr. 38/2026, SH-GG-Novelle (Abänderungsantrag, BGBl.-Nummer nach Kundmachung, Tiroler Ausführungsgesetz), „Gehalt statt Taschengeld“ (WU-Studie 2023, Forderungspapier Lebenshilfe Österreich, Ministerratsvortrag 2024) auswerten, Arbeitsübereinkommen AF25 Tirol als Dokument beschaffen
- Die als Quelltext vorhandenen Richtlinien einarbeiten (Sozialpädiatrische Versorgung, Persönliches Budget, Sucht; Förder-Richtlinie nur noch Fördertatbestände und Beträge)
- Widerspruch klären: Förderformular „kein Rechtsanspruch“ auf Leistungen der diversen Kostenträger vs. § 2 Abs. 3 TTHG (Rechtsanspruch auf Zuschüsse dem Grunde nach). Im Skill derzeit beide Stellen nennen, nicht auflösen (14.12.2026)
- Praxis Förderungen: Wie werden Anträge zwischen Einreichstellen weitergeleitet und Anteile aufgeteilt? (Wissensstand Fachperson einholen)
- Anlage 6 zur TTHG-Leistungs-Verordnung und Anlagen 1, 2, 5–10 zur TTHG-Leistungs-Richtlinie einarbeiten
- Fehlende Quellen beschaffen (Status ✖ „nicht vorhanden“)
- BIB-Erhebung argeSODiT (Excel) auswerten (u. a. BIB nach Hauptleistung)
- Rückmeldungs-Mails (tthg.skill@gmail.com) prüfen und einarbeiten; Empfindlichkeit nach Erfahrung anpassen
- Qualifikationsmatrix: Fn. 5 („PABI bei Aurea Next“) ist falsch, richtig PATH; korrigierte Fassung kommt (Stand 08.12.2026) → Quelltext neu erzeugen, qualifikationen.md prüfen
- Nach Beschluss der Qualifikationsmatrix: Status in quellen.md, qualifikationen.md und SKILL.md anpassen, Quelltext aus der beschlossenen Fassung neu erzeugen
- Weitergabeform testen: ZIP oder Gesamt-Markdown (beide in `zum_weitergeben/`); danach entscheiden; README für Empfängerinnen schreiben
- Begriff „Persönliche Assistenz“ (Hinweis sts, 12.12.2026): sehr mehrdeutig, Ebenen immer klar unterscheiden – (1) Allgemeine Bemerkung Nr. 5: keine exakt definierte Leistung, sondern Merkmale deinstitutionalisierter Unterstützung; (2) TTHG-Leistung Persönliche Assistenz (BB, § 6 Abs. 2 lit. a); (3) TTHG-Leistung Persönliche Assistenz am Arbeitsplatz (BBA, § 11 Abs. 2 lit. h); (4) Persönliche Assistenz des Sozialministeriumservice in der beruflichen Integration. Offen: Informationen von sts zur Persönlichen Assistenz am Arbeitsplatz und zur PA des Sozialministeriumservice abwarten; Regel zur Ebenenunterscheidung bereits aufgenommen (SKILL.md Sprachregel 14, glossar.md; Freigabe sts 12.12.2026); nach den Informationen Ebenen (3) und (4) ergänzen
- Neues Feld (offen, 12.12.2026): berufliche Integration – Leistungen des Sozialministeriumservice und NEBA (Netzwerk Berufliche Assistenz) sind noch nicht im Skill
