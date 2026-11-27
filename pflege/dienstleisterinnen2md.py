# Erzeugt references/dienstleisterinnen.md und references/leistungsangebot.md aus der Excel-Liste
# (Blätter „Dienstleister“ und „Leistungen_Dienstleister“). Aufruf aus dem Repo-Hauptordner:
#   python3 pflege/dienstleisterinnen2md.py <liste.xlsx> <Stand TT.MM.JJJJ>
import sys,re,openpyxl,warnings
warnings.filterwarnings('ignore')
xlsx,stand=sys.argv[1:3]
QUELLE='Liste sts (Lebenshilfe Tirol, argeSODiT) 2026'
wb=openpyxl.load_workbook(xlsx,data_only=True)
s=lambda x:'' if x is None else re.sub(r'\s+',' ',str(x)).strip()
dl={r[0]:[s(c) for c in r[1:5]] for r in wb['Dienstleister'].iter_rows(min_row=2,values_only=True) if r[0]}
ld=[(s(r[0]),s(r[1]),r[2]) for r in wb['Leistungen_Dienstleister'].iter_rows(min_row=2,values_only=True) if r[2]]
# Doppelte zusammenführen (gleiche Kurzbezeichnung + Domain) -> erste ID
merge={};groups={}
for i,(n,k,dom,web) in sorted(dl.items()):
    key=(k,dom); groups.setdefault(key,[]).append(i)
for key,ids in groups.items():
    for i in ids: merge[i]=ids[0]
names={}
for key,ids in groups.items():
    ns=[]
    for i in ids:
        n=dl[i][0]
        if n not in ns: ns.append(n)
    names[ids[0]]=ns
# Leistungskatalog: Codes und Gruppen
kat=[]
for l in open('references/leistungskatalog.md',encoding='utf-8'):
    m=re.match(r'\| (\d) \| ([^|]+) \| [^|]+ \| ([^|]+) \|',l)
    if m: kat.append((int(m[1]),m[2].strip(),re.sub(r'\s*[¹²³⁴⁵]','',m[3]).strip()))
gname={1:'Mobile Unterstützungsleistungen',2:'Therapien und psychologische Behandlungen',3:'Leistungen der Kommunikation und Orientierung',4:'Pädagogische Förderung',5:'Tagesstruktur-Wohnen für Kinder und Jugendliche',6:'Arbeit-Tagesstruktur',7:'Wohnen'}
def norm(x): return re.sub(r'[^a-zäöüß]','',x.lower().replace('manangement','management').replace('inkl.','inklusive'))
def kcode(name,code):
    for g,n,c in kat:
        if norm(n)==norm(name) or norm(n).startswith(norm(name)) and len(norm(name))>10: return g,n,c
    first=re.split(r'[/ &]',code.strip())[0] if code else ''
    for g,n,c in kat:
        if first and c.split('/')[0]==first: return g,n,c
    raise SystemExit('nicht zuordenbar: %s %s'%(name,code))
zu={}
for name,code,i in ld:
    g,n,c=kcode(name,code); zu.setdefault((g,n,c),[]).append((merge[i],code))
kurz=lambda i:dl[i][1]
# Datei 1
L=['# Dienstleisterinnen der Behindertenhilfe Tirol','',
f'Stand: {stand}. Quelle: {QUELLE}. Keine Rechtsnorm. Anbieterinnen von Teilhabeleistungen nach TTHG; welche Leistung sie anbieten → leistungsangebot.md. Mehrfach geführte Rechtsträgerinnen sind zusammengefasst.','',
'| Kurzbezeichnung | Dienstleisterin | Mail-Domain | Website |','|---|---|---|---|']
for i in sorted(names,key=lambda i:kurz(i).lower()):
    L.append(f"| {kurz(i)} | {'; '.join(names[i])} | {dl[i][2]} | {dl[i][3]} |")
L+=['','Ohne Leistungszuordnung in der Quelle: '+', '.join(sorted({kurz(i) for i in names if i not in {m for v in zu.values() for m,_ in v}},key=str.lower))+'.']
open('references/dienstleisterinnen.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
# Datei 2
L=['# Leistungsangebot der Dienstleisterinnen','',
f'Stand: {stand}. Quelle: {QUELLE}. Keine Rechtsnorm. Die Zuordnung der Quelle erfolgte über die Tarife; Leistungscodes hier nach leistungskatalog.md, abweichende Schreibweise der Quelle in Klammer. Abweichungen und Lücken liegen in der Quelle. Namen und Websites der Dienstleisterinnen → dienstleisterinnen.md.','',
'## Je Leistung','']
cur=None
for g,n,c in kat:
    if g!=cur: cur=g; L+=[f'### Gruppe {g}: {gname[g]}','']
    e=zu.get((g,n,c),[])
    abw=sorted({code for _,code in e if code and code.replace(' ','')!=c.replace(' ','')})
    if any(not code for _,code in e): abw.append('ohne Code')
    L.append(f"- **{c}** {n}"+(f" (Quelle: {', '.join(abw)})" if abw else '')+': '+(', '.join(sorted({kurz(m) for m,_ in e},key=str.lower)) if e else '– keine Dienstleisterin in der Quelle'))
    if g!=(kat[kat.index((g,n,c))+1][0] if kat.index((g,n,c))+1<len(kat) else None): L.append('')
L+=['## Je Dienstleisterin','','| Dienstleisterin | Leistungscodes |','|---|---|']
by={}
for (g,n,c),e in zu.items():
    for m,_ in e: by.setdefault(m,[]).append((kat.index((g,n,c)),c))
for m in sorted(by,key=lambda i:kurz(i).lower()):
    L.append(f"| {kurz(m)} | {', '.join(c for _,c in sorted(set(by[m])))} |")
open('references/leistungsangebot.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print(len(names),'Dienstleisterinnen,',sum(len(v) for v in zu.values()),'Zuordnungen')
