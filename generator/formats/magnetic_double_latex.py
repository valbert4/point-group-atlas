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

A section record (section 47) has the sections of a section's document of volume II that volume III's document of its
image M has (SECTION_PARTS): Names and structure, with its order and M's orbifolds; Symmetry operations, its elements
as the lifts (g, b(g)) with their SU(2) parts (the record of 2G that the preimage names), their signs and the law of
section 40.2 by which their matrices compose; Conjugacy classes, those of M; the irreps of H with M's corepresentations
and M's corepresentation table; the subgroup lattice, M's with each class named by the class of sections of the
preimage's lattice that holds it; and M's invariants.  Every value is the record's or one that its pointers name.

A value of a document is a field of the record, or a value of a record that the record points to, which the document
takes unchanged; what follows by a rule is a field of the record too.  A citation of the conventions names the one set
of files numbered as one: sections 0 to 19 link to the file of the point groups, 20 to 29 to that of the double point
groups, 30 to 39 to that of the magnetic point groups and 40 and up to this catalogue's (link_conventions)."""
import re
from collections import Counter

from .. import names
from ..tables import irrep_symbols
from . import group as GR
from . import hasse
from . import latex as L
from . import vector_pairs as VP
from . import magnetic_latex as ML
from . import representations as R
from .double_latex import follow, half_frac, record_of, target
from .subgroups import gray_letter, lattice_diagram, row_gives, also_gives
from .typeset import (CONSTANTS, ROTATION_PDF, SNAKE_MIN_ROWS, SNAKE_OFF, TEXT_WIDTH, TIGHT_MARGIN, TIGHT_TABCOLSEP,
                      abstract_type, label_width, labels_width, listed, mathify, multiple, pi_multiple, row_end,
                      snake_mark)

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
            self.section_setup()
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

    def section_setup(self):
        """The records that a section's document reads besides its own (CONVENTIONS.md section 47): M (its image) and the
        preimage 2M (section_of), the records G and H of volume I that M names, and 2G of volume II that 2M names, whose
        elements give the SU(2) parts of the lifts; the irrep and class displays of H and G; M's corepresentations."""
        g3 = self.M3["group"]
        self.P2 = target(self.stored["group"]["section_of"])[1]
        self.P2rec = record_of("magnetic-double", self.P2)
        self.G2 = target(self.P2rec["group"]["G"])[1]
        self.G2rec = record_of("double", self.G2)
        self.Msym = msym(g3["symbol"])
        self.Gsym, self.Hsym = L.grp(names.schoenflies_of(self.Gstem)), L.grp(names.schoenflies_of(self.Hstem))
        for ir in self.Hrot["character_table"]["irreps"]:
            self.display.setdefault(ir["id"], ir["display"])
        self.class_display = {c["id"]: c["display"] for c in self.Grot["character_table"]["classes"]}
        self.hclass = {c["id"]: c["display"] for c in self.Hrot["character_table"]["classes"]}
        self.coreps = self.of("corepresentations", note=False)
        self.corep_of = {}
        for c in self.coreps:
            self.corep_of[c["irrep"]] = c
            if c.get("partner"):
                self.corep_of[c["partner"]] = c

    def of(self, key, note=True):
        """The value of the record of M (or of the preimage) that the section record's pointer `key` names (CONVENTIONS.md
        section 47); the record's field is read, so that the web stage notes it, when `note`."""
        pointer = self.stored[key] if note else dict.get(self.stored, key)
        return follow(pointer)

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
    volumes II and III link their normalizers: 2D_6h1' -> 2D6h-1p, 2C_i1' -> 2S2-1p, and the spherical preimages by
    their names (names.MAGNETIC_DOUBLE_SPHERICAL), Pin^-(3)1' -> 2O3-1p."""
    spherical = {v: k for k, v in names.MAGNETIC_DOUBLE_SPHERICAL.items()}
    if symbol in spherical:
        stem = "2" + ML.stem_of(spherical[symbol])
    else:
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
    """A section record: its group block, its order (the count of its elements) and the orbifolds of M (the pointer
    orbifold), then the sentences that read them: the section, its image whose corepresentations it holds, its elements
    (set in section Symmetry operations), the normalizer and the centralizer, the orbifolds."""
    g = D.stored["group"]
    orbifold = D.of("orbifold")
    rows = [[("symbol", "$%s$" % D.sym), ("magnetic_type", g["magnetic_type"]),
             ("image", magnetic_linked(D.M)),
             ("section_of", own_linked(target(g["section_of"])[1], "2" + D.M3["group"]["symbol"]))],
            [("elements.count", "%d" % D.stored["elements"]["count"])],
            [("normalizer", group_cells(g["normalizer"], "normalizer")),
             ("centralizer", group_cells(g["centralizer"], "centralizer"))],
            [("hermann_mauguin", ML.hm_magnetic(g["hermann_mauguin"].rstrip("b"), D.Gstem, False)[:-1] + (
                r"\secondclass$" if g["hermann_mauguin"].endswith("b") else "$")),
             ("orbifold", r"%s of %s, %s of %s" % (
                 ML.orbifold_cell(follow(follow(orbifold["G"])["symbol"])), L.rotation_linked(D.Gstem),
                 ML.orbifold_cell(follow(follow(orbifold["H"])["symbol"])), L.rotation_linked(D.Hstem)))]]
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % SNAKE_OFF)
    for i, theme in enumerate(rows):
        if i:
            D.w(r"\midrule")
        for k, cell in theme:
            D.w(r"%s & %s\\" % (L.code(k), cell))
    D.w(r"\bottomrule\end{longtable}}")
    D.w(r"In this document, $%s$ is a section over %s in $%s$, a subgroup of its preimage that meets "
        r"$\{\elt{E}, \elt{\barred{E}}\}$ in $\elt{E}$ alone (CONVENTIONS.pdf, section 47). The covering map carries it one "
        r"to one onto %s, so its corepresentations are those of %s." % (
            D.sym, magnetic_linked(D.M), PARENT, magnetic_linked(D.M), magnetic_linked(D.M))
        + r" Its order is the count of its elements (\texttt{elements.count}), and its element over the element of index "
          r"$k$ of %s is labeled $(g, b(g))$, with the least bits of its class (section~\ref{s:elements})."
        % L.rotation_linked(D.Gstem)
        + r" The fields \texttt{normalizer} and \texttt{centralizer} are taken in $%s$. The centralizer is that of the "
          r"preimage, and the normalizer the half of the preimage's that carries the section to itself (CONVENTIONS.pdf, "
          r"section 47)." % PARENT
        + r" The field \texttt{orbifold} names that of %s, which gives the orbifold symbols of $%s$ and of $%s$."
        % (magnetic_linked(D.M), D.Gsym, D.Hsym))


# ---------------------------------------------------------------- the document of a section (section 47)
# A section's document has the sections of a section's document of volume II that volume III's document of its image M
# has: its elements, the lifts (g, b(g)) of the elements of G with their SU(2) parts, its classes, its corepresentations
# (those of M) and their table, its subgroup lattice (the sections over the subgroups of M) and the invariants of M.
def section_lifts(D):
    """The elements of the section, element k over the element g of G of index k, with its label (g, b(g)), the element
    of 2G of index 2k + b(g), whose SU(2) part (matrix, angle, sign) the record of 2G holds; its sign (M's signs), and the
    geometry, the order and the inverse of g (the record of G: the section is isomorphic to M, and M to G)."""
    gi = D.Grot["elements"]["items"]
    pre = D.G2rec["elements"]["items"]
    bits = D.stored["elements"]["lift_bits"]
    signs = D.of("signs")
    sign = {}
    for s in signs:
        for k in s["elements"]:
            sign[k] = s["sign"]
    out = []
    for k, b in enumerate(bits):
        lift = pre[2 * k + b]
        g = gi[k]
        if (lift["base"], lift["bar"], lift["parity"]) != (k, b, g["det"]):
            raise AssertionError("%s: the element %d of %s is not the lift (g, %d) of element %d" % (D.name, 2 * k + b,
                                                                                               D.G2, b, k))
        out.append(dict(g, matrix=lift["matrix"], su2_turn=lift["su2_turn"], euler_sign=lift["euler_sign"],
                        sign=sign[k]))
    if sorted(sign) != list(range(len(bits))):
        raise AssertionError("%s: the signs of M are not over every element of G" % D.name)
    return out


def section_elements(D):
    """The elements of the section (section_lifts), as volume II's section document sets its lifts (group.section_elements),
    with the sign of each element and the law of section 40.2 by which their matrices compose; the representative and the
    frame, as volume III's document of M names them."""
    if not D.section_record:
        return
    D.section("Symmetry operations", "sections 4, 5.1, 21, 40.1, 40.2, 40.4 and 47")
    items = section_lifts(D)
    # a list of bits may be longer than a line (the 44 of D11d(S22)): it may break after each comma
    bits = r",\allowbreak ".join(str(b) for b in D.stored["elements"]["lift_bits"])
    axial = any(it["pole"].get("kind") != "none" for it in items)
    D.w(D.define("index.element", "element.g", "function.section")
        + r"Element $k$ of $%s$ lies over the element $g$ of %s of index $k$ in its document, and is labeled $(g, b(g))$. "
          r"Its label is the lift $(g, b(g)) = ((-1)^{b(g)}\,U(g), \det g)$ of $g$ to $\grp{Pin^{-}(3)}$, where $U(g)$ is "
          r"the canonical lift of $g$ to $%s$ (CONVENTIONS.pdf, section 21.1). The bits $b(g) = %s$, in the order of $k$, "
          r"are those of the section over %s of least bits in its class (CONVENTIONS.pdf, section 47)."
        % (D.sym, L.rotation_linked(D.Gstem), L.SU2, bits, magnetic_linked(D.M))
        + " " + D.define("index.label.t")
        + r"The element is unitary ($t = 0$) when $g$ lies in $%s$, and otherwise antiunitary ($t = 1$), the product of "
          r"time reversal and its label (CONVENTIONS.pdf, section 40.2). " % D.Hsym
        + D.define("matrix.element.pin")
        + r"The matrix $M(k)$ of the element is the transpose of the $%s$ part $(-1)^{b(g)}\,U(g)$ of its label, and by "
          r"the law of CONVENTIONS.pdf, section 40.2, the matrices of the elements $k$ and $k'$, of labels $t$ and $u$, "
          r"compose with the sign $-1$ when both are antiunitary:" % L.SU2)
    D.equation("mprod", r"M(k)\,M(k') = (-1)^{tu}\,M(kk'),\qquad kk' = \text{first } k\text{, then } k'.")
    D.w(D.define("angle.omega", "vector.axis", *(["vector.pole"] if axial else []))
        + r"That part is the lift $\lift{R}_{\vv}(\omega)$, $0 \le \omega < 4\pi$, of the rotation part $(\det g)\,g$ of "
          r"$g$, about the axis $\vv$ of $g$ (a dash for none, CONVENTIONS.pdf, section 21.1). "
        + D.define("angle.euler.alpha", "angle.euler.beta", "angle.euler.gamma", "vector.coordinates")
        + r"The Euler angles of the rotation part are $(\alpha,\beta,\gamma)$: by $\alpha$ about $z$, then by $\beta$ "
          r"about $y$, then by $\gamma$ about $z$ (fixed axes). "
        + D.define("local.euler.sign") + r"The sign $s$ of the lift satisfies")
    D.equation("euler", r"(-1)^{b(g)}\,U(g) = s\,\expe^{-\iunit\gamma\pauli{z}/2}\,\expe^{-\iunit\beta\pauli{y}/2}\,"
                        r"\expe^{-\iunit\alpha\pauli{z}/2}.")
    rep = D.of("representative")
    frame = D.of("frame")["matrix"]
    out = [D.define("index.element.inverse", "head.sym", "head.order.element")
           + r"A row gives the index $k$ of the element, the symbol of $g$ (sym), the order of the element (ord) and the "
             r"index $k^{-1}$ of its inverse. "
           + D.define("head.class")
           + r"The class of the element is set with its size before its symbol (section~\ref{s:classes}). "
           + r"A row also gives the sign $\theta$ of the element, $-1$ for an antiunitary one (\texttt{signs}).",
           r"The covering map carries $%s$ one to one onto %s, which is isomorphic to %s (the section Symmetry "
           r"operations of its document), so the order and the inverse of the element are those of $g$." % (
               D.sym, magnetic_linked(D.M), L.rotation_linked(D.Gstem)),
           r"The antiunitary representative $\elt{a}$ of the corepresentations of %s (\texttt{representative}) is the "
             r"element over $\varTheta\elt{%s}$, of index %d (CONVENTIONS.pdf, sections 32.1 and 42.1)."
           % (magnetic_linked(D.M), mathify(D.Grot["elements"]["items"][rep]["symbol"]), rep)]
    if ML.identity(frame):
        out.append(r"The frame of %s (\texttt{frame}) is the identity, so the elements of the record of $%s$ are those of "
                   r"$%s$ with the same matrices." % (magnetic_linked(D.M), D.Hsym, D.Gsym))
    else:
        out.append(D.define("matrix.frame") + r"The frame of %s (\texttt{frame}) is the rotation $F = %s$, which carries "
                   r"the elements of the record of $%s$ to their images in $%s$." % (
                       magnetic_linked(D.M), D.display_matrix(frame), D.Hsym, D.Gsym))
    D.w(" ".join(out))
    D.w(CONSTANTS)
    from . import double_latex as DL2
    cells, chars, _ = DL2.matrix_form(D, [it["matrix"] for it in items])
    cells, widths = cells(L.NORMAL_GAP), [chars] * len(items)
    axes = [sum(L.visible(D.val(c)) + 1 for c in it["pole"].get("cartesian", [])) for it in items]
    one_row = max(a + w for a, w in zip(axes, widths)) + 4 <= SECTION_ROW_MAX_WIDTH
    columns = "rlllrrrlrl"
    D.w(r"{\small\setlength{\tabcolsep}{4pt}")
    head = r"$k$ & sym & class & $\det$ & $\theta$ & ord & $k^{-1}$ & $(\alpha,\beta,\gamma)$ & $s$ & $\omega$"
    if one_row:
        D.w(r"\begin{longtable}{@{}%sll@{}}\toprule" % columns)
        D.w(head + r" & $\vv$ & $M(k)$\\\midrule\endhead")
    else:
        D.w(r"\begin{longtable}{@{}%s@{}}\toprule" % columns)
        D.w(head + r"\\")
        D.w(r"\multicolumn{%d}{@{}l@{}}{\quad $\vv$\qquad $M(k)$}\\\midrule\endhead" % len(columns))
    for i, it in enumerate(items):
        row = r"%d & $\cls{%s}$ & $\cls{%s}$ & $%+d$ & $%+d$ & %d & %d & %s & $%+d$ & $%s$" % (
            it["index"], mathify(it["symbol"]), mathify(it["class_label"]), it["det"], it["sign"], it["order"],
            it["inverse"], GR.euler(it["euler"]) if it.get("euler") else "---", it["euler_sign"],
            pi_multiple(it["su2_turn"]))
        if one_row:
            D.w(r"%s & %s & %s%s" % (row, D.vector(it["pole"]), cells[i], row_end(i, len(items))))
        else:
            D.w(row + r"\\*")
            D.w(r"\multicolumn{%d}{@{}l@{}}{\quad %s;\enspace %s}\\\addlinespace[3pt]"
                % (len(columns), D.vector(it["pole"]), cells[i]))
    D.w(r"\bottomrule\end{longtable}}")
    D.w(r"From here on, $g$ stands for the element of $%s$ over $g$, and $\det g$ is its parity." % D.sym)


# An element's axis and matrix share its row of the table of a section's elements when their estimated width stays within
# this many characters: volume II's limit (double_latex.ELEMENT_ROW_MAX_WIDTH) less the column of the sign.
SECTION_ROW_MAX_WIDTH = 44


def section_classes(D):
    """The classes of the section: those of M, the classes of G with their signs, whose elements lift to (g, b(g)); the
    table of volume II's section document (group.section_classes), with the sign of each class."""
    if not D.section_record:
        return
    D.section("Conjugacy classes", "sections 5, 22, 40.2 and 47")
    classes = D.Grot["character_table"]["classes"]
    items = section_lifts(D)
    sign = {it["class_id"]: it["sign"] for it in items}
    first = {}
    for it in items:
        first.setdefault(it["class_id"], it)
    D.w(r"The classes are those of %s, the classes of %s with their signs (\texttt{signs}), whose elements $g$ lift to "
        r"$(g, b(g))$ (section~\ref{s:elements})." % (magnetic_linked(D.M), L.rotation_linked(D.Gstem)))
    D.w(GR.class_legend(D, r"the sign $\theta$ of its elements, the angle $\omega$ of the lift of the rotation part of "
                           r"$g$ (section~\ref{s:elements}) and "))
    D.w(CONSTANTS)
    D.w(r"\begin{longtable}{@{}lrrllrll@{}}\toprule")
    D.w(r"class & size & ord & class of $g^{-1}$ & class of $g^{2}$ & $\theta$ & $\omega$ & $\vv$\\\midrule\endhead")
    for c in classes:
        D.w(r"$\cls{%s}$ & %d & %s & $\cls{%s}$ & $\cls{%s}$ & $%+d$ & $%s$ & %s\\" % (
            D.class_display[c["id"]], c["size"], c["element_order"], D.class_display[c["inverse_class"]],
            D.class_display[c["power_map"]], sign[c["id"]], pi_multiple(first[c["id"]]["su2_turn"]),
            D.vector(c["pole"])))
    D.w(r"\bottomrule\end{longtable}")


def section_corep_irreps(D):
    """The irreps of H with the corepresentations of M that they form (M's corepresentations, the irreps of H that M
    names), as volume III's document of M sets them (representations.corepresentation_irreps)."""
    if not D.section_record:
        return
    D.section("Irreducible representations", "sections 6, 7, 32.1, 32.3, 42.1 and 47")
    coreps = D.of("corepresentations")
    irreps = follow(D.M3["unitary_irreps"])
    symbols = irrep_symbols.entry("rotation", D.Hstem) is not None
    out = [r"The corepresentations of $%s$ are those of %s (\texttt{corepresentations}, CONVENTIONS.pdf, section 47). "
           % (D.sym, magnetic_linked(D.M))
           + r"The covering map carries the unitary elements of $%s$ one to one onto %s, so their irreps are those of $%s$."
           % (D.sym, L.rotation_linked(D.Hstem), D.Hsym),
           D.define("irrep.Delta")
           + r"A row is an irrep $\Lambda$ of $%s$, in the order of %s." % (
               D.Hsym, ML.rotation_section(D.Hstem, "Irreducible representations")),
           D.define("index.dimension", "index.frobenius", "head.irrep", "head.reality", "head.conjugate")
           + r"A row gives its dimension $d$, its Frobenius--Schur indicator $\fsind$, its reality and its complex "
             r"conjugate (conjugate, a dash for the others), as in that section."]
    if symbols:
        out.append(D.define("head.bilbao", "irrep.alias.gamma") + R.symbols_clause("section 6.5"))
    out.append(D.define("head.case.corep", "head.corep")
               + r"A row also gives the indicator $\iota$ of $\Lambda$ under the representative $\elt{a}$ "
                 r"(section~\ref{s:elements}), its case and the corepresentation that contains it (corep), named by its "
                 r"irreps.")
    out.append(r"In case (a), $\iota = +1$ and $\Lambda$ alone forms the corepresentation. In case (b), $\iota = -1$ and "
               r"two copies of $\Lambda$ form it. In case (c), $\iota = 0$ and $\Lambda$ forms it with its partner, "
               r"another irrep.")
    D.w(" ".join(out))
    D.w(R.LOOSE_PAR)
    rows = [["irrep"] + (list(R.SYMBOL_HEAD_WORDS) if symbols else [])
            + [r"$d$", r"$\fsind$", "reality", "conjugate", r"$\iota$", "case", "corep"]]
    of = {}
    for c in coreps:
        of[c["irrep"]] = c
        if c.get("partner"):
            of[c["partner"]] = c
    for ir in irreps:
        nu = ir["frobenius_schur"]
        c = of[ir["id"]]
        iota = c["indicator"]
        rows.append(["$%s$" % L.irrep(ir["display"])]
                    + (R.symbol_cells(ir) if symbols else [])
                    + ["%d" % ir["dim"], "$%s$" % (("%+d" % nu) if nu else "0"), REALITY[nu],
                       "$%s$" % D.irrep_id(ir["conjugate_of"]) if ir["conjugate_of"] is not None else "---",
                       "$%s$" % (("%+d" % iota) if iota else "0"), R.CASES[c["case"]], "$%s$" % D.corep_label(c)])
    sep = R.IRREPS_PAIRS_TABCOLSEP
    D.w(r"{\small\renewcommand{\arraystretch}{%g}\setlength{\tabcolsep}{%gpt}%s"
        r"\begin{longtable}{@{}l%srrllrll@{}}\toprule"
        % (R.DETBOX_STRETCH, sep, snake_mark(sep, labels_width(rows, sep)),
           "l" * len(R.SYMBOL_HEAD_WORDS) if symbols else ""))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_corep_characters(D):
    """The corepresentation table of the section: M's (the pointer corepresentation_table), its rows the corepresentations
    of M, its columns the merged classes of H read on the unitary elements of the section over them, with the residues of
    m of the rows of non-real character as volume III's document of M sets them (representations.corepresentation_table)."""
    if not D.section_record:
        return
    table = D.of("corepresentation_table")
    coreps = D.of("corepresentations")
    D.section("Corepresentation table", "sections 5, 32.3, 33 and 47")
    of = {}
    for c in coreps:
        of[c["irrep"]] = c
    D.w(r"The table is that of %s (\texttt{corepresentation\symbol{95}\allowbreak table}). A row is a corepresentation of "
        r"$%s$, named "
        r"by its irreps (section~\ref{s:irreps}). A column is a merged class of $%s$, the union of a class and of its image "
        r"under $h \mapsto \elt{a} h^{-1} \elt{a}^{-1}$, read on the unitary elements of $%s$ over it. The entry of a row "
        r"is the character of its corepresentation on the class, the sum of the characters of its irreps." % (
            magnetic_linked(D.M), D.sym, D.Hsym, D.sym))
    residues, modulus, apart = section_corep_residues(D, table)
    if residues:
        D.w(D.define("head.parity")
            + r"The listed residues are the $m \bmod %d$ of the kets of the irreps of a row whose character is not real (a "
              r"dash for the other rows). These residues follow %s. " % (
                  modulus, ML.rotation_section(D.Hstem, r"Multiplicities and allowed $m$"))
            + R.exchange_sentence("two rows with complex-conjugate characters",
                                  ", and these residues distinguish them" if apart else ""))
    D.w(CONSTANTS)
    columns = table["classes"]
    rows = [of[row[0]] for row in table["rows"]]
    heads = [r" \cup ".join(r"\cls{%s}" % D.hclass[i] for i in col) for col in columns]
    cells = [[D.val(x) for x in chars] for chars in table["characters"]]
    widths = [max(max(L.visible(r[j]) for r in cells), L.visible(heads[j]) + R.MERGED_EXTRA * (len(columns[j]) - 1))
              + 3 for j in range(len(columns))]
    m_heads = [r"$m \bmod %d$, $J$ even" % modulus, r"$J$ odd"] if residues else []
    m_cells = [[R.residues_text(residues[c["irrep"]][0]), R.residues_text(residues[c["irrep"]][1])]
               if c["irrep"] in residues else ["---", "---"] for c in rows] if residues else []
    extra = sum(max([L.visible(h)] + [L.visible(r[k]) for r in m_cells]) + 3 for k, h in enumerate(m_heads))
    for n in range(1, len(columns) + 1):
        parts = L.chunks(list(range(len(columns))), -(-len(columns) // n))
        if all(sum(widths[j] for j in part) + 8 + (extra if k == len(parts) - 1 else 0) <= R.CHARACTER_GRID_MAX_WIDTH
               for k, part in enumerate(parts)):
            break
    for k, part in enumerate(parts):
        last = m_heads if k == len(parts) - 1 else []
        D.w(r"{\small\setlength{\tabcolsep}{4pt}%s\begin{longtable}{@{}l%s%s@{}}\toprule"
            % (SNAKE_OFF, "c" * len(part), "l" * len(last)))
        D.w(r"$%s$ & %s\\\midrule\endhead" % (D.sym, " & ".join(["$%s$" % heads[j] for j in part] + last)))
        for c, row, m in zip(rows, cells, m_cells or [[]] * len(rows)):
            D.w(r"$%s$ & %s\\" % (D.corep_label(c), " & ".join(["$%s$" % row[j] for j in part] + (m if last else []))))
        D.w(r"\bottomrule\end{longtable}}")


def section_corep_residues(D, table):
    """The rows of the corepresentation table whose character is not real, with the residues of m of the kets of their
    irreps as the record of H lists them (magnetic_latex.Doc.corep_residues, read on the table of M)."""
    from ..exact.value import to_float
    am = D.Hrot["subduction_basis"]["allowed_m"]
    res = {e["irrep_id"]: e for e in am["residues"]}
    values = [[complex(to_float(x)) for x in chars] for chars in table["characters"]]
    out, partner = {}, {}
    for row, chars in zip(table["rows"], values):
        if all(abs(z.imag) < 1e-9 for z in chars):
            continue
        out[row[0]] = (sorted({q for i in row for q in res[i]["even"]}), sorted({q for i in row for q in res[i]["odd"]}))
        mate = [table["rows"][j][0] for j, other in enumerate(values)
                if all(abs(a.conjugate() - b) < 1e-9 for a, b in zip(chars, other))]
        if len(mate) != 1:
            raise ValueError("%s: the row of %s has %d rows of the conjugate character" % (D.name, row[0], len(mate)))
        partner[row[0]] = mate[0]
    apart = all(out[a] != out[b] for a, b in partner.items())
    return out, am["modulus"], apart


def section_lattice_view(D):
    """The subgroup lattice of the section: M's (order, conjugates, normality, normalizer, centralizer and edges, those of
    G's lattice that M's names), each node named by the node of the preimage's lattice that holds the section's subgroup
    over it (the pointers subgroup_lattice.nodes): its kind, magnetic type, symbol and record."""
    own = D.stored["subgroup_lattice"]
    mlat = follow(own["lattice"])
    glat = follow(mlat["lattice"])
    pre = [follow(p) for p in own["nodes"]]
    if len(pre) != len(glat["nodes"]) or [n["node"] for n in pre] != [n["id"] for n in glat["nodes"]]:
        raise ValueError("%s: the lattice's nodes are not one over each node of %s" % (D.name, D.M))
    nodes = []
    for nd, p in zip(glat["nodes"], pre):
        if p["kind"] != "section" or p["order"] != nd["order"]:
            raise ValueError("%s: the node %s is no section of the order of %s" % (D.name, p["id"], nd["id"]))
        nodes.append({"id": nd["id"], "order": nd["order"], "class_size": nd["class_size"], "normal": nd["normal"],
                      "normalizer": nd["normalizer"]["node"], "centralizer": nd["centralizer"]["node"],
                      "magnetic_type": p["magnetic_type"], "symbol": p["symbol"], "record": p["record"],
                      "o3_schoenflies": shown(p["symbol"])})
    return {"nodes": nodes, "edges": glat["edges"]}


def section_lattice(D):
    """The subgroup lattice of the section (section_lattice_view): the diagram, then the table of the classes, each named
    by its class of sections and linked to its record, as the preimage's document sets its lattice (section_subgroups)."""
    if not D.section_record:
        return
    view = section_lattice_view(D)
    nodes = view["nodes"]
    letter = hasse.letters(view)
    drawn = len(nodes) <= DIAGRAM_NODES
    D.section("Subgroup lattice", "sections 15, 36, 47 and 48")
    D.w((lattice_diagram(D, any(n["class_size"] > 1 for n in nodes)) if drawn else
         r"The lattice has more than %d classes and no diagram." % DIAGRAM_NODES)
        + (gray_letter(D, group=D.sym, uses=r" The table uses the same letters." if drawn else "") if letter else "")
        + r" The subgroups of $%s$ are the sections over those of %s, one class over each class of subgroups of $%s$ "
          r"(\texttt{subgroup\symbol{95}lattice}, CONVENTIONS.pdf, section 47). Each class is named by the class of "
          r"sections of the lattice of %s that holds it, a section of the double point groups over a subgroup of magnetic "
          r"type I and of this catalogue over one of magnetic type III. The table lists the classes in the order of the "
          r"classes of subgroups of $%s$ that they lie over. " % (
              D.sym, magnetic_linked(D.M), D.Msym, own_linked(D.P2, "2" + D.M3["group"]["symbol"]), D.Msym)
        + D.define("head.subgroup", "head.magnetic.type", "head.order", "head.conjugates", "head.normal")
        + row_gives("the representative of a class of subgroups", "in the class", "the representative",
                    "its magnetic type (type), ")
        + D.define("head.normalizer", "head.centralizer")
        + also_gives("its normalizer and its centralizer", D.sym, ", by their classes"))
    if drawn:
        for line in hasse.tikz(view, lambda node: node_tex(node["o3_schoenflies"]), fit=True):
            D.w(line)
    by_id = {n["id"]: n for n in nodes}

    def named(n):
        tex = "$%s$" % node_tex(n["o3_schoenflies"])
        if isinstance(n["record"], str):
            cat, stem, _ = target(n["record"])
            link = {"rotation": ROTATION_PDF, "double": DOUBLE_PDF, "magnetic": MAGNETIC_PDF}.get(cat, "%s.pdf") % stem
            tex = r"\href{%s}{%s}" % (link, tex)
        return tex + hasse.letter_tex(letter.get(n["id"]))
    rows = [["subgrp", "type", "order", "conjugates", "normal", "normalizer", "centralizer"]]
    for n in nodes:
        rows.append([named(n), n["magnetic_type"], "%d" % n["order"], "%d" % n["class_size"],
                     "yes" if n["normal"] else "no", named(by_id[n["normalizer"]]), named(by_id[n["centralizer"]])])
    D.w(r"{\small\begin{longtable}{@{}llrrlll@{}}\toprule")
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_tensor_invariants(D):
    """The invariants of the section: M's (the pointer invariants), as volume III's document of M sets them
    (magnetic_latex.section_invariants): the rings of the four images by pointer, and the counts and bases of the
    invariants in a polar vector even under time reversal and an axial vector odd under it."""
    if not D.section_record:
        return
    inv = D.of("invariants")
    D.section("Invariants", "sections 31.2, 35.1, 40.5 and 47")
    outside = any(not isinstance(v["record"], str) for v in D.M3["group"]["images"].values())
    names_them = r"the section Names and structure of the document of %s" % magnetic_linked(D.M)
    D.w(r"An element of $%s$ acts on vectors, tensors and the functions of the directions as its image in %s does "
        r"(CONVENTIONS.pdf, section 40.5), so its invariants are those of %s (\texttt{invariants}). " % (
            D.sym, magnetic_linked(D.M), magnetic_linked(D.M))
        + (r"The invariant polynomials in one vector of a kind are those of the image of that kind that %s names. The "
           r"document of an image in the catalogue sets them in its section Invariant polynomials (\texttt{rings}), and "
           r"the catalogue has no document of an image outside it." % names_them if outside else
           r"The invariant polynomials in one vector of a kind are those of the image of that kind that %s names, in the "
           r"section Invariant polynomials of the image's document (\texttt{rings})." % names_them))
    D.w(r"The couplings of its levels to a quantity are those of %s, and those of its spins are those of its preimage "
        r"%s (the sections Couplings of a level of their documents, CONVENTIONS.pdf, section 45.2)." % (
            magnetic_linked(D.M), own_linked(D.P2, D.P2rec["group"]["symbol"])))
    D.w(vector_pairs_line(D, "Its invariants"))
    # M's pair, its pointers into volume I followed (magnetic/CONVENTIONS.md section 35.1)
    tv = VP.resolved(inv["two_vectors"])
    counts = {(c["a"], c["b"]): c["count"] for c in tv["counts"]}
    top = max(a for a, _ in counts)
    D.w(D.define("index.degree.polar", "index.degree.axial")
        + r"A row is a degree $a$ in a polar vector even under time reversal. A row gives the number of linearly "
          r"independent invariants of degree $a$ in it and $b$ in an axial vector odd under time reversal, for "
          r"$a + b \le %d$." % (top + 1))
    head = ["$a$"] + ["$b = %d$" % b for b in range(1, top + 1)]
    rows = [["%d" % a] + ["%d" % counts[(a, b)] if (a, b) in counts else "" for b in range(1, top + 1)]
            for a in range(1, top + 1)]
    D.w(r"{\small\begin{longtable}{@{}r%s@{}}\toprule" % ("r" * top))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    polynomials = tv["polynomials"]
    if not polynomials:
        return
    if any(len(p["basis"]) != counts[(p["a"], p["b"])] for p in polynomials):
        raise ValueError("%s: a basis of the invariants in two vectors is not of its count" % D.name)
    D.w(D.define("local.component.polar", "local.component.axial")
        + r"The record of %s holds their bases for $a + b \le %d$ (\texttt{polynomials}), in the components $u_{x}$, "
          r"$u_{y}$, $u_{z}$ of the polar vector and $v_{x}$, $v_{y}$, $v_{z}$ of the axial vector. " % (
              magnetic_linked(D.M), max(p["a"] + p["b"] for p in polynomials))
        + D.define("head.polynomial")
        + r"A row is an invariant of the reduced row echelon basis of its degrees (CONVENTIONS.pdf, section 35.1). A row "
          r"gives its degrees $a$ and $b$ and the invariant (polynomial).")
    cells = [["$a$", "$b$", "polynomial"]]
    for p in polynomials:
        for basis in p["basis"]:
            cells.append(["%d" % p["a"], "%d" % p["b"], "$%s$" % D.polynomial(
                basis, symbol=ML.two_vector_monomial, order=sorted(basis, key=ML.monomial_key, reverse=True))])
    D.w(r"{\small\renewcommand{\arraystretch}{%g}%s\begin{longtable}{@{}rrl@{}}\toprule"
        % (ML.POLYNOMIAL_STRETCH, snake_mark(6.0, labels_width(cells, 6.0))))
    D.w(" & ".join(cells[0]) + r"\\\midrule\endhead")
    for r in cells[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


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
    """The products of the corepresentations with a spinor factor, the record's fusion (CONVENTIONS.md section 46): a
    matrix by the line rule (representations.products_form), its rows every corepresentation and its columns the
    spinor ones, else the table of the pairs."""
    if D.section_record:
        return
    fus = D.stored["fusion"]
    D.section("Products of corepresentations", "sections 34, 38 and 46")
    cells = ML.corep_cells(D, fus)
    # the matrix where it fits the line, its long sums on two lines where only that fits
    # (representations.products_form): its rows every corepresentation, its columns the spinor ones,
    # the second factors of the products
    order = fus["corepresentations"]
    rows = [x for x in order if any(a == x for a, _ in cells)]
    cols = [x for x in order if any(b == x for _, b in cells)]
    lines, width = R.products_form(rows, cols, cells, D.label)
    if lines:
        product = (r"Every product $\mathcal{D}_1\irrprod\mathcal{D}_2$ with a spinor factor, equal to "
                   r"$\mathcal{D}_2\irrprod\mathcal{D}_1$, is one corepresentation, in row $\mathcal{D}_1$, column "
                   r"$\mathcal{D}_2$ for $\mathcal{D}_1 \le \mathcal{D}_2$. " if R.one_each(cells) else
                   r"Row $\mathcal{D}_1$, column $\mathcal{D}_2$ gives a product $\mathcal{D}_1\irrprod\mathcal{D}_2$ "
                   r"with a spinor factor, equal to $\mathcal{D}_2\irrprod\mathcal{D}_1$, for "
                   r"$\mathcal{D}_1 \le \mathcal{D}_2$. ")
        D.w(r"The products of two corepresentations of %s are those of its document. " % magnetic_linked(D.M)
            + D.define("matrix.corep.factors") + product
            + r"The rows are the corepresentations in %s, and the columns the spinor ones.%s%s"
            % (COREP_ORDER, " A square has its antisymmetric part in braces." if R.has_braces(cells) else "",
               R.TWO_LINES if lines == 2 else ""))
        R.product_matrix(D, rows, cols, cells, D.label, lines, width)
        return
    D.w(r"The products of two corepresentations of %s are those of its document. " % magnetic_linked(D.M)
        + D.define("matrix.corep.factors")
        + r"A row is a product $\mathcal{D}_1\irrprod\mathcal{D}_2$ with a spinor factor, $\mathcal{D}_1 \le "
          r"\mathcal{D}_2$ in %s. A row gives its factors and the product, a square with its antisymmetric part in "
          r"braces." % COREP_ORDER)
    rows = [(D.label(p["a"]), D.label(p["b"]), R.parts_tex(cells[(p["a"], p["b"])], D.label))
            for p in fus["products"]]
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


# ---------------------------------------------------------------- Spinors and tensors: the couplings of a level
def vector_pairs_line(D, who=None):
    """The line on the invariants in two vectors, those of M (the field invariants of a preimage, or of a section by its
    pointer, section 40.4): `who` names them, by default as the invariants of the document's group."""
    return (r"%s in two vectors of each pair of kinds are those of %s, in the section Invariants of its document "
            r"(\texttt{two\symbol{95}vectors}, \texttt{vector\symbol{95}pairs})." % (
                who or "The invariants of $%s$" % D.sym, magnetic_linked(D.M)))


def section_level_couplings(D):
    """The couplings of the spinor levels of the group (CONVENTIONS.md sections 35.2 and 45.2): a row for each spinor
    corepresentation of dimension 2 or more, then for the restrictions of D^(1/2,+) and D^(3/2,+), and a line on the
    spinor levels of dimension 1, which couple through the multipoles of M (volume III's document of M)."""
    if D.section_record:
        return
    lc = D.stored.get("level_couplings")
    if not lc:
        return
    D.section("Couplings of a level", "sections 35.2 and 45.2")
    levels = lc["levels"]
    spins = [e for e in levels if e["level"].startswith("D(")]
    big = [e for e in levels if e not in spins and e["dimension"] >= 2]
    small = [e for e in levels if e not in spins and e["dimension"] < 2]
    restrictions = [r"\irrJp{\nicefrac{1}{2}}{+1}", r"\irrJp{\nicefrac{3}{2}}{+1}"]
    spin_label = dict(zip([e["level"] for e in spins], restrictions))

    def label(e):
        if e in spins:
            return "$%s$" % spin_label[e["level"]]
        return "$%s$" % D.label(e["level"])
    lead = r"the spinor corepresentations of section~\ref{s:irreps}" if big else None
    D.w(ML.couplings_lead(D, lead, restrictions, r"\grp{Pin^{-}(3)1'}", "spinor corepresentation"))
    ML.couplings_table(D, ML.couplings_rows(big + spins, label))
    if small:
        D.w(r"The spinor %s %s of dimension 1 %s to a quantity only through the multipoles of %s (the section "
            r"Multipoles of its document)." % (
                "levels" if len(small) > 1 else "level", L.listed([label(e) for e in small]),
                "couple" if len(small) > 1 else "couples", magnetic_linked(D.M)))
    else:
        D.w(r"Every spinor level of $%s$ has dimension at least 2, and the couplings of a level through the identity "
            r"are the multipoles of %s (the section Multipoles of its document)." % (D.sym, magnetic_linked(D.M)))
    D.w(vector_pairs_line(D))


# ---------------------------------------------------------------- assembly
PARTS = (
    ("The group", (("identification", section_identification), ("elements", section_operations))),
    ("Representations", (("irreps", section_irreps), ("character_table", section_corep_table),
                         ("corep_matrices", section_corep_matrices), ("symmetrized_powers", section_symmetrized_powers),
                         ("fusion", section_fusion), ("clebsch_gordan", section_clebsch_gordan))),
    ("Subgroups", (("subgroups", section_subgroups), ("subduction", section_splitting),
                   ("level_operators", section_level_operators))),
    ("Angular momentum", (("subduction_parent", section_subduction_parent),)),
    ("Spinors and tensors", (("level_couplings", section_level_couplings),)),
)
# The parts of a section's document (section 47): the sections of volume II's section documents that volume III's document
# of the image M has, in volume II's order and with volume III's titles and keys, the invariants in volume III's part.
SECTION_PARTS = (
    ("The group", (("identification", section_identification), ("elements", section_elements),
                   ("classes", section_classes))),
    ("Representations", (("irreps", section_corep_irreps), ("character_table", section_corep_characters))),
    ("Subgroups", (("subgroups", section_lattice),)),
    ("Tensors", (("invariants", section_tensor_invariants),)),
)


def sections(name, rec, on_section=None):
    """The sections of a document as [(key, text)] (latex.assemble), of a continuous group those of
    magnetic_double_continuous, of a section those of SECTION_PARTS."""
    if rec["schema"] == names.MAGNETIC_DOUBLE_CONTINUOUS_TAG:
        from . import magnetic_double_continuous
        return magnetic_double_continuous.sections(name, rec, on_section)
    if rec["schema"] == names.MAGNETIC_DOUBLE_SECTION_TAG:
        return L.assemble(Doc(rec, name), SECTION_PARTS, on_section)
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
    r"""The title of a document: The $\grp{2C_{3v}}(\grp{C_{3}})$ subgroup of $\grp{Pin^{-}(3)1'}$; for the parent
    itself, the preimage of O(3)1', The group $\grp{Pin^{-}(3)1'}$, as volumes I to III title their parents."""
    if group == PARENT:
        return r"The group $%s$" % group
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
