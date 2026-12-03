r"""The widths that TeX gives the labels of the irreps and corepresentations in a matrix of
products, as pdflatex sets them, kept in generator/data/label_widths.json, so that the PDF and
the site decide the form of a group's products from the same numbers on every machine
(representations.products_form):

    python3 -B -m generator.build widths

collects the labels of the products of every finite record of the four catalogues present (the
rows and columns of their matrices), measures them in one pdflatex run in the documents' preamble
and writes the file (2 s).  The formats stage only reads it, and a label without a width stops it.

A product is a sum of labels, and TeX sets it as the sum of their widths and of three constants
that the file also holds: PLUS for each \oplus with the spaces around it, BRACES for the braces of
an antisymmetric part, and TIMES[n] for a multiplicity n with its thin space (exact over the
12,978 products of the four volumes, round 8a).  A line that opens with its \oplus, the second
line of a long sum (representations.matrix_cell), is PLUS wider than its terms.  Each width is in
scaled points (sp, 65536 to the pt), at \small in math mode, as a cell of the matrix sets it, so
that a measurement repeats exactly with the same TeX installation; the file names that
installation (its banner).
"""
import os
import re
import subprocess
import tempfile

from .. import names, serialize

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(HERE, "data", "label_widths.json")
SP = 65536
# the label that measure() puts beside the constants' signs; any label gives the same constants
PROBE = r"\irr{a}"
MULTIPLICITIES = tuple(range(2, 13))
_loaded = None


def load():
    global _loaded
    if _loaded is None:
        _loaded = serialize.read_json(PATH)
    return _loaded


def label(tex):
    """The width (sp) of a label."""
    widths = load()["labels"]
    if tex not in widths:
        raise ValueError("no width for the label %s in generator/data/label_widths.json: "
                         "run python3 -B -m generator.build widths" % tex)
    return widths[tex]


def terms(parts, label_of):
    """The width (sp) of a product, its terms [(id, multiplicity, braced)] with label_of(id) the
    label of an id: the labels, PLUS between two terms, BRACES for a braced term and TIMES[n] for
    a multiplicity n above 1."""
    data = load()
    total = data["plus"] * (len(parts) - 1)
    for i, n, braced in parts:
        total += label(label_of(i)) + (data["braces"] if braced else 0)
        if n != 1:
            total += data["times"][str(n)]
    return total


def preamble():
    """The preamble of the documents, up to \\begin{document}, in which measure() sets the labels."""
    from . import latex, notation, style
    return "\n".join([r"\documentclass[10pt,a4paper]{article}", style.current(), notation.MACROS,
                      latex.MACROS])


def measure(labels):
    """{label: width (sp)} for each label, and the constants plus, braces and times, from one
    pdflatex run in the documents' preamble (\\small, math mode)."""
    probes = [("L", k, t) for k, t in enumerate(labels)]
    probes += [("P", 0, PROBE), ("Q", 0, r"%s\oplus %s" % (PROBE, PROBE)),
               ("B", 0, r"\{%s\}" % PROBE)]
    probes += [("T", n, r"%d\,%s" % (n, PROBE)) for n in MULTIPLICITIES]
    body = [r"\setbox0\hbox{\small$%s$}\typeout{W:%s:%d=\number\wd0}" % (t, kind, k)
            for kind, k, t in probes]
    tex = "%s\n\\begin{document}\n%s\n\\end{document}\n" % (preamble(), "\n".join(body))
    with tempfile.TemporaryDirectory() as work:
        with open(os.path.join(work, "w.tex"), "w", encoding="utf-8") as fh:
            fh.write(tex)
        run = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                              "-draftmode", "w.tex"], cwd=work, stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        with open(os.path.join(work, "w.log"), encoding="latin-1") as fh:
            log = fh.read()
    if run.returncode:
        raise RuntimeError("pdflatex failed on the labels\n%s" % log[-2000:])
    found = {(kind, int(k)): int(w) for kind, k, w in re.findall(r"^W:([LPQBT]):(\d+)=(-?\d+)$",
                                                                 log, re.M)}
    probe = found[("P", 0)]
    banner = log.splitlines()[0]
    return {"tex": banner.split("(preloaded")[0].strip(), "unit": "sp at \\small, math mode",
            "plus": found[("Q", 0)] - 2 * probe, "braces": found[("B", 0)] - probe,
            "times": {str(n): found[("T", n)] - probe for n in MULTIPLICITIES},
            "labels": {t: found[("L", k)] for k, t in enumerate(labels)}}


def products_labels(catalogue):
    """The labels of the rows and columns of the products of every finite record of a catalogue
    present: the irreps of volumes I and II (volume II's with the vector irreps it lists), the
    corepresentations of volume III, and volume IV's of its products with a spinor factor."""
    from . import present, registry
    names.use_catalogue(catalogue)
    registry()
    out = set()
    if catalogue == "rotation":
        from . import latex
        for n in names.FINITE:
            rec = serialize.read_json(names.record_path(n))
            D = latex.Document(rec, rec["subgroup_lattice"], n)
            out.update(D.irrep_id(i) for i in D.irrep_order)
        return out
    for n in present():
        rec = serialize.read_json(names.record_path(n))
        if catalogue == "double" and rec["schema"] != names.DOUBLE_CONTINUOUS_TAG:
            from . import double_latex
            D = double_latex.Doc(rec, n)
            out.update(D.irrep_id(i) for i in D.irrep_order)
        elif catalogue == "magnetic" and rec["schema"] != names.MAGNETIC_CONTINUOUS_TAG:
            from . import magnetic_latex
            D = magnetic_latex.Doc(rec, n)
            out.update(D.corep_label(c) for c in D.coreps)
        elif catalogue == "magnetic-double" and rec["schema"] not in (
                names.MAGNETIC_DOUBLE_CONTINUOUS_TAG, names.MAGNETIC_DOUBLE_SECTION_TAG):
            from . import magnetic_double_latex
            D = magnetic_double_latex.Doc(rec, n)
            out.update(D.label(i) for i in rec["fusion"]["corepresentations"])
    return out


def run(args):
    """The stage widths: the labels of the four catalogues present (products_labels) and the sign
    of the corner, \\irrprod, written to PATH."""
    labels = {r"\irrprod"}
    for catalogue in names.CATALOGUES:
        if os.path.isdir(names.repository_path("%s/%s" % (catalogue, names.RECORDS_DIR))):
            labels |= products_labels(catalogue)
    names.use_catalogue("rotation")
    from . import registry
    registry()
    serialize.write_json(PATH, measure(sorted(labels)))
    print("%d labels' widths written to %s" % (len(labels), PATH))
