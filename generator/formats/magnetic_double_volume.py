r"""The volume of the Magnetic double catalogue: Rotation's conventions and the catalogue's, the documents of its
records, the references that it cites and the index of notation as one PDF:

    python3 -B -m generator.build volume --catalogue magnetic-double [--out PATH]
                                              (PATH by default point-group-atlas-magnetic-double.pdf)

It is set as volume III's is (magnetic_volume.py, whose layout it takes): a title sheet, the contents as a table of the
documents by point group (magnetic_volume.table_contents), Rotation's CONVENTIONS.md (sections 0 to 19) in Rotation's registry, the catalogue's CONVENTIONS.md (sections 40 and up),
the documents, the references that the volume cites (volume.cited) and the index of notation in the catalogue's
registry.  The documents are those of the records built, in the order of the volume's file on the site (built, BLOCKS):
the preimages in the order of the catalogue (names.MAGNETIC_DOUBLE_NAMES), grouped in the contents by the block of G in
volume I, the preimages over one G in one column, then the sections, one to a column, (names.MAGNETIC_DOUBLE_SECTIONS) as a block of their own after the continuous groups, under
the mark of volume II's (double_volume.BLOCKS), as volume II has them.  A link to another document of the catalogue leads to it in the
volume and is dropped when the volume does not hold it; a link to a document of volumes I to III leads to its PDF in the
repository on GitHub, at the commit of the title sheet.  A citation of sections 20 to 39, which the files of conventions
of volumes II and III hold, links that file on GitHub at the same commit, and so does a row of the index of notation
that names one (conventions.index_tex).
"""
import os
import re

from .. import names, serialize
from . import conventions, double_volume as DV, latex, lint, magnetic_double_latex as MDL
from . import magnetic_double_notation, magnetic_volume as MV, notation, style
from . import volume as V

ROTATION_RECORDS = DV.ROTATION_RECORDS
OUT = "point-group-atlas-magnetic-double.pdf"
SUBJECT = ("Point Group Atlas, volume IV: the conventions, the documents of the 309 magnetic double point groups, "
           "the references and the index of notation")
CONVENTIONS_DOCS = ("conventions", "conventionsmagneticdouble")
ROTATION_CONVENTIONS_ENTRY = "Conventions of the point groups"
OWN_CONVENTIONS_ENTRY = "Conventions of the magnetic double point groups"
OWN_LINK = re.compile(r"\\href\{([\w-]+)\.pdf\}")
OTHER_LINK = re.compile(r"\\href\{\.\./\.\./\.\./(rotation|double|magnetic)/data/pdf/([\w-]+)\.pdf\}")
OTHER_PDF_URL = V.REPOSITORY + "/blob/%s/%s/data/pdf/%s.pdf"
CONVENTIONS_URL = V.REPOSITORY + "/blob/%s/%s/CONVENTIONS.pdf"


def macros():
    rotation = notation.macros(ROTATION_RECORDS)
    own = notation.macros(tuple(magnetic_double_notation.records()))
    have = set(rotation.split("\n"))
    return "\n".join([rotation] + [line for line in own.split("\n") if line not in have])


# The blocks of the contents in their order: those of volume I (volume.BLOCKS) for the preimages, then the sections after
# the continuous groups, under the label of volume II's (double_volume.BLOCKS).
BLOCKS = dict([(f, V.BLOCKS[f]) for f in V.FAMILIES] + [(key, V.BLOCKS[key]) for key in ("exceptional", "continuous")]
              + [("sections", DV.BLOCKS["sections"])])
BLOCK_MACROS = "\n".join([r"\makeatletter"] + [
    r"\expandafter\def\csname vol@block@%s\endcsname{%s}" % (key, label)
    for key, label in BLOCKS.items()] + [r"\makeatother"])


def built():
    """The stems of the records in magnetic-double/data/json/, in the order of the volume: block by block (BLOCKS), each
    in the order of the catalogue, which puts the sections in the order of their images in volume III."""
    have = {f[:-5] for f in os.listdir(names.path(names.RECORDS_DIR)) if f.endswith(".json")}
    out = [s for s in names.MAGNETIC_DOUBLE_NAMES if s in have]
    if set(out) != have:
        raise ValueError("records outside the catalogue: %s" % ", ".join(sorted(have - set(out))))
    rank = {key: k for k, key in enumerate(BLOCKS)}
    return sorted(out, key=lambda s: rank[block_of(s)])


def block_of(stem):
    """The block of the contents of a document: the sections' for a section record, else that of the point group G of
    its magnetic group in volume I."""
    if stem in names.MAGNETIC_DOUBLE_SECTIONS:
        return "sections"
    return MV.block_of(stem[1:])


def point_group(stem):
    """The column of a document in the contents (magnetic_volume.table_contents): the point group G of a preimage's
    magnetic group, and for a section record the record itself, so that the sections stand one to a column."""
    return stem if stem in names.MAGNETIC_DOUBLE_SECTIONS else MV.point_group(stem[1:])


def conventions_reference(ref):
    """A citation of the conventions in the volume: a section 0 to 19 or 40 and up to its heading in the volume, a section
    20 to 39 to the file of volume II or III on GitHub."""
    def reference(m):
        def one(n):
            k = n.group(0)
            top = int(k.split(".")[0])
            if 20 <= top < 40:
                folder = "double" if top < 30 else "magnetic"
                return r"\href{%s}{%s}" % (CONVENTIONS_URL % (ref, folder), k)
            return r"\hyperref[conv:%s]{%s}" % (k, k)
        return (m.group(1) or "Conventions, ") + m.group(2) + V.NUMBER.sub(one, m.group(3))
    return reference


def group_document(stem, rec, known, held, ref, reports=None):
    symbol = MDL.group_tex(rec)
    text = MDL.body(stem, rec, reports)
    for kind in ("e", "s", "n"):
        text = text.replace(r"\label{%s:" % kind, r"\label{%s:%s:" % (stem, kind))
        text = text.replace(r"\ref{%s:" % kind, r"\ref{%s:%s:" % (stem, kind))
    text = OTHER_LINK.sub(lambda m: r"\href{%s}" % (OTHER_PDF_URL % (ref, m.group(1), m.group(2))), text)
    text = OWN_LINK.sub(lambda m: (r"\hyperref[doc:%s]" % m.group(1) if m.group(1) in held else ""), text)
    text = V.CONVENTIONS_REF.sub(conventions_reference(ref), text)
    text = conventions.link_citations(text, r"\hyperlink{ref.%s}{%s}")
    for target in re.findall(r"\\hyperref\[conv:([\d.]+)\]", text):
        if target not in known:
            raise ValueError("%s refers to section %s of the conventions, which has no heading" % (stem, target))
    if re.search(r"\\href\{(?!https://)", text) or re.search(r"(?<!/)CONVENTIONS\.pdf", text):
        raise ValueError("%s: a link to a file or a reference to CONVENTIONS.pdf is left" % stem)
    return "\n".join([r"\startdocument{%s}{\texorpdfstring{$%s$}{%s}}{$%s$}{%s}" % (
                          stem, symbol, MV.bookmark(rec["group"]["symbol"]), symbol, MDL.title_text(symbol)),
                      r"\documentcontents{%s}" % stem, text])


def render():
    stems = built()
    held = set(stems)
    names.use_catalogue("rotation")
    notation.activate(ROTATION_RECORDS)
    try:
        rotation_conventions, known = DV.conventions_document(
            names.path("CONVENTIONS.md"), CONVENTIONS_DOCS[0], ROTATION_CONVENTIONS_ENTRY)
    finally:
        names.use_catalogue("magnetic-double")
        notation.activate(magnetic_double_notation.records())
    reports = []
    own_conventions, known_own = DV.conventions_document(
        names.path("CONVENTIONS.md"), CONVENTIONS_DOCS[1], OWN_CONVENTIONS_ENTRY, reports)
    known |= known_own
    ref = DV.commit()
    # the citations of sections 20 to 39 in the catalogue's conventions: the files of volumes II and III on GitHub
    own_conventions = re.sub(r"\\hyperref\[conv:((?:2|3)\d(?:\.\d+)*)\]\{([^{}]*)\}",
                             lambda m: r"\href{%s}{%s}" % (CONVENTIONS_URL % (
                                 ref, "double" if m.group(1).startswith("2") else "magnetic"), m.group(2)),
                             own_conventions)
    parts = [r"\pdfinfoomitdate=1", r"\pdftrailerid{}", r"\pdfsuppressptexinfo=-1",
             r"\documentclass[10pt,a4paper]{article}", style.current(), macros(), latex.MACROS,
             conventions.MACROS, V.MACROS, BLOCK_MACROS, V.TITLE_PACKAGES,
             MV.table_contents(),
             r"\expandafter\def\csname vol@text@%s\endcsname{}" % CONVENTIONS_DOCS[1],
             r"\hypersetup{pdftitle={%s},pdfsubject={%s}}" % (style.TITLES[names.CATALOGUE], SUBJECT),
             r"\begin{document}", V.title_sheet(style.VOLUMES[names.CATALOGUE])]
    parts += [r"\clearpage\pagestyle{plain}\pdfbookmark[0]{Contents}{contents}",
              r"\begin{center}{\LARGE\sffamily\bfseries\color{parttitle}Contents}\end{center}",
              r"\volumecontents", r"\clearpage\pagestyle{fancy}", rotation_conventions, own_conventions]
    opened = set()
    for stem in stems:
        block = block_of(stem)
        if block not in opened:
            opened.add(block)
            parts.append(r"\addtocontents{toc}{\protect\familymark{%s}}" % block)
        parts.append(r"\addtocontents{toc}{\protect\docgroup{%s}}" % point_group(stem))
        parts.append(group_document(stem, serialize.read_json(names.record_path(stem)), known, held, ref, reports))
    index = V.index_document(ref)
    parts.append(V.references_document(reports, V.cited(parts, [index])))
    parts.append(index)
    lint.lint_compendium(reports, partial=True)
    return "\n".join(parts + [r"\end{document}"]) + "\n", {}


def compile_volume(tex, out, files=()):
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
