"""Small IEEE-conference-style DOCX writer (A4, two columns, Times New Roman 10 pt) on python-docx.

Inline markup in body text: [[...]] = a highlighted fill-in the author must complete; `...` = monospace.
"""
import re
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, Mm

FONT = "Times New Roman"
MONO = "Courier New"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def _font(run, size=10, bold=None, italic=None, mono=False, caps=False):
    run.font.name = MONO if mono else FONT
    rpr = run._element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.insert(0, fonts)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(k), MONO if mono else FONT)
    run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if caps:
        run.font.small_caps = True


def _cols(section, n, space_in=0.2):
    sectPr = section._sectPr
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        sectPr.append(cols)
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), str(int(space_in * 1440)))


LINE = 1.0  # line spacing for body text; Paper() sets it


def _fmt(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=0.14, before=0, after=0, line=None, keep=False):
    pf = p.paragraph_format
    p.alignment = align
    pf.first_line_indent = Inches(indent) if indent else None
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = LINE if line is None else line
    pf.widow_control = True
    if keep:
        pf.keep_with_next = True


class Paper:
    """IEEE conference layout (A4 template: margins 19/43/14.32 mm, column gap 4.22 mm, Times New Roman 10 pt).

    manuscript=True gives the school manuscript style instead (Arial 12, 1.5 lines, 1-inch margins, one column);
    it is used only for documents that have no template rule, such as the contribution log.
    """

    def __init__(self, manuscript=False):
        global FONT, LINE
        self.manuscript = manuscript
        FONT = "Arial" if manuscript else "Times New Roman"
        LINE = 1.5 if manuscript else 1.0
        self.doc = Document()
        s = self.doc.sections[0]
        s.page_width, s.page_height = Mm(210), Mm(297)
        if manuscript:
            s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
        else:
            s.top_margin, s.bottom_margin = Mm(19), Mm(43)
            s.left_margin = s.right_margin = Mm(14.32)
        st = self.doc.styles["Normal"]
        st.font.name = FONT
        st.font.size = Pt(12 if manuscript else 10)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        st.paragraph_format.space_after = Pt(0)
        st.paragraph_format.line_spacing = 1.0
        if manuscript:
            self._footer_page_number(s)
        self.h1 = 0
        self.h2 = 0
        self.fig = 0
        self.tab = 0
        self.in_appendix = False

    def _footer_page_number(self, section):
        p = section.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = p.add_run()
        _font(r, 10)
        for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
            if kind:
                e = OxmlElement("w:fldChar")
                e.set(qn("w:fldCharType"), kind)
            else:
                e = OxmlElement("w:instrText")
                e.set(qn("xml:space"), "preserve")
                e.text = text
            r._element.append(e)

    # ---------- text ----------
    def runs(self, p, text, size=10, bold=None, italic=None):
        for part in re.split(r"(\[\[.*?\]\]|`[^`]*`|\*\*.*?\*\*|\*[^*]+\*)", text):
            if not part:
                continue
            if part.startswith("[["):
                r = p.add_run("[" + part[2:-2] + "]")
                _font(r, size, bold, italic)
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
            elif part.startswith("`"):
                r = p.add_run(part[1:-1])
                _font(r, size - 1, bold, italic, mono=True)
            elif part.startswith("**"):
                r = p.add_run(part[2:-2])
                _font(r, size, True, italic)
            elif part.startswith("*"):
                r = p.add_run(part[1:-1])
                _font(r, size, bold, True)
            else:
                r = p.add_run(part)
                _font(r, size, bold, italic)
        return p

    def title(self, text, authors):
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 0, 8)
        _font(p.add_run(text), 24)
        for i, line in enumerate(authors):
            p = self.doc.add_paragraph()
            _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 0, 10 if i == len(authors) - 1 else 0)
            self.runs(p, line, 11 if i == 0 else 10, italic=(i >= 1))
        sec = self.doc.add_section(WD_SECTION.CONTINUOUS)
        _cols(sec, 2, 0.17)

    def abstract(self, text, terms):
        p = self.doc.add_paragraph()
        _fmt(p, indent=0.14, after=4)
        r = p.add_run("Abstract")
        _font(r, 9, True, True)
        r = p.add_run("—")
        _font(r, 9, True)
        self.runs(p, text, 9, bold=True)
        p = self.doc.add_paragraph()
        _fmt(p, indent=0.14, after=6)
        r = p.add_run("Index Terms")
        _font(r, 9, True, True)
        r = p.add_run("—")
        _font(r, 9, True)
        self.runs(p, terms, 9, bold=True)

    def h(self, text):
        if self.in_appendix:
            p = self.doc.add_paragraph()
            _fmt(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 10, 4, keep=True)
            self.runs(p, text, 11, bold=True)
            return
        self.h2 = 0
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 8, 4, keep=True)
        label = text if text in ("Acknowledgment", "References") else f"{ROMAN[self.h1]}. {text}"
        if text not in ("Acknowledgment", "References"):
            self.h1 += 1
        _font(p.add_run(label), 10, caps=True)

    def hh(self, text):
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 4, 2, keep=True)
        letter = "ABCDEFGHIJ"[self.h2]
        self.h2 += 1
        _font(p.add_run(f"{letter}. {text}"), 10, italic=True)

    def p(self, text, size=10, indent=0.14, after=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = self.doc.add_paragraph()
        _fmt(p, align, indent, 0, after)
        return self.runs(p, text, size)

    def bullets(self, items, size=10):
        for it in items:
            p = self.doc.add_paragraph()
            _fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 0, 1)
            p.paragraph_format.left_indent = Inches(0.18)
            p.paragraph_format.first_line_indent = Inches(-0.12)
            self.runs(p, "• " + it, size)

    def figure(self, path, caption, width_in=3.4, max_h_in=None):
        """Adds a picture scaled to width_in, but never taller than max_h_in (default: 3.2 in the columns, 4.6 in
        the appendix), so tall diagrams do not swallow a whole column."""
        from PIL import Image
        self.fig += 1
        max_h = max_h_in or (4.6 if self.in_appendix else 3.2)
        with Image.open(path) as im:
            w_px, h_px = im.size
        width_in = min(width_in, max_h * w_px / h_px)
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 6, 3, line=1.0, keep=True)
        p.add_run().add_picture(str(path), width=Inches(width_in))
        c = self.doc.add_paragraph()
        _fmt(c, WD_ALIGN_PARAGRAPH.JUSTIFY if not self.in_appendix else WD_ALIGN_PARAGRAPH.CENTER, 0, 0, 8, line=1.0)
        cap = 9 if self.in_appendix else 8
        _font(c.add_run(f"Fig. {'A-' if self.in_appendix else ''}{self.fig}. "), cap)
        self.runs(c, caption, cap)
        return self.fig

    def placeholder_figure(self, caption, note):
        self.fig += 1
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 4, 2, keep=True)
        self.runs(p, f"[[{note}]]", 9)
        c = self.doc.add_paragraph()
        _fmt(c, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 0, 6)
        _font(c.add_run(f"Fig. {self.fig}. "), 8)
        self.runs(c, caption, 8)

    def table(self, caption, rows, widths=None, size=8, header=True, keep_together=True):
        self.tab += 1
        if not self.in_appendix:
            c = self.doc.add_paragraph()
            _fmt(c, WD_ALIGN_PARAGRAPH.CENTER, 0, 8, 0, line=1.0, keep=True)
            _font(c.add_run(f"TABLE {ROMAN[self.tab - 1]}"), 8)
        c = self.doc.add_paragraph()
        _fmt(c, WD_ALIGN_PARAGRAPH.CENTER, 0, 0 if not self.in_appendix else 8, 4, line=1.0, keep=True)
        if self.in_appendix:
            self.runs(c, caption, 10 if self.manuscript else 9, bold=True)
        else:
            _font(c.add_run(caption.upper()), 8, caps=False)
        t = self.doc.add_table(rows=len(rows), cols=len(rows[0]))
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                cell = t.cell(i, j)
                if widths:
                    cell.width = Inches(widths[j])
                cp = cell.paragraphs[0]
                _fmt(cp, WD_ALIGN_PARAGRAPH.LEFT, 0, 1, 1, line=1.0,
                     keep=keep_together and i < len(rows) - 1)
                self.runs(cp, str(val), size, bold=(header and i == 0) or None)
                tcPr = cell._tc.get_or_add_tcPr()
                mar = OxmlElement("w:tcMar")
                for side in ("left", "right"):
                    e = OxmlElement(f"w:{side}")
                    e.set(qn("w:w"), "50")
                    e.set(qn("w:type"), "dxa")
                    mar.append(e)
                tcPr.append(mar)
        if widths:
            # Word honours the grid; set it too.
            grid = t._tbl.tblGrid
            for j, g in enumerate(grid.findall(qn("w:gridCol"))):
                g.set(qn("w:w"), str(int(widths[j] * 1440)))
        for i, row in enumerate(t.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:cantSplit"))
            if i == 0 and header:
                trPr.append(OxmlElement("w:tblHeader"))
        sp = self.doc.add_paragraph()
        _fmt(sp, indent=0, after=4, line=1.0)
        _font(sp.add_run(""), 4)
        return self.tab

    def listing(self, caption, code, size=8):
        c = self.doc.add_paragraph()
        _fmt(c, WD_ALIGN_PARAGRAPH.LEFT, 0, 6, 3, line=1.0, keep=True)
        self.runs(c, caption, 8)
        for line in code.strip("\n").split("\n"):
            p = self.doc.add_paragraph()
            _fmt(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 0, 0, line=1.0, keep=True)
            p.paragraph_format.left_indent = Inches(0.05)
            r = p.add_run(line if line else " ")
            _font(r, size, mono=True)
        sp = self.doc.add_paragraph()
        _fmt(sp, indent=0, after=3)

    def references(self, refs):
        self.h("References")
        for i, r in enumerate(refs, 1):
            p = self.doc.add_paragraph()
            _fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 0, 1)
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.first_line_indent = Inches(-0.25)
            _font(p.add_run(f"[{i}]\t"), 8)
            self.runs(p, r, 8)

    def appendix(self, title):
        """Starts the one-column appendix. The template's rules cover the paper body, so the appendix uses slightly
        more open spacing (1.15 lines) to stay readable."""
        global LINE
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        _cols(sec, 1)
        sec.bottom_margin = Mm(25)
        sec.left_margin = sec.right_margin = Mm(20)
        LINE = 1.15
        self.in_appendix = True
        self.fig = 0
        p = self.doc.add_paragraph()
        _fmt(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 0, 8)
        _font(p.add_run(title), 12, True)

    def page_break(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def save(self, path):
        self.doc.save(str(path))
