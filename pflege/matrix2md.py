# Erzeugt quellen/qualifikationen/qualifikationsmatrix.md aus der Excel (normalisiert) und der pandoc-Markdown-Fassung der Word-Datei.
# Aufruf: python3 pflege/matrix2md.py <matrix.xlsx> <matrix_word.md> <ausgabe.md>  (Word vorher: pandoc -f docx -t gfm --wrap=none)
# Fassungszeile und Umwandlungsdatum im Skript vor dem Lauf anpassen.
import sys,re,openpyxl,warnings
warnings.filterwarnings('ignore')
xlsx,docmd,out=sys.argv[1:4]
wb=openpyxl.load_workbook(xlsx,data_only=True)
def rows(n):
    ws=wb[n]; it=ws.iter_rows(values_only=True); h=next(it)
    return [dict(zip(h,r)) for r in it]
def s(x): return '' if x is None else str(x).strip()
gruppen={r['GNr']:r['Gruppe'] for r in rows('Gruppen') if r['GNr']}
leist=[r for r in rows('Leistungen') if r['Tarif']]
leist.sort(key=lambda r:(int(r['Gruppe'].split()[-1]),r['Sortierung']))
ausb={r['Nummer']:r for r in rows('Ausbildungen') if r['Nummer'] and r['Kurzbezeichnung']}
vorg={r['Nr. Ausbildung']:s(r['Vorgängerausbildung']) for r in rows('Vorgaengerausb.') if r['Nr. Ausbildung']}
fn=[r for r in rows('Fussnoten') if r['Nummer'] and r['Text']]
abgel=[r for r in rows('abgelehnte Ausb.') if r['Ausbildung']]
mz=[r for r in rows('Matrix_Zuordnung') if r['Facheinschlägig'] not in (None,'')]
def fnref(*vals):
    ns=[]
    for v in vals:
        for p in re.split(r'[,; ]+',s(v)):
            if p and p not in ns: ns.append(p)
    return ' (Fn. '+', '.join(ns)+')' if ns else ''
def wert(r):
    w=f"{r['Facheinschlägig']} %"+(' LB' if s(r['Leitungsbefugnis'])=='LB' else '')
    return w
# Word: einleitende Anmerkungen + Tabelle c
d=open(docmd,encoding='utf-8').read()
m=re.search(r'\*\*Einleitende Anmerkungen zur Übersicht:\*\*\n(.*?)\n\*\*Übersicht',d,re.S)
anm=[l for l in m.group(1).split('\n') if l.startswith('- ') and 'xxxx' not in l]
anm=[re.sub(r'\\\*','*',re.sub(r'</?u>','',l)).replace(' ()','') for l in anm]
m=re.search(r'\*\*Nicht mehr anerkannte Ausbildungen bzw\. Kombinationenen\*\*\n\n(.*?)\n\n',d,re.S)
tc=[[c.strip().replace('\\*','*') for c in l.strip('|').split('|')] for l in m.group(1).split('\n')[2:]]
L=[]
A=L.append
A('> Quelltext zum Skill „Fachsprache Behindertenhilfe Tirol“ · aus Excel (normalisierte Fassung) umgewandelt am 27.11.2026 · **ENTWURF** · Maßgeblich ist die Word-Fassung der Matrix bzw. nach Beschluss die vom Land Tirol veröffentlichte Fassung.')
A('')
A('# Ausbildungs-/Qualifikationsmatrix Behindertenhilfe Tirol')
A('')
A('**Fassung: Entwurf vom 27.11.2026 (Version 0.1), wird in die AG Qualität eingebracht. Nicht beschlossen.** Quelle: normalisierte Excel-Fassung der Matrix (Word-Vorlage Matrix_Behindertenhilfe_30_09_26); einleitende Anmerkungen und „Nicht mehr anerkannte Ausbildungen“ aus der Word-Fassung.')
A('')
A('Gliederung: A Einleitende Anmerkungen · B Fußnoten · C Anerkannte Ausbildungen je Leistung · D Ausbildungen mit gleichwertigen bzw. Vorgängerausbildungen und Übersicht der Leistungen · E Geprüfte, nicht anerkannte Ausbildungen · F Nicht mehr anerkannte Ausbildungen bzw. Kombinationen')
A('')
A('Lesart der Einträge: „100 %“, „75 %“, „50 %“ = Grad der leistungsbezogen facheinschlägigen Qualifizierung; „LB“ = zusätzlich Leitungsbefugnis; „Fn.“ = Fußnote (Abschnitt B). Nicht genannte Kombinationen sind nicht facheinschlägig.')
A('')
A('## A Einleitende Anmerkungen'); A('')
L+=anm; A('')
A('## B Fußnoten'); A('')
for r in fn: A(f"- **{r['Nummer']}** ({s(r['Bezug'])}; gilt für: {s(r['gültig für'])}): {s(r['Text'])}")
A('')
A('## C Anerkannte Ausbildungen je Leistung'); A('')
cur=None
for l in leist:
    if l['Gruppe']!=cur:
        cur=l['Gruppe']; A(f"### {cur}: {gruppen.get(cur,'')}"); A('')
    A(f"#### {l['Tarif']} – {l['Langbezeichnung']}{fnref(l['Fußnote'])}"); A('')
    es=[r for r in mz if r['Nr. Leistung']==l['Nummer']]
    es.sort(key=lambda r:(-int(r['Facheinschlägig']),ausb[r['Nr. Ausbildung']]['Sortierung'] or 0))
    if not es: A('- keine Einträge'); 
    for r in es:
        a=ausb[r['Nr. Ausbildung']]
        A(f"- {a['Kurzbezeichnung']}: {wert(r)}{fnref(r['Fn Ausb_Leist'],r['Fn Leitung'])}")
    A('')
A('## D Ausbildungen'); A('')
A('Je Ausbildung: Nummer, Bezeichnung, gleichwertige bzw. Vorgängerausbildungen und die Leistungen, in denen sie anerkannt ist (Tarif: Wert).'); A('')
for nr,a in sorted(ausb.items(),key=lambda x:x[1]['Sortierung'] or 0):
    A(f"### {nr}. {a['Kurzbezeichnung']}{fnref(a['Fußnote'])}"); A('')
    if s(a['Bemerkungen inkl. alternative Bezeichnungen']): A('- Bemerkung: '+s(a['Bemerkungen inkl. alternative Bezeichnungen']))
    if s(a['Inaktiv']): A(f"- Inaktiv ab Version {s(a['Inaktiv ab Version'])}")
    if vorg.get(nr):
        A('- Gleichwertige bzw. Vorgängerausbildungen: '+'; '.join(x.strip('• ').strip() for x in vorg[nr].split('\n') if x.strip()))
    es=[r for r in mz if r['Nr. Ausbildung']==nr]
    lm={l['Nummer']:i for i,l in enumerate(leist)}
    es.sort(key=lambda r:lm[r['Nr. Leistung']])
    A('- Anerkannt in: '+('; '.join(f"{r['Tarif']} {wert(r)}"+fnref(r['Fn Ausb_Leist'],r['Fn Leitung']) for r in es) if es else 'keiner Leistung'))
    A('')
A('## E Geprüfte, nicht anerkannte Ausbildungen'); A('')
A('| Ausbildung | Begründung |'); A('|---|---|')
for r in abgel: A(f"| {s(r['Ausbildung'])}{(' – '+s(r['Kurzbeschreibung'])) if s(r['Kurzbeschreibung']) else ''} | {s(r['Begründung Ablehnung'])} |")
A('')
A('## F Nicht mehr anerkannte Ausbildungen bzw. Kombinationen'); A('')
A('| Nr. Ausbildung | Ausbildung/Leistung | Nicht mehr anerkannt ab | Hinweis |'); A('|---|---|---|---|')
for c in tc: A('| '+' | '.join(c)+' |')
open(out,'w',encoding='utf-8').write('\n'.join(L)+'\n')
print(len(mz),'Einträge',len(leist),'Leistungen',len(ausb),'Ausbildungen')
