"""Baut aus RIS-Einzeldokumenten (HTML) eine Word-Datei im RIS-Stil.
Aufruf: python3 -I build_docx.py <html-ordner> <ausgabe.docx> <titel> <untertitel> <fassungszeile> <quellzeile>
"""
import sys, glob, re
from html.parser import HTMLParser
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

src, out, titel, untertitel, fassung, quelle = sys.argv[1:7]

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []      # (kind, level, label, text)
        self.stack = []      # classes of open tags
        self.skip = 0        # inside sr-only
        self.intext = False
        self.buf = ''
        self.cur = None
        self.label = ''
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get('class', '') or ''
        hidden = 'sr-only' in cls
        self.stack.append((tag, cls, hidden))
        if hidden:
            self.skip += 1
            return
        if tag == 'h1' and 'Titel' in cls:
            self.cur = ('meta', 0)
            self.buf = ''
        elif tag == 'h2' and 'UeberschrG1' in cls:
            self.flush(); self.cur = ('abschnitt', 0); self.buf = ''
        elif tag == 'span' and 'UeberschrG2' in cls:
            self.buf += '\n'
        elif tag == 'h2' and 'UeberschrPara' in cls:
            self.flush(); self.cur = ('para', 0); self.buf = ''
        elif tag in ('div','p') and cls.startswith('Abs'):
            self.flush(); self.cur = ('abs', 0); self.buf = ''; self.label = ''
        elif tag == 'span' and 'Absatzzahl' in cls:
            self.cur = ('abs', 0); self._lab = True
        elif tag == 'div' and re.match(r'SymE(\d)', cls):
            self.flush(); self.symlevel = int(re.match(r'SymE(\d)', cls).group(1)); self.cur = ('sym', self.symlevel); self.buf = ''
        elif tag == 'div' and re.match(r'AufzaehlungE(\d) (AlignJustify|MitBetrag)', cls):
            lvl = int(re.match(r'AufzaehlungE(\d)', cls).group(1))
            self.cur = ('auf', lvl); self.buf = ''
        elif tag in ('div','p') and cls.startswith('SchlussteilE'):
            self.flush(); m = re.match(r'SchlussteilE(\d)', cls); self.cur = ('schluss', int(m.group(1))); self.buf = ''
        elif tag == 'tr':
            self.flush(); self.row = []
        elif tag == 'p' and cls.startswith('TabText'):
            self.cur = ('cell', 0); self.buf = ''
        elif tag == 'div' and self.cur and self.cur[0] == 'auf' and cls.startswith('Betragsspalte'):
            self.buf += ' '
        elif tag == 'br':
            self.buf += '\n'
    def handle_endtag(self, tag):
        if not self.stack: return
        t, cls, hidden = self.stack.pop()
        if hidden:
            self.skip -= 1
            return
        if t == 'tr':
            self.items.append(('row', 0, '', getattr(self, 'row', []))); return
        if self.cur is None: return
        k = self.cur[0]
        if k == 'meta' and t == 'h1':
            self.cur = None; self.buf = ''
        elif k in ('abschnitt', 'para') and t == 'h2':
            self.items.append((k, 0, '', self.buf.strip())); self.cur = None; self.buf = ''
        elif k == 'abs' and t == 'span' and getattr(self, '_lab', False) and 'Absatzzahl' in cls:
            self.label = self.buf.strip(); self.buf = ''; self._lab = False
        elif k == 'abs' and t in ('div','p') and cls.startswith('Abs'):
            self.items.append(('abs', 0, self.label, self.buf.strip())); self.cur = None; self.buf = ''; self.label = ''
        elif k == 'sym' and t == 'div' and cls.startswith('SymE'):
            self.label = self.buf.strip(); self.buf = ''; self.cur = None
        elif k == 'cell' and t == 'p':
            self.row.append(re.sub(r'\s+', ' ', self.buf).strip()); self.cur = None; self.buf = ''
        elif k == 'auf' and t == 'div' and ('AlignJustify' in cls or 'MitBetrag' in cls):
            self.items.append(('auf', self.cur[1], self.label, self.buf.strip())); self.cur = None; self.buf = ''; self.label = ''
        elif k == 'schluss' and t in ('div','p') and cls.startswith('SchlussteilE'):
            self.items.append(('schluss', self.cur[1], '', self.buf.strip())); self.cur = None; self.buf = ''
    def handle_endtag_tr(self): pass
    def handle_data(self, d):
        if self.skip: return
        if self.cur is not None:
            self.buf += d
    def flush(self):
        pass

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(4)

def para(text, bold=False, align=None, size=None, left=0, first=0, space_before=0):
    p = doc.add_paragraph()
    r = p.add_run(text); r.bold = bold
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    pf = p.paragraph_format
    pf.left_indent = Cm(left); pf.first_line_indent = Cm(first)
    if space_before: pf.space_before = Pt(space_before)
    return p

para(titel, bold=True, size=16)
para(untertitel)
para(fassung)
para(quelle, size=9)

J = WD_ALIGN_PARAGRAPH.JUSTIFY
C = WD_ALIGN_PARAGRAPH.CENTER
count = 0
for f in sorted(glob.glob(f'{src}/*.html')):
    h = open(f, encoding='utf-8').read()
    i = h.find('>Text</h1>'); j = h.find('>Im RIS seit</h1>')
    if i < 0 or j < 0: continue
    p = P(); p.feed(h[i - 40:j]);
    table = None
    for kind, lvl, lab, text in p.items:
        if kind == 'row':
            if not any(text): continue
            if table is None:
                table = doc.add_table(rows=0, cols=len(text)); table.style = 'Table Grid'
            cells = table.add_row().cells
            for c, v in zip(cells, text): c.text = v
            continue
        table = None
        text = re.sub(r'[ \t]+', ' ', text).strip()
        if not text and not lab: continue
        if kind == 'abschnitt':
            for k, line in enumerate(text.split('\n')):
                para(line.strip(), bold=True, align=C, space_before=12 if k == 0 else 0)
        elif kind == 'para':
            para(text, bold=True, align=C, space_before=8); count += text.startswith('§')
        elif kind == 'abs':
            para((lab + ' ' if lab else '') + text, align=J, first=0.5 if lab else 0)
        elif kind == 'auf':
            ind = 0.8 * lvl
            para(f'{lab}\t{text}' if lab else text, align=J, left=ind + 0.8, first=-0.8)
        elif kind == 'schluss':
            para(text, align=J, left=0.8 * lvl)
doc.save(out)
print('Paragraphen:', count)
