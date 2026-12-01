r"""A record of the Magnetic double catalogue as a LaTeX document: magnetic-double/data/latex/<2M>.tex.

A magnetic double point group 2M is the preimage in Pin^-(3)1' of a magnetic point group M of volume III, of magnetic
type II or III (magnetic-double/CONVENTIONS.md, sections 40 to 48).  Its document has the parts of a document of volume
III, each section about the spinor corepresentations, and it leaves to the documents of M (volume III) and of 2G and 2H
(volume II) the data that their records hold, which it links: The group (Names and structure, and Symmetry operations,
the classes of 2G with their signs and the order, inverse and square of the antiunitary elements under the law of
section 40.2), Representations (the spinor irreps of 2H with the corepresentations they form, the corepresentation
table, the matrices N, the symmetrized powers, the products with a spinor factor and their Clebsch-Gordan coefficients),
Subgroups (Subgroup lattice, the preimages and sections of 2M, and Descent of symmetry, the splitting table of the
spinor corepresentations of 2G1') and Angular momentum (Subduction from Pin^-(3)1', the multiplicities of the spinor
corepresentations for half-integer J <= TWOJ_SHOWN/2).  Volume III's part Tensors has no counterpart: an element of 2M
acts on vectors, tensors and functions of the directions as its image in M does (section 40.5), so Names and structure
names the document of M that sets them.

A section record (section 47) has a short document: its identification, its lift bits, and the document of M that sets
its corepresentations.

A value of a document is a field of the record, or a value of a record that the record points to, which the document
takes unchanged; what follows by a rule is a field of the record too.  A citation of the conventions names the one set
of files numbered as one: sections 0 to 19 link to the file of the point groups, 20 to 29 to that of the double point
groups, 30 to 39 to that of the magnetic point groups and 40 and up to this catalogue's (link_conventions)."""
import re
from collections import Counter

from .. import names
from ..tables import irrep_symbols
from . import hasse
from . import latex as L
from . import magnetic_latex as ML
from . import representations as R
from .double_latex import follow, half_frac, record_of, target
from .subgroups import gray_letter, lattice_diagram, row_gives, also_gives
from .typeset import (CONSTANTS, ROTATION_PDF, SNAKE_MIN_ROWS, SNAKE_OFF, TEXT_WIDTH, TIGHT_MARGIN, TIGHT_TABCOLSEP,
                      abstract_type, label_width, labels_width, listed, mathify, multiple, row_end, snake_mark)

# The parent, the group Pin^-(3)1' (CONVENTIONS.md section 40.1), and its text in the outline of a PDF.
PARENT, PARENT_TEXT = r"\grp{Pin^{-}(3)1'}", r"Pin\unichar{8315}(3)1\unichar{8242}"
# The documents of the other volumes, relative to magnetic-double/data/pdf/.
DOUBLE_PDF = "../../../double/data/pdf/%s.pdf"
MAGNETIC_PDF = "../../../magnetic/data/pdf/%s.pdf"
CONVENTIONS_PDF = {0: "../../../rotation/CONVENTIONS.pdf", 20: "../../../double/CONVENTIONS.pdf",
                   30: "../../../magnetic/CONVENTIONS.pdf", 40: "../../CONVENTIONS.pdf"}
# The multiplicities of the spinor corepresentations in D^(J,p), 2J <= TWOJ_SHOWN (the record's).
TWOJ_SHOWN = 13
COMPLEX_CONJUGATE = ML.COMPLEX_CONJUGATE.replace("section 4.3", "section 4.3")


# GAP's names in the abstract types of the groups (double_latex's, with the quasidihedral group QD_n and GL(2,q))
ABSTRACT_TOKEN = re.compile(r"[SG]L\(2,\d+\)|Dih\(\d+\)|[A-Za-z]+_\d+| x | : | \. | = |\(|\)")


def md_abstract_type(s):
    r"""An abstract group in the notation of section 2.2, in sans-serif (CONVENTIONS.md sections 20.4 and 40.5):
    double_latex.abstract_type, with QD_16 -> \grp{QD_{16}} and GL(2,3) -> \GL{3}."""
    from . import double_latex
    tokens = ABSTRACT_TOKEN.findall(str(s))
    if "".join(tokens) != str(s):
        raise ValueError("abstract type %r: unread characters" % s)
    out = []
    for t in tokens:
        gl = re.fullmatch(r"GL\(2,(\d+)\)", t)
        qd = re.fullmatch(r"QD_(\d+)", t)
        if gl:
            out.append(r"\GL{%s}" % gl.group(1))
        elif qd:
            out.append(r"\grp{QD_{%s}}" % qd.group(1))
        else:
            out.append(double_latex.abstract_type(t))
    return "".join(out)


def node_tex(symbol):
    """The symbol of a node of the subgroup lattice in math mode, the mark b of a second class of sections after it."""
    if symbol.endswith("b"):
        return msym(symbol[:-1]) + r"\secondclass"
    return msym(symbol)


def bar_display(display):
    r"""A class display of volume II with its bars as the command of the notation: 2\bar{C}_{3} -> 2\barred{C}_{3}
    (double_latex)."""
    return str(display).replace(r"\bar{", r"\barred{")


def msym(s):
    """A symbol of the catalogue or of volume III in math mode (magnetic_latex.msym), the prefix 2 kept."""
    return ML.msym(s)


def double_linked(stem):
    """A preimage or a section of volume II by its record, linked to its document."""
    rec = record_of("double", stem)
    from .double_latex import pgrp
    return r"\href{%s}{$%s$}" % (DOUBLE_PDF % stem, pgrp(rec["group"]["symbol"]))


def magnetic_linked(stem):
    """A record of volume III, linked to its document."""
    rec = record_of("magnetic", stem)
    return r"\href{%s}{$%s$}" % (MAGNETIC_PDF % stem, msym(rec["group"]["symbol"]))


def own_linked(stem, symbol):
    """A record of this catalogue, linked to its document when the catalogue holds it."""
    tex = "$%s$" % msym(symbol)
    return r"\href{%s.pdf}{%s}" % (stem, tex) if stem in names.MAGNETIC_DOUBLE_NAMES else tex


def section_of(stem, title):
    """The section `title` of the document of a record of volume II, by its title and linked group."""
    return r"the section %s of the document of %s" % (title, double_linked(stem))


class Doc(L.Document):
    """A document of Magnetic double: the record, the records it names (M of volume III, 2G and 2H of volume II, G and
    H of volume I), the irrep displays of 2H (spinor) and of H (vector), and the corepresentations."""

    catalogue = "magnetic-double"

    def __init__(self, rec, name):
        g = rec["group"]
        self.stored = rec
        self.section_record = rec["schema"] == names.MAGNETIC_DOUBLE_SECTION_TAG
        self.M = target(g["image"] if self.section_record else g["cover_of"])[1]
        self.M3 = record_of("magnetic", self.M)
        self.grey = self.M3["group"]["magnetic_type"] == "II"
        g3 = self.M3["group"]
        self.Gstem = target(g3["G"])[1]
        self.Hstem = self.Gstem if self.grey else target(g3["H"])[1]
        self.Grot, self.Hrot = record_of("rotation", self.Gstem), record_of("rotation", self.Hstem)
        if self.section_record:
            values = {k: rec[k] for k in rec}
            super().__init__(values, None, name)
            self.sym = msym(g["symbol"][:-1]) + r"\secondclass" if g["symbol"].endswith("b") else msym(g["symbol"])
            return
        self.G2 = names.preimage_stem(self.Gstem)
        self.H2 = names.preimage_stem(self.Hstem)
        self.G2rec, self.H2rec = record_of("double", self.G2), record_of("double", self.H2)
        values = {k: rec[k] for k in rec}
        values["character_table"] = self.H2rec["character_table"]
        super().__init__(values, None, name)
        self.sym = msym(g["symbol"])
        self.Msym = msym(g3["symbol"])
        self.G2sym, self.H2sym = L.grp("2" + names.schoenflies_of(self.Gstem)), L.grp("2" + names.schoenflies_of(
            self.Hstem))
        self.Gsym, self.Hsym = L.grp(names.schoenflies_of(self.Gstem)), L.grp(names.schoenflies_of(self.Hstem))
        # the displays of the vector irreps of H (M's corepresentations) and of the spinor irreps of 2G (the splitting
        # table) beside those of 2H
        for ir in self.Hrot["character_table"]["irreps"] + self.G2rec["character_table"]["irreps"]:
            self.display.setdefault(ir["id"], ir["display"])
        self.hclass = {c["id"]: bar_display(c["display"]) for c in self.H2rec["character_table"]["classes"]}
        self.gclass = {c["id"]: bar_display(c["display"]) for c in self.G2rec["character_table"]["classes"]}
        self.coreps = rec["corepresentations"]
        self.vector = self.M3["corepresentations"]
        self.corep_of = {}
        for c in self.vector + self.coreps:
            self.corep_of[c["irrep"]] = c
            if c.get("partner"):
                self.corep_of[c["partner"]] = c
        self.spinor_ids = {c["irrep"] for c in self.coreps}

    def corep_label(self, c):
        """The label of a corepresentation by its irreps (CONVENTIONS.md sections 32.3 and 42.3)."""
        first = self.irrep_id(c["irrep"])
        if c["case"] == "b":
            return first + r"\," + first
        if c["case"] == "c":
            return first + r"\," + self.irrep_id(c["partner"])
        return first

    def label(self, i):
        return self.corep_label(self.corep_of[i])

    def half_frac(self, two):
        """A number given by its double, a half-integer as volume II writes it (double_latex.half_frac)."""
        return half_frac(two)


# ---------------------------------------------------------------- The group: Names and structure
ROWS = (("symbol", "magnetic_type", "cover_of", "G", "H", "node"),
        ("abstract_type", "gap_smallgroup_id"),
        ("normalizer", "centralizer"),
        ("hermann_mauguin",))


def section_identification(D):
    """The table of the record's group block, then the sentences that read it."""
    g = D.stored["group"]
    D.section("Names and structure", "sections 2, 20.4, 30.4 and 40.5" if not D.section_record
              else "sections 2, 27 and 47")
    if D.section_record:
        return section_identification_of_section(D)
    cells = []
    for theme in ROWS:
        rows = []
        for k in theme:
            if k not in g or k == "node":
                continue
            v = g[k]
            if k == "symbol":
                cell = "$%s$" % D.sym
            elif k == "magnetic_type":
                cell = v
            elif k == "cover_of":
                cell = magnetic_linked(D.M)
            elif k == "G":
                cell = double_linked(D.G2)
            elif k == "H":
                node = D.G2rec["subgroup_lattice"]["nodes"]
                nd = next(n for n in node if n["id"] == g["node"])
                cell = double_linked(D.H2) + ", index %d" % nd["index"]
            elif k == "abstract_type":
                cell = "$%s$" % md_abstract_type(follow(v) if v.startswith("double/") else v)
            elif k == "gap_smallgroup_id":
                v = follow(v) if isinstance(v, str) else v
                cell = "[%s]" % ", ".join(str(x) for x in v)
            elif k in ("normalizer", "centralizer"):
                cell = group_cells(v, k)
            elif k == "hermann_mauguin":
                cell = r"$\dmark%s$" % ML.hm_magnetic(v[2:], D.Gstem, D.grey)[1:-1]
            rows.append((k, cell))
        if rows:
            cells.append(rows)
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % SNAKE_OFF)
    for i, rows in enumerate(cells):
        if i:
            D.w(r"\midrule")
        for k, cell in rows:
            D.w(r"%s & %s\\" % (L.code(k), cell))
    D.w(r"\bottomrule\end{longtable}}")
    out = []
    if D.grey:
        out.append(r"The field \texttt{magnetic\symbol{95}type} is II, so $%s$ contains the elements of $%s$ and their "
                   r"products with time reversal $\varTheta$, whose square is $\elt{\barred{E}}$ (CONVENTIONS.pdf, "
                   r"section 40.1)." % (D.sym, D.G2sym))
    else:
        out.append(r"The field \texttt{magnetic\symbol{95}type} is III, so $%s$ contains the elements of $%s$ and the "
                   r"products of time reversal $\varTheta$ with the other elements of $%s$ (CONVENTIONS.pdf, "
                   r"section 40.1)." % (D.sym, D.H2sym, D.G2sym))
    out.append(r"The field \texttt{cover\symbol{95}of} names the magnetic group %s that it covers, and %s "
               r"(CONVENTIONS.pdf, section 40.4)." % (
                   magnetic_linked(D.M), r"\texttt{G} names the preimage of its group" if D.grey
                   else r"\texttt{G} and \texttt{H} name the preimages of its groups"))
    out.append(r"The fields \texttt{normalizer} and \texttt{centralizer} are taken in $%s$." % PARENT)
    out.append(r"An element of $%s$ acts on vectors, tensors and the functions of the directions as its image in $%s$ "
               r"does (CONVENTIONS.pdf, section 40.5). The document of %s sets its images, tensor properties, "
               r"multipoles and invariants." % (D.sym, D.Msym, magnetic_linked(D.M)))
    D.w(" ".join(out))


def symbol_linked(symbol):
    """A group of this catalogue by its symbol, linked to the document of its record when the catalogue holds one, as
    volumes II and III link their normalizers: 2D_6h1' -> 2D6h-1p, 2C_i1' -> 2S2-1p, 2O(3)1' -> 2O3-1p."""
    stem = "2" + ML.stem_of(symbol[1:]) if symbol.startswith("2") else ML.stem_of(symbol)
    return own_linked(stem, symbol)


def group_cells(v, key):
    """The cell of a normalizer or a centralizer: its symbol, linked to its document, with its index (in the normalizer)
    when finite."""
    if key == "normalizer":
        return symbol_linked(v["symbol"]) + (", index %d" % v["index"] if isinstance(v["index"], int) else "")
    return symbol_linked(v["symbol"]) + (", index %d in the normalizer" % v["normalizer_index"]
                                         if isinstance(v["normalizer_index"], int) else "")


def section_identification_of_section(D):
    """A section record: its group block and lift bits, the image whose corepresentations it holds."""
    g = D.stored["group"]
    rows = [[("symbol", "$%s$" % D.sym), ("magnetic_type", g["magnetic_type"]),
             ("image", magnetic_linked(D.M)),
             ("section_of", own_linked(target(g["section_of"])[1], "2" + D.M3["group"]["symbol"]))],
            [("normalizer", group_cells(g["normalizer"], "normalizer")),
             ("centralizer", group_cells(g["centralizer"], "centralizer"))],
            [("hermann_mauguin", ML.hm_magnetic(g["hermann_mauguin"].rstrip("b"), D.Gstem, False)[:-1] + (
                r"\secondclass$" if g["hermann_mauguin"].endswith("b") else "$"))]]
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % SNAKE_OFF)
    for i, theme in enumerate(rows):
        if i:
            D.w(r"\midrule")
        for k, cell in theme:
            D.w(r"%s & %s\\" % (L.code(k), cell))
    D.w(r"\bottomrule\end{longtable}}")
    items = D.Grot["elements"]["items"]
    bits = D.stored["elements"]["lift_bits"]
    D.w(r"In this document, $%s$ is a section over %s in $%s$, a subgroup of its preimage that meets "
        r"$\{\elt{E}, \elt{\barred{E}}\}$ in $\elt{E}$ alone (CONVENTIONS.pdf, section 47). The covering map carries it one "
        r"to one onto %s, so its corepresentations are those of %s." % (
            D.sym, magnetic_linked(D.M), PARENT, magnetic_linked(D.M), magnetic_linked(D.M))
        + r" Its element over the element of index $k$ of %s is labeled $(g, b(g))$, with the bits $b(g) = %s$ in the "
          r"order of $k$, the least bits of its class." % (L.rotation_linked(D.Gstem), ", ".join(str(b) for b in bits))
        + r" The fields \texttt{normalizer} and \texttt{centralizer} are taken in $%s$. The centralizer is that of the "
          r"preimage, and the normalizer the half of the preimage's that carries the section to itself (CONVENTIONS.pdf, "
          r"section 47)." % PARENT)


# ---------------------------------------------------------------- The group: Symmetry operations
def section_operations(D):
    """The classes of 2G with the signs of the elements of 2M over them (magnetic type III), and the order, the classes of
    the inverse and of the square of each antiunitary element under the law of section 40.2; the representative."""
    if D.section_record:
        return
    D.section("Symmetry operations", "sections 21, 22, 30.1 and 40.2")
    au = {c["class"]: c for c in D.stored["antiunitary_classes"]}
    G2 = D.G2rec
    items = G2["elements"]["items"]
    out = [D.define("element.label", "index.label.t")
           + r"An element of $%s$ is a pair $(x, t)$ of an element $x$ of $%s$, its label, and $t = 1$ for an "
             r"antiunitary element, the product of time reversal and $x$ (CONVENTIONS.pdf, section 40.2)." % (
                 D.sym, D.G2sym),
           r"Two elements multiply as their labels do in %s, with the factor $\elt{\barred{E}}$ when both are "
           r"antiunitary." % section_of(D.G2, "Symmetry operations")]
    out[-1] += " " + D.define("head.order.element", "head.inverse.class", "head.square.class", "head.ambivalent").strip()
    if D.grey:
        out.append(r"Each label occurs with both values of $t$. A row is a class of $%s$. A row gives the order of the "
                   r"antiunitary elements of its labels (ord), the classes of their inverses and of their squares, and "
                   r"whether each of them is conjugate to its inverse (ambivalent). The unitary elements are those of "
                   r"$%s$." % (D.G2sym, D.G2sym))
    else:
        rep = items[D.stored["representative"]]
        out.append(r"A row is a class of $%s$. A row gives the indices $k$ of its elements and the sign $\theta$ of the "
                     r"elements of $%s$ over them, $-1$ for the antiunitary ones." % (D.G2sym, D.sym))
        out.append(r"For an antiunitary class it also gives the order of its elements (ord), the classes of the labels "
                   r"of their inverses and of their squares, and whether each of them is conjugate to its inverse "
                   r"(ambivalent). The unitary elements are those of $%s$." % D.H2sym)
        out.append(r"The antiunitary representative $\elt{a}$ of the corepresentations (\texttt{representative}) has "
                   r"the label of index %d (CONVENTIONS.pdf, section 42.1)." % D.stored["representative"])
        frame = follow(D.stored["frame"])["matrix"]
        if ML.identity(frame):
            out.append(r"The frame of %s (\texttt{frame}) is the identity, so the elements of the record of $%s$ are "
                       r"those of $%s$ with the same matrices." % (magnetic_linked(D.M), D.H2sym, D.G2sym))
        else:
            out.append(D.define("matrix.frame") + r"The frame of %s (\texttt{frame}) is the rotation $F = %s$, which "
                       r"with its lift to $\grp{SU(2)}$ carries the elements of the record of $%s$ to their images in "
                       r"$%s$ (CONVENTIONS.pdf, section 40.4)." % (magnetic_linked(D.M), D.display_matrix(frame),
                                                                  D.H2sym, D.G2sym))
    D.w(" ".join(out))
    rows = []
    if D.grey:
        head = ["class", "ord", r"inverse", r"square", "ambivalent"]
        for c in G2["character_table"]["classes"]:
            a = au[c["id"]]
            rows.append([r"$\cls{%s}$" % D.gclass[c["id"]], "%d" % a["element_order"],
                         r"$\cls{%s}$" % D.gclass[a["inverse_class"]], r"$\cls{%s}$" % D.gclass[a["power_map"]],
                         "yes" if a["ambivalent"] else "no"])
        spec = "lrlll"
    else:
        head = ["class", "$k$", r"$\theta$", "ord", "inverse", "square", "ambivalent"]
        for s in D.stored["signs"]:
            a = au.get(s["class"])
            rows.append([r"$\cls{%s}$" % D.gclass[s["class"]], ", ".join(str(k) for k in s["elements"]),
                         "$%+d$" % s["sign"]] + ([
                             "%d" % a["element_order"], r"$\cls{%s}$" % D.gclass[a["inverse_class"]],
                             r"$\cls{%s}$" % D.gclass[a["power_map"]], "yes" if a["ambivalent"] else "no"]
                             if a else ["---"] * 4))
        spec = "llrrlll"
    width = labels_width([head] + rows, 6.0)
    if width <= TEXT_WIDTH:
        operations_table(D, head, rows, spec, width)
        return
    # wider than the text, with the long lists of indices of a large class: the columns in parts, each with the column
    # of the classes, as the table of the subduction from the parent is set; a list of indices wider than the text by
    # itself (2Ih(I)) goes element by element, each index with its class, in a part of its own; an element row is never
    # wrapped, and a part still wider than the text is set tight
    alone = labels_width([[head[0], head[1]]] + [[r[0], r[1]] for r in rows], 6.0) > TEXT_WIDTH
    columns = list(range(1 if not alone else 2, len(head)))
    parts, cur = [], []
    for j in columns:
        trial = cur + [j]
        if cur and labels_width([[head[0]] + [head[x] for x in trial]] + [[r[0]] + [r[x] for x in trial] for r in rows],
                                6.0) > TEXT_WIDTH:
            parts.append(cur)
            trial = [j]
        cur = trial
    parts.append(cur)
    D.w(r"The table is set in parts, each with the column class%s." % (
        r"; the indices go element by element, each with its class, in a part of their own" if alone else ""))
    for part in parts:
        h = [head[0]] + [head[x] for x in part]
        rr = [[r[0]] + [r[x] for x in part] for r in rows]
        operations_table(D, h, rr, "l" + "".join(spec[x] for x in part), labels_width([h] + rr, 6.0))
    if alone:
        cells = [[str(k), r[0]] for r, sg in zip(rows, D.stored["signs"]) for k in sg["elements"]]
        cells.sort(key=lambda c: int(c[0]))
        operations_table(D, ["$k$", "class"], cells, "rl", labels_width([["$k$", "class"]] + cells, 6.0))


def operations_table(D, head, rows, spec, width):
    """One table of the section Symmetry operations: in copies by snake_plan when it fits the text, set tight (typeset's
    TIGHT_TABCOLSEP, up to TIGHT_MARGIN into each margin) when it does not."""
    if width > TEXT_WIDTH:
        D.w(r"{\small\setlength{\tabcolsep}{%gpt}\setlength{\LTleft}{-%gpt plus 1fill}\setlength{\LTright}{-%gpt plus "
            r"1fill}\begin{longtable}{@{}%s@{}}\toprule" % (TIGHT_TABCOLSEP, TIGHT_MARGIN, TIGHT_MARGIN, spec))
    else:
        D.w(r"{\small%s\begin{longtable}{@{}%s@{}}\toprule" % (snake_mark(6.0, width), spec))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the irreps
REALITY = {1: "real", -1: "pseudoreal", 0: "complex"}


def section_irreps(D):
    """The spinor irreps of 2H, each with its indicator (magnetic type III), its case and the spinor corepresentation it
    lies in (CONVENTIONS.md sections 23 and 42)."""
    if D.section_record:
        return
    D.section("Irreducible representations", "sections 7, 23, 42.1 and 42.3")
    irreps = D.H2rec["character_table"]["irreps"]
    symbols = irrep_symbols.entry("double", D.H2) is not None
    out = [D.define("irrep.Delta")
           + r"A row is a spinor irrep $\Lambda$ of $%s$, the preimage of the subgroup of the unitary elements of $%s$, in "
             r"the order of %s." % (D.H2sym, D.Msym, section_of(D.H2, "Irreducible representations")),
           D.define("index.dimension", "index.frobenius", "head.irrep", "head.reality", "head.conjugate")
           + r"A row gives its dimension $d$, its Frobenius--Schur indicator $\fsind$, its reality and its complex "
             r"conjugate (conjugate, a dash for the others), as in that section."]
    if symbols:
        out.append(D.define("head.bilbao", "irrep.alias.gamma") + R.symbols_clause("section 23.4", spinor=True))
    if D.grey:
        out.append(D.define("head.case.corep", "head.corep")
                   + r"A row also gives the case of $\Lambda$ and the corepresentation that contains it (corep), named "
                     r"by its irreps. In magnetic type II the indicator of a spinor irrep is $-\fsind$, so a pseudoreal "
                     r"irrep alone is of case (a), two copies of a real irrep form a corepresentation of case (b), and a "
                     r"complex irrep forms one of case (c) with its conjugate.")
    else:
        out.append(D.define("head.case.corep", "head.corep")
                   + r"A row also gives the indicator $\iota$ of $\Lambda$ under the representative $\elt{a}$, its case "
                     r"and the corepresentation that contains it (corep), named by its irreps.")
        out.append(r"In case (a), $\iota = +1$ and $\Lambda$ alone forms the corepresentation. In case (b), "
                   r"$\iota = -1$ and two copies of $\Lambda$ form it. In case (c), $\iota = 0$ and $\Lambda$ forms it with "
                   r"its partner, another irrep.")
    D.w(" ".join(out))
    D.w(R.LOOSE_PAR)
    head = ["irrep"] + (["Bilbao"] if symbols else []) + [r"$d$", r"$\fsind$", "reality", "conjugate"] + (
        [] if D.grey else [r"$\iota$"]) + ["case", "corep"]
    rows = [head]
    for ir in irreps:
        c = D.corep_of[ir["id"]]
        nu = ir["frobenius_schur"]
        iota = c.get("indicator") if c["irrep"] == ir["id"] or c["case"] != "c" else 0
        rows.append(["$%s$" % D.irrep_id(ir["id"])]
                    + (R.symbol_cells(ir) if symbols else [])
                    + ["%d" % ir["dim"], "$%s$" % (("%+d" % nu) if nu else "0"), REALITY[nu],
                       "$%s$" % D.irrep_id(ir["conjugate_of"]) if ir["conjugate_of"] else "---"]
                    + ([] if D.grey else ["$%s$" % (("%+d" % iota) if iota else "0")])
                    + ["(%s)" % c["case"], "$%s$" % D.corep_label(c)])
    # the numeric columns d, nu_FS and iota right-aligned, as volumes I to III set them
    spec = "".join("r" if h in (r"$d$", r"$\fsind$", r"$\iota$") else "l" for h in head[1:])
    D.w(r"{\small%s\begin{longtable}{@{}l%s@{}}\toprule" % (snake_mark(6.0, labels_width(rows, 6.0)), spec))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the corepresentation table
def merged_display(D, column):
    return r" \cup ".join(r"\cls{%s}" % D.hclass[i] for i in column)


def section_corep_table(D):
    """The characters of the spinor corepresentations on the merged classes of 2H (CONVENTIONS.md section 43)."""
    if D.section_record:
        return
    table = D.stored["corepresentation_table"]
    D.section("Corepresentation table", "sections 22, 42.3 and 43")
    merged = (r"the union of a class and of the class of the inverses of its elements" if D.grey
              else r"the union of a class and of its image under $h \mapsto \elt{a} h^{-1} \elt{a}^{-1}$")
    D.w(r"A row is a spinor corepresentation of $%s$, named by its irreps (section~\ref{s:irreps}). A column is a merged "
        r"class of $%s$, %s. The entry of a row is the character of its corepresentation on the class, the sum of the "
        r"characters of its irreps. The rows on which $\elt{\barred{E}}$ acts as $+1$ are those of the corepresentation "
        r"table of %s, read on the elements over its classes (CONVENTIONS.pdf, section 43)." % (
            D.sym, D.H2sym, merged, magnetic_linked(D.M)))
    # the residues of 2m of the rows whose character is not real, as volume II's section Multiplicities and allowed m
    # gives them for the irreps of 2H, in a column after the classes of the last part
    residues, modulus, apart = corep_residues(D)
    if residues:
        D.w(r"The listed residues are the $2m \bmod %d$ of the kets of the irreps of a row whose character is not real (a "
            r"dash for the other rows). These residues follow %s. " % (modulus, section_of(
                D.H2, r"Multiplicities and allowed $m$"))
            + R.exchange_sentence("two rows with complex-conjugate characters",
                                  ", and these residues distinguish them" if apart else ""))
    D.w(CONSTANTS)
    columns = table["classes"]
    heads = [merged_display(D, col) for col in columns]
    cells = [[D.val(x) for x in row] for row in table["characters"]]
    # the widths as volume II estimates a preimage's characters (representations.character_width: a cos or a sin counts
    # more than its visible characters)
    widths = [max(max(R.character_width(r[j]) for r in cells), L.visible(heads[j]) + 4 * (len(columns[j]) - 1)) + 3
              for j in range(len(columns))]
    coreps = [D.corep_of[row[0]] for row in table["rows"]]
    m_head = [r"$2m \bmod %d$" % modulus] if residues else []
    m_cells = [[R.residues_text(residues[c["irrep"]]) if c["irrep"] in residues else "---"] for c in coreps]
    # the column of the residues stands after the classes of the last part, and counts in its width, as does the column
    # of the labels, headed by the group's symbol
    m_width = (max([len("2m mod %d" % modulus)] + [L.visible(m[0]) for m in m_cells]) + 3) if residues else 0
    label_w = max([L.visible(D.sym)] + [L.visible(D.corep_label(c)) for c in coreps]) + 3
    for n in range(1, len(columns) + 1):
        parts = L.chunks(list(range(len(columns))), -(-len(columns) // n))
        if all(sum(widths[j] for j in part) + label_w + (m_width if k == len(parts) - 1 else 0)
               <= R.CHARACTER_GRID_MAX_WIDTH for k, part in enumerate(parts)):
            break
    for k, part in enumerate(parts):
        last = m_head if k == len(parts) - 1 else []
        # a part whose estimate comes within TIGHT_SLACK of the limit is set tight, as the tables of matrices are
        # (typeset.TIGHT_TABCOLSEP, up to TIGHT_MARGIN into each margin): the estimate is not exact
        est = sum(widths[j] for j in part) + label_w + (m_width if last else 0)
        tight = est > R.CHARACTER_GRID_MAX_WIDTH - TIGHT_SLACK
        setting = (r"\setlength{\tabcolsep}{%gpt}\setlength{\LTleft}{-%gpt plus 1fill}\setlength{\LTright}{-%gpt plus "
                   r"1fill}" % (TIGHT_TABCOLSEP, TIGHT_MARGIN, TIGHT_MARGIN)) if tight else r"\setlength{\tabcolsep}{4pt}"
        D.w(r"{\small%s%s\begin{longtable}{@{}l%s%s@{}}\toprule" % (
            setting, SNAKE_OFF, "c" * len(part), "l" * len(last)))
        D.w(r"$%s$ & %s\\\midrule\endhead" % (D.sym, " & ".join(["$%s$" % heads[j] for j in part] + last)))
        for c, row, m in zip(coreps, cells, m_cells):
            D.w(r"$%s$ & %s\\" % (D.corep_label(c), " & ".join(["$%s$" % row[j] for j in part] + (m if last else []))))
        D.w(r"\bottomrule\end{longtable}}")


# The corepresentation table: a part whose estimated width comes within this many characters of the limit is set tight.
TIGHT_SLACK = 6


def corep_residues(D):
    """The rows of the corepresentation table whose character is not real, with the residues of 2m of the kets of their
    irreps as the record of 2H lists them (allowed_m, double/CONVENTIONS.md section 26.2): {first irrep id: residues},
    the modulus, and whether these residues distinguish the two rows of every pair of rows with complex-conjugate
    characters (magnetic_latex's corep_residues, for half-integer J)."""
    from ..exact.value import to_float
    table = D.stored["corepresentation_table"]
    am = D.H2rec["subduction_basis"]["allowed_m"]
    res = {e["irrep_id"]: e["residues"] for e in am["residues"]}
    values = [[complex(to_float(x)) for x in chars] for chars in table["characters"]]
    out, partner = {}, {}
    for row, chars in zip(table["rows"], values):
        if all(abs(z.imag) < 1e-9 for z in chars):
            continue
        out[row[0]] = sorted({q for i in row for q in res.get(i, [])})
        mate = [table["rows"][j][0] for j, other in enumerate(values)
                if all(abs(a.conjugate() - b) < 1e-9 for a, b in zip(chars, other))]
        if len(mate) != 1:
            raise ValueError("%s: the row of %s has %d rows of the conjugate character" % (D.name, row[0], len(mate)))
        partner[row[0]] = mate[0]
    apart = all(out[a] != out[b] for a, b in partner.items())
    return out, am["modulus"], apart


# ---------------------------------------------------------------- Representations: the matrices N
def section_corep_matrices(D):
    """The matrix N of the representative in each spinor corepresentation of the cases (a) and (b) (CONVENTIONS.md
    section 42.2)."""
    if D.section_record:
        return
    D.section("Corepresentation matrices", "sections 23.3 and 42.2")
    rep = (r"The representative $\elt{a} = \varTheta$" if D.grey
           else r"The antiunitary representative $\elt{a}$ of section~\ref{s:elements}")
    D.w(r"A unitary element $h$ acts in a spinor corepresentation $\mathcal{D}$ by the transposes "
        r"$D^{\Lambda}(h)^{\top}$ of the matrices of its irreps $\Lambda$ (%s). %s acts by a unitary "
        r"matrix times the complex conjugation $K$." % (section_of(D.H2, "Representation matrices"), rep))
    a2 = (r"$\elt{a}^2 = \elt{\barred{E}}$, so that $D^{\Lambda}(\elt{a}^2)^{\top} = -1$" if D.grey else
          r"$\elt{a}^2$ the square of section~\ref{s:elements}")
    D.w(r"In case (a), $\mathcal{D}(\elt{a}) = NK$. In case (b), $\mathcal{D}(\elt{a}) = \left(\begin{smallmatrix} 0 & N "
        r"\\ -N & 0 \end{smallmatrix}\right) K$. In case (c), $\mathcal{D}(\elt{a}) = \left(\begin{smallmatrix} 0 & "
        r"D^{\Lambda}(\elt{a}^2)^{\top} \\ 1 & 0 \end{smallmatrix}\right) K$, with %s, and no matrix $N$." % a2)
    if D.grey:
        D.w(r"In magnetic type II, $N$ is $\sqrt{d}$ times the block of $\Lambda \irrprod \Lambda$ into the trivial irrep "
            r"of %s, with row $(\intx_1, \intx_2)$ of the block as row $\intx_1$ and column $\intx_2$ of $N$ "
            r"(CONVENTIONS.pdf, section 42.2). The blocks of the bases at half-integer $J$ in that document are adapted "
            r"to this matrix." % section_of(D.G2, "Clebsch--Gordan coefficients"))
    D.w(COMPLEX_CONJUGATE)
    D.w(r"A row is a spinor corepresentation, by its irreps. A row gives its case and its matrix $N$ (a dash in case "
        r"(c)).")
    D.w(CONSTANTS)
    rows, tall = [], False
    for c in D.coreps:
        if c["case"] == "c":
            cell = "---"
        else:
            E, n = n_matrix(D, c)
            tall |= len(E) > 1
            cell = D.matrix(E) if n == 1 else r"$\frac{1}{\sqrt{%s}}$%s" % (n, D.matrix(E))
        rows.append(["$%s$" % D.corep_label(c), "(%s)" % c["case"], cell])
    head = ["corep", "case", "$N$"]
    D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark(6.0, labels_width([head] + rows, 6.0)))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for i, r in enumerate(rows):
        D.w(" & ".join(r) + (row_end(i, len(rows)) if tall else r"\\"))
    D.w(r"\bottomrule\end{longtable}}")


def n_matrix(D, c):
    """N of a spinor corepresentation as (E, n), N = E / sqrt(n): in magnetic type III the record's; in magnetic type II
    the exact matrix of the block of Lambda x Lambda into the trivial irrep that the record names, row (mu_1, mu_2) as
    row mu_1 and column mu_2, whose normalization d makes N's entries the block's (magnetic_latex.n_matrix)."""
    from fractions import Fraction
    if isinstance(c["N"], dict):
        n = c["N"]["N"]["v"]
        return c["N"]["matrix"], Fraction(n[0], n[1])
    block = follow(c["N"])
    d = next(ir["dim"] for ir in D.G2rec["character_table"]["irreps"] if ir["id"] == c["irrep"])
    if block["N"] != {"f": "q", "v": [d, 1]}:
        raise ValueError("%s: the block of N of %s has the normalization %s, not %d" % (D.name, c["irrep"],
                                                                                        block["N"], d))
    zero = {"f": "q", "v": [0, 1]}
    E = [[zero] * d for _ in range(d)]
    (partner,) = block["partners"]
    for t in partner["terms"]:
        E[t["i"] - 1][t["k"] - 1] = t["e"]
    return E, 1


# ---------------------------------------------------------------- Representations: the powers
def section_symmetrized_powers(D):
    """The decompositions of the symmetrized square, the antisymmetrized square (corepresentations of M) and the
    symmetrized cube (spinor corepresentations) of each spinor corepresentation (CONVENTIONS.md section 45)."""
    if D.section_record:
        return
    D.section("Symmetrized powers", "sections 34, 42.3 and 45")
    D.w(r"A row is a spinor corepresentation $\mathcal{D}$ of $%s$, named by its irreps. " % D.sym
        + D.define("operator.power.symmetrized", "operator.power.antisymmetrized")
        + r"A row gives the decompositions of its symmetrized square $\sympow{\mathcal{D}}{2}$ and of its antisymmetrized "
          r"square $\altpow{\mathcal{D}}{2}$ into the corepresentations of %s, on which $\elt{\barred{E}}$ acts as $+1$. "
          r"It also gives that of its symmetrized cube $\sympow{\mathcal{D}}{3}$ into spinor corepresentations. A power "
          r"of dimension 0 has the entry 0." % magnetic_linked(D.M))
    rows = [["corep"] + ["$%s$" % h for _, h in ML.POWERS]]
    for x in D.stored["symmetrized_powers"]:
        rows.append(["$%s$" % D.label(x["corepresentation"])] + [
            "$%s$" % (r" \oplus ".join(multiple(t["multiplicity"], D.label(t["corepresentation"])) for t in x[key])
                      or "0") for key, _ in ML.POWERS])
    D.w(r"{\small%s\begin{longtable}{@{}llll@{}}\toprule" % snake_mark(6.0, ML.sums_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the products
COREP_ORDER = (r"the order of the corepresentations of the corepresentation table of the magnetic group, then the order "
               r"of section~\ref{s:character_table}")


def section_fusion(D):
    """The products of the corepresentations with a spinor factor, the record's fusion (CONVENTIONS.md section 46)."""
    if D.section_record:
        return
    fus = D.stored["fusion"]
    D.section("Products of corepresentations", "sections 34, 38 and 46")
    D.w(r"The products of two corepresentations of %s are those of its document. " % magnetic_linked(D.M)
        + D.define("matrix.corep.factors")
        + r"A row is a product $\mathcal{D}_1\irrprod\mathcal{D}_2$ with a spinor factor, $\mathcal{D}_1 \le "
          r"\mathcal{D}_2$ in %s. A row gives its factors and the product, a square with its antisymmetric part in "
          r"braces." % COREP_ORDER)
    powers = {x["corepresentation"]: x for x in D.stored["symmetrized_powers"]}
    rows = []
    for p in fus["products"]:
        terms = [(t["corepresentation"], t["multiplicity"]) for t in p["terms"]]
        anti = {}
        if p["a"] == p["b"]:
            anti = {t["corepresentation"]: t["multiplicity"] for t in powers[p["a"]]["antisymmetrized_square"]}
            whole = Counter(anti)
            whole.update({t["corepresentation"]: t["multiplicity"] for t in powers[p["a"]]["symmetrized_square"]})
            if dict(whole) != dict(terms):
                raise ValueError("%s: the powers of %s do not add up to its square" % (D.name, p["a"]))
        rows.append((D.label(p["a"]), D.label(p["b"]), R.square_sum(terms, anti, D.label)))
    R.product_table(D, rows, r"\mathcal{D}")


def section_clebsch_gordan(D):
    """The Clebsch-Gordan coefficients of the products with a spinor factor, the record's clebsch_gordan
    (CONVENTIONS.md section 46): the copies that a pointer names, with the couplings of phase i by name, then the table
    of the blocks that the record stores."""
    if D.section_record:
        return
    cg = D.stored["clebsch_gordan"]
    D.section("Clebsch--Gordan coefficients", "sections 24, 38 and 46")
    stored, phase_i = [], []
    for p in cg["products"]:
        mult = Counter(c["c"] for c in p["couplings"])
        for c in p["couplings"]:
            if "pointer" not in c:
                stored.append((p, c))
                continue
            _, stem, tokens = target(c["pointer"])
            hp = record_of("double", stem)["clebsch_gordan"]["products"][int(tokens[2])]
            hc = follow(c["pointer"])
            if stem != D.H2 or {hp["a"], hp["b"]} != {p["a"], p["b"]} or (hc["c"], hc["kappa"]) != (c["c"], c["kappa"]) \
                    or c["phase"] not in ("1", "i"):
                raise ValueError("%s: the pointer of %s x %s -> %s, %d names another block" % (
                    D.name, p["a"], p["b"], c["c"], c["kappa"]))
            if c["phase"] == "i":
                phase_i.append(r"$%s\irrprod %s\to %s$" % (D.label(p["a"]), D.label(p["b"]), D.label(c["c"]))
                               + (r" ($\mult = %d$)" % c["kappa"] if mult[c["c"]] > 1 else ""))
    block = (r"That block is the copy $\mult$ of the first irrep of $\mathcal{D}$ in the product of the first irreps of "
             r"$\mathcal{D}_1$ and $\mathcal{D}_2$, in %s." % section_of(D.H2, "Clebsch--Gordan coefficients"))
    if not stored:
        D.w(CONSTANTS)
        D.w(" ".join([
            D.define("matrix.corep.factors", "index.copy")
            + r"The record names each copy $\mult$ of a corepresentation $\mathcal{D}$ in "
              r"$\mathcal{D}_1\irrprod\mathcal{D}_2$ by a pointer to a block of the table of $%s$ and a phase "
              r"(CONVENTIONS.pdf, section 46)." % D.H2sym, block,
            ML.phase_sentences(phase_i, "copies") if phase_i else r"Each copy has the phase 1."]))
        return
    ML.copy_sentences(D, "sections 38 and 46")
    D.w(CONSTANTS)
    D.w(" ".join([
        r"A copy whose columns of the first irrep of $\mathcal{D}$ are a block of the table of $%s$ times 1 or $\iunit$ is "
        r"named by a pointer to that block (CONVENTIONS.pdf, section 46)." % D.H2sym, block,
        ML.phase_sentences(phase_i, "copies named by a pointer") if phase_i else r"Each such copy has the phase 1.",
        r"The table below sets every other copy."]))
    blocks = blocks_of(D, [(p, (D.label(p["a"]), D.label(p["b"]), D.label(c["c"])), c, "") for p, c in stored])
    blocks_legend(D, [c for _, c in stored], R.continued(blocks))
    R.coupling_table(D, blocks, ML.BLOCKS_HEAD)


def separation_tag(D, c):
    """The tag of a copy after kappa (representations.separation_tag): its separation in short, row order where the
    projection rule selects it, and the parent J of a copy inherited from volume II's SU(2) parentage."""
    short = R.SEPARATION_SHORT.get(c["separation"], "")
    parent = (r"parent $J = %s$" % D.half_frac(c["parent_twoJ"])) if "parent_twoJ" in c else ""
    return ", ".join(x for x in (short, parent) if x)


def separation_rules(c):
    """The rules that place a copy: volume II's (representations.separation_rules), and row order."""
    sep = c["separation"]
    if sep == "unique":
        return set()
    rules = R.separation_rules(dict(c, separation=sep.split(",")[0]))
    if sep.endswith("row order"):
        rules = (rules - {"row order"}) | {"row order"}
    return {r for r in rules if r in R.SEPARATION_RECORD or r == "row order"}


def blocks_of(D, couplings):
    """The blocks of the table of the stored copies (magnetic_latex.blocks_of, with the tags of separation_tag)."""
    def width(blocks):
        return max([sum(R.visible(t) + 1 for t in terms) + 4 for _, _, rows in blocks for _, terms in rows]
                   + [R.visible(x) for _, h, _ in blocks for x in (h if isinstance(h, tuple) else (h,))])
    blocks = [R.coupling_block(D, p, labels, c, separation_tag(D, c), cond, trivial=False)
              for p, labels, c, cond in couplings]
    if width(blocks) <= R.SPLIT_HEADING:
        return blocks
    split = [R.coupling_block(D, p, labels, c, separation_tag(D, c), cond, split=True, trivial=False)
             for p, labels, c, cond in couplings]
    rows = sum(len(r) + (len(h) if isinstance(h, tuple) else 1) for _, h, r in split)
    if width(split) <= R.SPLIT_HEADING and rows >= 2 * SNAKE_MIN_ROWS:
        return split
    return blocks


def blocks_legend(D, couplings, continued=False):
    """The legend of the table of the stored copies (magnetic_latex.blocks_legend), with volume II's SU(2) parentage;
    `continued` where the table continues a row (representations.continued)."""
    D.w(R.heading_sentence(r"\mathcal{D}", trivial=False) + " "
        + r"Row $\intx$ gives the nonzero entries of column $\intx$ of $\sqrt{\cgnorm}\,C$, so that their squared moduli "
          r"sum to $\cgnorm$. " + (R.CONTINUED_ROWS + " " if continued else "") + D.define("vector.ket.product")
        + r"Each entry is written before $\prodket{\intx_1}{\intx_2}$, the product of the partners $\intx_1$ of "
          r"$\mathcal{D}_1$ and $\intx_2$ of $\mathcal{D}_2$. Only $\mathcal{D}_1 \le \mathcal{D}_2$ is listed "
          r"($\mathcal{D}_2\irrprod\mathcal{D}_1$ exchanges $\intx_1$ and $\intx_2$).")
    rules = set().union(*[separation_rules(c) for c in couplings])
    shown = [D.define(R.SEPARATION_RECORD[rule]) + text for rule, text in R.SEPARATION_TAGS
             if rule in rules] + ([ML.ROW_ORDER_TAG[1]] if ML.ROW_ORDER_TAG[0] in rules else [])
    if shown:
        D.w(r"Where $\mathcal{D}$ occurs more than once, $\mult$ is followed by the rule that separates its copies "
            r"(CONVENTIONS.pdf, sections 10.4, 24 and 38.1). " + " ".join(shown))
    D.w(CONSTANTS)


# ---------------------------------------------------------------- Subgroups: the lattice
DIAGRAM_NODES = 60


def section_subgroups(D):
    """The subgroup lattice of 2M (CONVENTIONS.md section 48): the diagram of a lattice of at most DIAGRAM_NODES classes,
    then the table of the classes, each by its symbol linked to its record."""
    if D.section_record:
        return
    nodes = D.stored["subgroup_lattice"]["nodes"]
    view = {"nodes": [dict(n, o3_schoenflies=shown(n["symbol"])) for n in nodes],
            "edges": [{"lower": a, "upper": n["id"]} for n in nodes for a in n["covers"]]}
    letter = hasse.letters(view)
    drawn = len(nodes) <= DIAGRAM_NODES
    D.section("Subgroup lattice", "sections 15, 36 and 48")
    D.w((lattice_diagram(D, any(n["class_size"] > 1 for n in nodes)) if drawn else
         r"The lattice has more than %d classes and no diagram." % DIAGRAM_NODES)
        + (gray_letter(D, group=D.sym, uses=r" The table uses the same letters." if drawn else "") if letter else "")
        + r" A class of subgroups that contains $\elt{\barred{E}}$ is the preimage of a class of subgroups of %s, and any "
          r"other is a class of sections over one (CONVENTIONS.pdf, section 48). The table lists the classes by order, "
          r"then in the order of the classes of subgroups of $%s$ that they lie over. " % (magnetic_linked(D.M), D.Msym)
        + D.define("head.subgroup", "head.magnetic.type", "head.order", "head.conjugates", "head.normal")
        + row_gives("the representative of a class of subgroups", "in the class", "the representative",
                    "its magnetic type (type), ")
        + D.define("head.normalizer", "head.centralizer")
        + also_gives("its normalizer and its centralizer", D.sym, ", by their classes"))
    if drawn:
        for line in hasse.tikz(view, lambda node: node_tex(node["o3_schoenflies"]), fit=True):
            D.w(line)
    by_id = {n["id"]: n for n in view["nodes"]}

    def named(n):
        tex = "$%s$" % node_tex(n["o3_schoenflies"])
        if isinstance(n["record"], str):
            cat, stem, _ = target(n["record"])
            link = {"rotation": ROTATION_PDF, "double": DOUBLE_PDF, "magnetic": MAGNETIC_PDF}.get(cat, "%s.pdf") % stem
            tex = r"\href{%s}{%s}" % (link, tex)
        return tex + hasse.letter_tex(letter.get(n["id"]))
    rows = [["subgrp", "type", "order", "conjugates", "normal", "normalizer", "centralizer"]]
    for n in view["nodes"]:
        rows.append([named(n), n["magnetic_type"], "%d" % n["order"], "%d" % n["class_size"],
                     "yes" if n["normal"] else "no", named(by_id[n["normalizer"]]), named(by_id[n["centralizer"]])])
    D.w(r"{\small\begin{longtable}{@{}llrrlll@{}}\toprule")
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def shown(symbol):
    """A node's symbol with the names C_s and C_i of volume I's lattices (names.display_symbol), the prefix 2 and the
    mark b kept."""
    two = symbol.startswith("2")
    b = symbol.endswith("b") and not symbol.endswith("1'")
    s = symbol[1:] if two else symbol
    s = s[:-1] if b else s
    out = names.display_symbol(ML.stem_of(s))
    return ("2" if two else "") + out + ("b" if b else "")


# ---------------------------------------------------------------- Subgroups: Descent of symmetry
def section_splitting(D):
    """The splitting table: each spinor corepresentation of 2G1' restricted to 2M (magnetic type III; CONVENTIONS.md
    section 44.1)."""
    if D.section_record or D.grey:
        return
    D.section("Descent of symmetry", "sections 33.1, 42.1 and 44.1")
    grey = L.grp("2" + names.schoenflies_of(D.Gstem))[:-1] + "1'}"
    D.w(r"A row is a spinor corepresentation of $%s$ (CONVENTIONS.pdf, section 42.1): a pseudoreal spinor irrep of %s, "
        r"a real one taken twice, or a complex pair, named by its irreps. A row gives its restriction to $%s$ as a "
        r"sum of spinor corepresentations (section~\ref{s:irreps}). A corepresentation of $%s$ splits in $%s$ exactly "
        r"when the multiplicities of its row sum to more than 1." % (grey, double_linked(D.G2), D.sym, grey, D.sym))
    G2 = {ir["id"]: ir for ir in D.G2rec["character_table"]["irreps"]}
    rows = [["$%s$" % grey, "$%s$" % D.sym]]
    for x in D.stored["splitting"]:
        ir = G2[x["irrep"]]
        first = D.irrep_id(x["irrep"])
        name = (first + r"\," + first if ir["frobenius_schur"] == 1 else
                first + r"\," + D.irrep_id(ir["conjugate_of"]) if ir["frobenius_schur"] == 0 else first)
        rows.append(["$%s$" % name, "$%s$" % r" \oplus ".join(multiple(t["multiplicity"], D.label(t["corepresentation"]))
                                                                for t in x["terms"])])
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % snake_mark(6.0, ML.sums_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_level_operators(D):
    """The operators inside a spinor level (magnetic type III): for each spinor corepresentation of dimension 2 or
    more, the irreps of G over R of the Hermitian operators on its space, with their multiplicities, as the record's
    level_operators gives them (CONVENTIONS.md section 45.1), next to the splitting table."""
    if D.section_record or D.grey:
        return
    stored = D.stored.get("level_operators")
    if not stored:
        return
    from .typeset import rotation_linked
    Gdoc = L.Document(D.Grot, None, D.Gstem)
    D.section("Operators inside a level", "sections 34.1 and 45.1")
    D.w(r"A row is a spinor level, a spinor corepresentation $\mathcal{D}$ of $%s$ of dimension 2 or more, named "
        r"by its irreps. " % D.sym
        + D.define("head.operators")
        + r"A row gives the irreps $\Gamma$ of %s over $\mathbb{R}$ in the Hermitian operators on its space, with "
          r"their multiplicities (operators). A quantity even under time reversal that transforms as $\Gamma$ acts "
          r"inside the level once for each copy of $\Gamma$ (CONVENTIONS.pdf, sections 34.1 and 45.1). A quantity "
          r"odd under time reversal acts once for each copy of the product of $\Gamma$ and the irrep of $%s$ with "
          r"kernel $%s$. Each of these actions has one real constant, or a complex one when $\Gamma$ is a complex "
          r"pair. The trivial irrep occurs once in each row, and a quantity of another irrep of the row can split "
          r"the level in first order." % (rotation_linked(D.Gstem), D.Gsym, D.Hsym))
    rows = [["corep", "operators"]]
    for entry in stored:
        rows.append(["$%s$" % D.label(entry["corepresentation"]),
                     "$%s$" % r" \oplus ".join(multiple(t["multiplicity"], Gdoc.over_real(t["irrep"]))
                                                for t in entry["terms"])])
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Angular momentum
# The table of the subduction from the parent is set in parts when its estimate exceeds this share of the text width.
SUBDUCTION_SLACK = 0.95


def section_subduction_parent(D):
    """The multiplicities of the spinor corepresentations in D^(J,p) of Pin^-(3)1', 2J <= TWOJ_SHOWN, the record's
    (CONVENTIONS.md section 44.2)."""
    if D.section_record:
        return
    sp = D.H2rec["subduction_parent"]["parities"]
    D.section(r"Subduction from \texorpdfstring{$%s$}{%s}" % (PARENT, PARENT_TEXT), "sections 25.1, 41.1 and 44.2")
    same = sp["g"] == sp["u"]
    D.w(D.define("index.J", "index.parity")
        + r"The irrep $\irrJp{J}{p}$ of $\grp{Pin^{-}(3)}$ has angular momentum $J$ and parity $p$ ($\ptag{g}$ for "
          r"$p = +1$, $\ptag{u}$ for $p = -1$), and time reversal acts on its kets as in CONVENTIONS.pdf, section 41.1. "
          r"A row is a half-integer angular momentum $J \le %d/2$. A row gives the multiplicity of each spinor "
          r"corepresentation of $%s$ in the restriction of $\irrJp{J}{p}$ to $%s$. A corepresentation occurs as often "
          r"as its first irrep occurs in the restriction to $%s$ (%s), half as often in case (b)." % (
              TWOJ_SHOWN, D.sym, D.sym, D.H2sym, section_of(D.H2, r"Subduction from $\grp{Pin^{-}(3)}$")))
    stored = D.stored["subduction_corepresentations"]
    if stored["twoJ_max"] != TWOJ_SHOWN:
        raise ValueError("%s: the record holds the multiplicities to 2J = %d" % (D.name, stored["twoJ_max"]))
    for par in ("g", "u"):
        want = [{c["irrep"]: r.get(c["irrep"], 0) // (2 if c["case"] == "b" else 1) for c in D.coreps}
                for r in sp[par]["table"][:(TWOJ_SHOWN + 1) // 2]]
        if stored[par] != want:
            raise ValueError("%s: the stored multiplicities at parity %s are not those of %s" % (D.name, par, D.H2))
    for par in ("g", "u"):
        if same and par == "u":
            continue
        rows = stored[par]
        D.w(r"\paragraph{Parity %s.}" % (r"$\ptag{g}$ and $\ptag{u}$ ($p = \pm1$)" if same
                                         else r"$\ptag{%s}$ ($p = %s1$)" % (par, "+" if par == "g" else "-")))
        if same:
            # volume II's sentence where H has an improper element, whose spinor characters make the tables agree
            proper = all(it["det"] == 1 for it in D.Hrot["elements"]["items"])
            D.w(r"Every element of $%s$ covers a rotation, so one table gives both parities." % D.H2sym if proper
                else r"The two parities give the same table.")
        cols = [c for c in D.coreps if any(r[c["irrep"]] for r in rows)]
        # the fewest parts of the columns, each with the column J, whose estimated widths fit the text
        for n in range(1, len(cols) + 1):
            parts = L.chunks(cols, -(-len(cols) // n))
            tables = []
            for part in parts:
                head = ["$J$"] + ["$%s$" % D.corep_label(c) for c in part]
                tables.append([head] + [[r"$\tfrac{%d}{2}$" % (2 * k + 1)] + ["%d" % r[c["irrep"]] for c in part]
                                        for k, r in enumerate(rows)])
            # (the estimate of a row of labels runs a few per cent short of the typeset width: SUBDUCTION_SLACK)
            if all(labels_width(cells, 6.0) <= SUBDUCTION_SLACK * TEXT_WIDTH for cells in tables) or n == len(cols):
                break
        for cells in tables:
            D.w(r"{\small%s\begin{longtable}{@{}r%s@{}}\toprule" % (snake_mark(6.0, labels_width(cells, 6.0)),
                                                                   "r" * (len(cells[0]) - 1)))
            D.w(" & ".join(cells[0]) + r"\\\midrule\endhead")
            for row in cells[1:]:
                D.w(" & ".join(row) + r"\\")
            D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- assembly
PARTS = (
    ("The group", (("identification", section_identification), ("elements", section_operations))),
    ("Representations", (("irreps", section_irreps), ("character_table", section_corep_table),
                         ("corep_matrices", section_corep_matrices), ("symmetrized_powers", section_symmetrized_powers),
                         ("fusion", section_fusion), ("clebsch_gordan", section_clebsch_gordan))),
    ("Subgroups", (("subgroups", section_subgroups), ("subduction", section_splitting),
                   ("level_operators", section_level_operators))),
    ("Angular momentum", (("subduction_parent", section_subduction_parent),)),
)


def sections(name, rec, on_section=None):
    """The sections of a document as [(key, text)] (latex.assemble), of a continuous group those of
    magnetic_double_continuous."""
    if rec["schema"] == names.MAGNETIC_DOUBLE_CONTINUOUS_TAG:
        from . import magnetic_double_continuous
        return magnetic_double_continuous.sections(name, rec, on_section)
    return L.assemble(Doc(rec, name), PARTS, on_section)


CONVENTIONS_REF = L.CONVENTIONS_REF


def link_conventions(text):
    """Each reference to the conventions linked to its heading in the file of its number (the files are numbered as
    one), the file name to this catalogue's."""
    def number(n):
        k = n.group(0)
        top = int(k.split(".")[0])
        where = CONVENTIONS_PDF[40 if top >= 40 else 30 if top >= 30 else 20 if top >= 20 else 0]
        return r"\href{%s\#conv.%s}{%s}" % (where, k, k)

    def numbers(m):
        return r"\href{../../CONVENTIONS.pdf}{CONVENTIONS.pdf}, %s%s" % (m.group(1), re.sub(r"\d+(?:\.\d+)*", number,
                                                                                             m.group(2)))
    return CONVENTIONS_REF.sub(numbers, text)


def title_text(group):
    r"""The title of a document: The $\grp{2C_{3v}}(\grp{C_{3}})$ subgroup of $\grp{Pin^{-}(3)1'}$."""
    return r"The $%s$ subgroup of $%s$" % (group, PARENT)


def title_lines(group):
    return "\n".join([r"\fancyhead[L]{\small $" + group + "$}",
                      r"{\LARGE\sffamily\bfseries\color{parttitle}" + title_text(group) + "}"])


def group_tex(rec):
    g = rec["group"]
    s = g["symbol"]
    if rec["schema"] == names.MAGNETIC_DOUBLE_SECTION_TAG and s.endswith("b"):
        return msym(s[:-1]) + r"\secondclass"
    return msym(s)


def body(name, rec, reports=None):
    group = group_tex(rec)
    return L.finish(name, sections(name, rec), title_lines(group), reports)


def preamble(group, name, subject):
    head = L.preamble(group, name, subject)
    return head.replace(L.title_text(group, name), title_text(group))


def render(name, rec, reports=None):
    """The text of magnetic-double/data/latex/<name>.tex."""
    group = group_tex(rec)
    head = preamble(group, name, "Point Group Atlas magnetic double record %s, schema %s" % (name, rec["schema"]))
    from . import conventions
    text = conventions.link_citations(link_conventions(body(name, rec, reports)),
                                      r"\href{../../../REFERENCES.pdf\#ref.%s}{%s}")
    return "\n".join([head, text, r"\end{document}"]) + "\n"
