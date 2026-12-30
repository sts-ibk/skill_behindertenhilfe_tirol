#!/usr/bin/env python3
"""Warnhinweise zu Rechtsänderungen, die im Skill noch nicht eingearbeitet sind.

Aufruf aus dem Repo-Hauptordner:
  python3 pflege/warnhinweis.py liste
  python3 pflege/warnhinweis.py setzen "TTHG" "geändert durch LGBl. Nr. 99/2027, in Kraft ab 01.03.2027; betrifft §§ 11, 12"
  python3 pflege/warnhinweis.py entfernen "TTHG"

Schreibt denselben Block in SKILL.md und start.md, setzt den Stand in SKILL.md auf heute, zählt
die Fassung in start.md samt ?v= (auch im Einladungstext der Pflegedatei) hoch.
Danach: sh pflege/build_weitergabe.sh, committen, pushen. Je Quelle gibt es höchstens einen Hinweis.
"""
import datetime, re, sys
A, E = '<!-- WARNHINWEISE ANFANG -->', '<!-- WARNHINWEISE ENDE -->'
LEER = 'Derzeit keine.'
lies = lambda p: open(p, encoding='utf-8').read()
def schreib(p, s): open(p, 'w', encoding='utf-8').write(s)
def block(s):
    assert s.count(A) == 1 and s.count(E) == 1, 'Markierung fehlt oder ist doppelt'
    return s[s.index(A) + len(A):s.index(E)].strip()
def hinweise(s): return [z for z in block(s).split('\n') if z.startswith('- ')]
def quelle(z): return re.match(r'- \*\*(.+?):\*\*', z)[1]
def main(a):
    if not a or a[0] not in ('liste', 'setzen', 'entfernen'): sys.exit(__doc__)
    alt = hinweise(lies('SKILL.md'))
    assert alt == hinweise(lies('start.md')), 'SKILL.md und start.md haben verschiedene Hinweise'
    if a[0] == 'liste': print('\n'.join(alt) or LEER); return
    neu = [z for z in alt if quelle(z) != a[1]]
    if a[0] == 'setzen':
        text = ' '.join(a[2].split()).rstrip('.')
        neu.append(f'- **{a[1]}:** {text}. Hier noch nicht eingearbeitet.')
    if neu == alt: print('Keine Änderung.'); return
    d = datetime.date.today().strftime('%d.%m.%Y')
    for p in ('SKILL.md', 'start.md'):
        s = lies(p); schreib(p, s[:s.index(A) + len(A)] + '\n' + ('\n'.join(neu) or LEER) + '\n' + s[s.index(E):])
    s = lies('SKILL.md'); s, n = re.subn(r'(· Stand: )\d\d\.\d\d\.\d{4}(\.\*\*)', rf'\g<1>{d}\2', s, count=1); assert n == 1
    schreib('SKILL.md', s)
    s = lies('start.md'); v = int(re.search(r'^Fassung: \S+/(\d+)$', s, re.M)[1])
    s = re.sub(r'^Fassung: \S+/\d+$', f'Fassung: {d}/{v+1}', s, flags=re.M).replace(f'?v={v}', f'?v={v+1}')
    schreib('start.md', s)
    p = 'pflege/skill_pflege.md'; schreib(p, lies(p).replace(f'start.md?v={v}', f'start.md?v={v+1}'))
    print(f'Gesetzt. Fassung {d}/{v+1}'); print('\n'.join(neu) or LEER)
main(sys.argv[1:])
