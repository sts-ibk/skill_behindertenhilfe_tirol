#!/usr/bin/env python3
"""RIS-OGD-HTML (ein Paragraph) -> Markdown. Aufruf: ris2md.py datei.html
Ausgabe JSON: meta (Metadaten-Blöcke) und md (Text ohne Vorleseteile sr-only)."""
import sys, re, json
from bs4 import BeautifulSoup, Tag


def clean(t):
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\s+([,.;:)])', r'\1', t)
    return re.sub(r'\(\s+', '(', t)


def text_of(div):
    """Text eines Inhalts-Divs; Betragszeilen mit Text … Betrag."""
    if 'MitBetrag' in div.get('class', []):
        parts = [clean(x.get_text(' ')) for x in div.find_all('div', recursive=False)]
        parts = [p for p in parts if p]
        return ' … '.join(parts)
    return clean(div.get_text(' '))


class R:
    def __init__(self):
        self.out = []

    def heading(self, t):
        if self.out and self.out[-1].startswith('### ') and not self.out[-1].endswith('.') is False:
            pass
        if self.out and self.out[-1].startswith('### '):
            if t.startswith('§') and not self.out[-1][4:].startswith('§'):
                self.out[-1] = '### ' + t + ' ' + self.out[-1][4:]
            else:
                self.out[-1] += ' ' + t
        else:
            self.out.append('### ' + t)

    def node(self, n, depth):
        for c in n.children:
            if not isinstance(c, Tag):
                continue
            cls = ' '.join(c.get('class', []))
            if c.name in ('h2', 'h3', 'h4', 'h5'):
                t = clean(c.get_text(' '))
                if t:
                    self.heading(t)
            elif c.name == 'ol':
                for li in c.find_all('li', recursive=False):
                    self.li(li, depth)
            elif c.name == 'table':
                for tr in c.find_all('tr'):
                    cells = [clean(td.get_text(' ')) for td in tr.find_all(['td', 'th'])]
                    self.out.append('| ' + ' | '.join(cells) + ' |')
            elif c.name == 'div' and (cls.startswith('content') or 'ParagraphMitAbsatzzahl' in cls
                                       or 'GldSymbolFloatLeft' in cls):
                self.node(c, depth)
            elif c.name in ('div', 'p'):
                if c.find(['ol', 'div', 'h3'], recursive=False) and 'MitBetrag' not in cls:
                    self.node(c, depth)
                    continue
                t = text_of(c)
                if t:
                    ind = '  ' * depth if depth else ''
                    self.out.append(ind + t)

    def li(self, li, depth):
        if not li.get('aria-level'):
            self.node(li, depth)
            return
        sym = li.find('div', class_=re.compile(r'^Sym'), recursive=False)
        s = clean(sym.get_text(' ')) if sym else ''
        content = li.find('div', class_='content', recursive=False)
        first = True
        ind = '  ' * depth
        for c in (content.children if content else []):
            if not isinstance(c, Tag):
                continue
            if c.name == 'ol':
                for sub in c.find_all('li', recursive=False):
                    self.li(sub, depth + 1)
            elif c.name == 'div':
                t = text_of(c)
                if not t:
                    continue
                if first:
                    self.out.append(f'{ind}- {s} {t}'.rstrip())
                    first = False
                else:
                    self.out.append(f'{ind}  {t}')
        if first:
            self.out.append(f'{ind}- {s}')


def main(path):
    b = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    for s in b.select('.sr-only'):
        s.decompose()
    meta, text_blk = {}, None
    for blk in b.select('div.contentBlock'):
        h = blk.find('h1')
        if not h:
            continue
        name = clean(h.get_text())
        if name == 'Text':
            text_blk = blk
        else:
            meta[name] = clean(' '.join(x.get_text(' ') for x in blk.find_all('p')))
    text_blk.find('h1').decompose()
    r = R()
    r.node(text_blk, 0)
    # Absätze/Listen: Leerzeile zwischen Absätzen, Listenzeilen eng
    md, prev_list = [], False
    for line in r.out:
        is_list = line.lstrip().startswith('- ') or (line.startswith('  ') and prev_list)
        if md and not (is_list and prev_list):
            md.append('')
        md.append(line)
        prev_list = is_list
    raw = clean(text_blk.get_text(' '))
    print(json.dumps({'meta': meta, 'md': '\n'.join(md), 'raw': raw}, ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1])
