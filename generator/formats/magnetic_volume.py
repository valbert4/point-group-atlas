r"""The volume of the Magnetic catalogue: Rotation's conventions and the catalogue's, the documents of
its records, the references that it cites and the index of notation as one PDF (scope 7.4, Q19):

    python3 -B -m generator.build volume --catalogue magnetic [--out PATH]
                                              (PATH by default point-group-atlas-magnetic.pdf)

It is set as Double's volume is (double_volume.py, whose helpers it uses): a title sheet, the
contents as a table of the documents by point group (table_contents), Rotation's CONVENTIONS.md (sections 0 to 19) in Rotation's registry, the
catalogue's CONVENTIONS.md (sections 30 and up), the documents, the references that the volume
cites (volume.cited) and the index of notation in the catalogue's registry.  The documents are those of the records built, in the order
of the catalogue (names.MAGNETIC_NAMES: each point group G of volume I, its grey group first),
grouped in the contents by the block of G in volume I, the documents of one G in one column.  A link to another document of the
catalogue leads to it in the volume and is dropped when the volume does not hold it; a link to a
document of Rotation leads to its PDF in the repository on GitHub, at the commit of the title
sheet (double_volume.commit), or at main outside a checkout.
"""
import os
import re

from .. import names, serialize
from . import conventions, double_volume as DV, latex, lint, magnetic_latex, magnetic_notation
from . import notation, style
from . import volume as V

ROTATION_RECORDS = DV.ROTATION_RECORDS
OUT = "point-group-atlas-magnetic.pdf"
SUBJECT = ("Point Group Atlas, volume III: the conventions, the documents of the 270 magnetic "
           "point groups, the references and the index of notation")
CONVENTIONS_DOCS = ("conventions", "conventionsmagnetic")
ROTATION_CONVENTIONS_ENTRY = "Conventions of the point groups"
MAGNETIC_CONVENTIONS_ENTRY = "Conventions of the magnetic point groups"
# The contents as a table (table_contents): one column per point group G, COLUMNS to a band, GAP between two columns
# and BAND_GAP between two bands of a block.
COLUMNS, GAP, BAND_GAP = 6, "5pt", "4pt"
# The least space between the symbol of a cell of the contents and its first sheet, where the two fill the cell.
FIT_GAP = "3pt"
# A link of a Magnetic document to another beside it, and to a document of Rotation.
MAGNETIC_LINK = re.compile(r"\\href\{([\w-]+)\.pdf\}")
ROTATION_LINK = DV.ROTATION_LINK
# a link to the document of a preimage of volume IV (group.preimage), to its PDF on GitHub at the commit of the title sheet
MAGNETIC_DOUBLE_LINK = re.compile(r"\\href\{\.\./\.\./\.\./magnetic-double/data/pdf/([\w-]+)\.pdf\}")
MAGNETIC_DOUBLE_PDF_URL = V.REPOSITORY + "/blob/%s/magnetic-double/data/pdf/%s.pdf"
ROTATION_PDF_URL = DV.ROTATION_PDF_URL
# The blocks of the contents, those of volume I (V.BLOCKS): a document stands in the block of its
# point group G.
BLOCK_MACROS = "\n".join([r"\makeatletter"] + [
    r"\expandafter\def\csname vol@block@%s\endcsname{%s}" % (key, label)
    for key, label in V.BLOCKS.items()] + [r"\makeatother"])


def macros():
    """The commands of both registries: Rotation's, then the lines that only the catalogue's
    defines."""
    rotation = notation.macros(ROTATION_RECORDS)
    magnetic = notation.macros(tuple(magnetic_notation.records()))
    have = set(rotation.split("\n"))
    return "\n".join([rotation] + [line for line in magnetic.split("\n") if line not in have])


def built():
    """The stems of the records in magnetic/data/json/, in the order of the catalogue."""
    have = {f[:-5] for f in os.listdir(names.path(names.RECORDS_DIR)) if f.endswith(".json")}
    out = [s for s in names.MAGNETIC_NAMES if s in have]
    if set(out) != have:
        raise ValueError("records outside the catalogue: %s" % ", ".join(sorted(have - set(out))))
    return out


def table_contents(columns=COLUMNS, gap=GAP, band_gap=BAND_GAP):
    r"""The contents of volumes III and IV as tables: Rotation's contents (volume.MACROS) with its cells stacked by point
    group.  The .toc names the point group G of each document (\docgroup{G}, written beside \docmark), and the documents
    of one G, which the volume sets one after the other (the grey group first, then the groups over G in the order of
    the catalogue), stand in one column, its sub-rows one under the other.  A block (\familymark) sets its columns
    `columns` to a band, sub-row k of every column of a band on one line, with `band_gap` between two bands, a sheet
    breaking between two bands and never inside one.  Every cell of a line is a box of the column's width, an empty one
    where the column's point group has fewer documents than the line's sub-row (an empty \parbox would have no width
    and move the cells after it to the left), so each column keeps its place on every line.  A cell is that of
    double_volume.text_contents: the symbol and the first sheet (sans, small, the sheet at the right), a link to the
    document, `gap` between two cells.  A cell whose symbol and sheet, FIT_GAP apart, are wider than the box (the
    symbol Pin^-(3)(SU(2)) of volume IV) is scaled down to the box's width, so that its sheet neither touches the
    symbol nor reaches into the next cell.  The lines of the conventions, the references and the index are set as in
    Rotation's contents."""
    return r"""\makeatletter
\newcommand\docgroup[1]{}
\newsavebox\vol@fitbox
\newcommand\vol@fit[2]{\sbox\vol@fitbox{\sffamily\small #1\hspace{FITGAP}#2}%
  \ifdim\wd\vol@fitbox>\dimexpr\textwidth/COLUMNS-GAP\relax
    \resizebox{\dimexpr\textwidth/COLUMNS-GAP\relax}{!}{\usebox\vol@fitbox}%
  \else\makebox[\dimexpr\textwidth/COLUMNS-GAP\relax]{\sffamily\small #1\hfill #2}\fi}
\newcount\vol@col \newcount\vol@row \newcount\vol@depth \newcount\vol@i \newcount\vol@j
\newif\ifvol@firstband
\def\vol@group{}\def\vol@nextgroup{}
\renewcommand\vol@cell[3]{%
  \ifx\vol@nextgroup\vol@group\else
    \ifnum\vol@col=COLUMNS\relax\vol@band\fi
    \advance\vol@col by 1\relax\vol@row=0\relax\let\vol@group\vol@nextgroup
  \fi
  \advance\vol@row by 1\relax
  \expandafter\def\csname vol@c@\the\vol@col @\the\vol@row\endcsname{%
    \hyperlink{#3}{\vol@fit{#1}{#2}}}%
  \ifnum\vol@row>\vol@depth\relax\vol@depth=\vol@row\relax\fi
  \ignorespaces}
\newcommand\vol@band{%
  \ifnum\vol@col>0\relax
    \ifvol@firstband\vol@firstbandfalse\else\par\penalty0\addvspace{BANDGAP}\fi
    \vol@i=0\relax\vol@rows\par
    \vol@col=0\relax\vol@depth=0\relax\def\vol@group{}%
  \fi}
\newcommand\vol@rows{%
  \ifnum\vol@i<\vol@depth\relax
    \advance\vol@i by 1\relax
    \ifnum\vol@i>1\relax\par\nobreak\fi
    \noindent\vol@j=0\relax\vol@cols
    \expandafter\vol@rows
  \fi}
\newcommand\vol@cols{%
  \ifnum\vol@j<\vol@col\relax
    \advance\vol@j by 1\relax
    \makebox[\dimexpr\textwidth/COLUMNS\relax]{\csname vol@c@\the\vol@j @\the\vol@i\endcsname}%
    \expandafter\let\csname vol@c@\the\vol@j @\the\vol@i\endcsname\relax
    \expandafter\vol@cols
  \fi}
\renewcommand\vol@entry[3]{\ifcsname vol@text@\vol@name\endcsname
    \vol@band\vol@gap{6pt}\tocline{0em}{0em}{\hyperlink{#3}{#1}}{\hyperlink{#3}{#2}}%
    \else\vol@cell{#1}{#2}{#3}\fi}
\renewcommand\volumecontents{{\makeatletter\setlength{\parskip}{0pt}\vol@col=0\relax\vol@depth=0\relax
  \vol@spreadfalse\vol@firstbandfalse
  \def\docmark##1{\def\vol@name{##1}\ignorespaces}%
  \def\docgroup##1{\def\vol@nextgroup{##1}\ignorespaces}%
  \def\familymark##1{\vol@band\vol@gap{7pt}\noindent{\sffamily\bfseries
    \color{parttitle}\csname vol@block@##1\endcsname}\par\nobreak\addvspace{3pt}\vol@firstbandtrue
    \def\vol@group{}}%
  \def\contentsline##1##2##3##4{\def\vol@type{##1}\ifx\vol@type\vol@document
    \vol@entry{##2}{##3}{##4}\fi}%
  \@input{\jobname.toc}\vol@band\par\penalty-10000 }}
\makeatother""".replace("BANDGAP", band_gap).replace("FITGAP", FIT_GAP).replace("COLUMNS", str(columns)).replace(
        "GAP", gap)


def point_group(stem):
    """The point group G of a record of this catalogue, its column in the contents (table_contents)."""
    return stem.split("-")[0]


def block_of(stem):
    """The block of the contents of the document `stem`: that of its point group G in volume I."""
    g = stem.split("-")[0]
    if g in names.EXCEPTIONAL:
        return "exceptional"
    if g in names.CONTINUOUS:
        return "continuous"
    return names.family_of(g)[0]


def group_document(stem, rec, known, held, ref, reports=None):
    """The LaTeX of a record's document in the volume; `known` holds the numbers of the headings of
    the conventions and `held` the stems of the volume's documents."""
    symbol = magnetic_latex.msym(rec["group"]["symbol"])
    text = magnetic_latex.body(stem, rec, reports)
    for kind in ("e", "s", "n"):
        text = text.replace(r"\label{%s:" % kind, r"\label{%s:%s:" % (stem, kind))
        text = text.replace(r"\ref{%s:" % kind, r"\ref{%s:%s:" % (stem, kind))
    text = ROTATION_LINK.sub(lambda m: r"\href{%s}" % (ROTATION_PDF_URL % (ref, m.group(1))), text)
    text = MAGNETIC_DOUBLE_LINK.sub(lambda m: r"\href{%s}" % (MAGNETIC_DOUBLE_PDF_URL % (ref, m.group(1))), text)
    text = MAGNETIC_LINK.sub(lambda m: (r"\hyperref[doc:%s]" % m.group(1)
                                        if m.group(1) in held else ""), text)
    text = V.CONVENTIONS_REF.sub(V.conventions_reference, text)
    text = conventions.link_citations(text, r"\hyperlink{ref.%s}{%s}")
    for target in re.findall(r"\\hyperref\[conv:([\d.]+)\]", text):
        if target not in known:
            raise ValueError("%s refers to section %s of the conventions, which has no heading"
                             % (stem, target))
    if re.search(r"\\href\{(?!https://)", text) or "CONVENTIONS.pdf" in text:
        raise ValueError("%s: a link to a file or a reference to CONVENTIONS.pdf is left" % stem)
    return "\n".join([r"\startdocument{%s}{\texorpdfstring{$%s$}{%s}}{$%s$}{%s}" % (
                          stem, symbol, bookmark(rec["group"]["symbol"]), symbol,
                          magnetic_latex.title_text(symbol)),
                      r"\documentcontents{%s}" % stem, text])


def bookmark(symbol):
    """The text of a group in the outline: D_4h(D_4) -> D4h(D4), O_h1' -> Oh1'."""
    return V.bookmark(symbol.replace("'", r"\unichar{8242}"))


def render():
    """The LaTeX of the volume, and no files of figures ({}): the contents list the documents
    without figures, in a table by point group (table_contents)."""
    stems = built()
    held = set(stems)
    # Rotation's conventions as Rotation's build sets them: its catalogue and its registry
    names.use_catalogue("rotation")
    notation.activate(ROTATION_RECORDS)
    try:
        rotation_conventions, known = DV.conventions_document(
            names.path("CONVENTIONS.md"), CONVENTIONS_DOCS[0], ROTATION_CONVENTIONS_ENTRY)
    finally:
        names.use_catalogue("magnetic")
        notation.activate(magnetic_notation.records())
    reports = []
    magnetic_conventions, known_magnetic = DV.conventions_document(
        names.path("CONVENTIONS.md"), CONVENTIONS_DOCS[1], MAGNETIC_CONVENTIONS_ENTRY, reports)
    known |= known_magnetic
    parts = [r"\pdfinfoomitdate=1", r"\pdftrailerid{}", r"\pdfsuppressptexinfo=-1",
             r"\documentclass[10pt,a4paper]{article}", style.current(), macros(), latex.MACROS,
             conventions.MACROS, V.MACROS, BLOCK_MACROS, V.TITLE_PACKAGES,
             table_contents(),
             r"\expandafter\def\csname vol@text@%s\endcsname{}" % CONVENTIONS_DOCS[1],
             r"\hypersetup{pdftitle={%s},pdfsubject={%s}}"
             % (style.TITLES[names.CATALOGUE], SUBJECT),
             r"\begin{document}", V.title_sheet(style.VOLUMES[names.CATALOGUE])]
    parts += [r"\clearpage\pagestyle{plain}\pdfbookmark[0]{Contents}{contents}",
              r"\begin{center}{\LARGE\sffamily\bfseries\color{parttitle}Contents}\end{center}",
              r"\volumecontents", r"\clearpage\pagestyle{fancy}", rotation_conventions,
              magnetic_conventions]
    ref, opened = DV.commit(), set()
    for stem in stems:
        block = block_of(stem)
        if block not in opened:
            opened.add(block)
            parts.append(r"\addtocontents{toc}{\protect\familymark{%s}}" % block)
        parts.append(r"\addtocontents{toc}{\protect\docgroup{%s}}" % point_group(stem))
        parts.append(group_document(stem, serialize.read_json(names.record_path(stem)), known,
                                    held, ref, reports))
    index = V.index_document(ref)
    parts.append(V.references_document(reports, V.cited(parts, [index])))
    parts.append(index)
    lint.lint_compendium(reports, partial=True)
    return "\n".join(parts + [r"\end{document}"]) + "\n", {}


def compile_volume(tex, out, files=()):
    """Compile the volume as Double's is compiled, the labels of both files of conventions required
    at their headings."""
    saved = DV.CONVENTIONS_DOCS
    DV.CONVENTIONS_DOCS = CONVENTIONS_DOCS
    try:
        return DV.compile_volume(tex, out, files)
    finally:
        DV.CONVENTIONS_DOCS = saved


def run(args):
    out = os.path.abspath(args.out or OUT)
    tex, figures = render()
    runs = compile_volume(tex, out, figures)
    print("%s (%d runs)" % (out, runs))
