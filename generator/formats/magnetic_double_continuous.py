r"""A record of a continuous group of Magnetic double as a LaTeX document, magnetic-double/data/latex/<2M>.tex
(magnetic-double/CONVENTIONS.md section 49).

Its parts are those of the finite documents of the catalogue (magnetic_double_latex.py), with their keys, each section
in the form that a document of a continuous group of volume III gives it (magnetic_continuous.py): Class space in place
of Symmetry operations (the components of 2G, their signs and the squares and inverses of the antiunitary elements under
the law of section 40.2), Families of irreps in place of Irreducible representations (the spinor families of 2H with
their cases), the corepresentation table on the components of 2H, the matrices N, the symmetrized powers, the products
and the Clebsch-Gordan coefficients by families, Closed subgroups in place of Subgroup lattice (the preimages and the
sections over volume III's closed subgroups), Descent of symmetry and Subduction from Pin^-(3)1'.  The characters are
written in the angle omega of the lift, as volume II's documents write them (double_continuous.py).  A value of a
document is a field of the record, or a value of a record that the record points to."""
import re
import types
from fractions import Fraction as F

from .. import names
from . import double_continuous as DCN
from . import hasse
from . import latex as L
from . import bw_bases as BB
from . import md_spinors as MS
from . import magnetic_continuous as MC
from . import magnetic_double_latex as MDL
from . import magnetic_latex as ML
from . import representations as R
from .double_latex import follow, half_frac, record_of, target
from .magnetic_double_latex import (COMPLEX_CONJUGATE, DOUBLE_PDF, PARENT, double_linked, group_cells,
                                    magnetic_linked, msym, own_linked, section_of)
from .angular import PARENT_RULE
from .subgroups import gray_letter
from .typeset import (CONSTANTS, SNAKE_OFF, TEXT_WIDTH, fill_width, index_tex, irrep_label, labels_width, multiple,
                      row_end, snake_mark)

ZERO, ONE = {"f": "q", "v": [0, 1]}, {"f": "q", "v": [1, 1]}
EXACT = {"1": ONE, "-1": {"f": "q", "v": [-1, 1]}, "i": {"M": 4, "c": [[0, 1], [1, 1]], "f": "cyc"},
         "-i": {"M": 4, "c": [[0, 1], [-1, 1]], "f": "cyc"}}
# the antiunitary representative over the element at angle 0 of a component of 2G
AT_ZERO = {"iCphi": r"\elt{\lift{i}}", "sv": r"\elt{\lift{\sigma}_v}(0)", "c2p": r"\elt{\lift{C}_2'}(0)"}
# the square (E-bar g^2) and the inverse (E-bar g^-1) of the antiunitary element Theta g of a component, under the law
SQUARE = {"Cphi": r"\elt{\lift{C}}(2\omega + 2\pi)", "iCphi": r"\elt{\lift{C}}(2\omega + 2\pi)",
          "sv": r"\elt{E}", "c2p": r"\elt{E}"}
INVERSE = {"Cphi": r"\varTheta\elt{\lift{C}}(2\pi - \omega)", "iCphi": r"\varTheta\elt{\lift{i}\,\lift{C}}(2\pi - \omega)",
           "sv": r"\varTheta\elt{\lift{\sigma}_v}(\psi)", "c2p": r"\varTheta\elt{\lift{C}_2'}(\psi)"}
# the matrix N of the spinor kets, the record's formula of the entry in the row of m and the column of -m
SPINOR_KETS_N = {"(-1)^(j+m), m = j, ..., -j": "(-1)^{J+m}"}


def abstract_tex(s):
    """An abstract type of section 49.1: SO(2) x Z_2, Pin^-(2) o Z_4 x Z_2, SU(2) o Z_4 (o the central product)."""
    out = []
    for tok in re.split(r"( x | o )", s):
        if tok == " x ":
            out.append(r"\dirprod ")
        elif tok == " o ":
            out.append(r"\centprod ")
        else:
            out.append(DCN.abstract_tex(tok))
    return "".join(out)


def fraction(v):
    if isinstance(v, dict):
        return F(*v["v"])
    return F(v)


class Doc(L.Document):
    """A document of a continuous group of Magnetic double: the record, M of volume III, 2G and 2H of volume II (whose
    document class double_continuous.Doc writes their characters and components), G and H of volume I."""

    catalogue = "magnetic-double"

    def __init__(self, rec, name):
        g = rec["group"]
        self.stored = rec
        self.section_record = False
        self.M = target(g["cover_of"])[1]
        self.M3 = record_of("magnetic", self.M)
        self.grey = g["magnetic_type"] == "II"
        g3 = self.M3["group"]
        self.Gstem = target(g3["G"])[1]
        self.Hstem = self.Gstem if self.grey else target(g3["H"])[1]
        self.G2 = target(g["G"])[1]
        self.H2 = self.G2 if self.grey else target(g["H"])[1]
        self.G2rec, self.H2rec = record_of("double", self.G2), record_of("double", self.H2)
        self.Grot, self.Hrot = record_of("rotation", self.Gstem), record_of("rotation", self.Hstem)
        values = {k: rec[k] for k in rec}
        values["character_functions"] = self.H2rec["character_functions"]
        super().__init__(values, None, name)
        self.dc = DCN.Doc(self.H2rec, self.H2)
        self.gc = DCN.Doc(self.G2rec, self.G2)
        self.spherical = self.Hstem in names.SPHERICAL
        self.sym = msym(g["symbol"])
        self.Msym = msym(g3["symbol"])
        self.G2sym = DCN.DL.pgrp(self.G2rec["group"]["symbol"])
        self.H2sym = DCN.DL.pgrp(self.H2rec["group"]["symbol"])
        self.vfam = {f["id"]: f for f in self.Hrot["character_functions"]["irrep_families"]}
        self.gfam = {f["id"]: f for f in self.G2rec["character_functions"]["irrep_families"]}
        self.coreps = rec["corepresentations"]
        self.vector = self.M3["corepresentations"]
        self.corep_of = {}
        for c in self.vector + self.coreps:
            self.corep_of[c["family"]] = c
            if c.get("partner"):
                self.corep_of[c["partner"]] = c
        self.spinor_ids = {c["family"] for c in self.coreps} | {c["partner"] for c in self.coreps if c.get("partner")}

    # labels
    def family_tex(self, f, index=None):
        r"""The label of a family of 2H (spinor, volume II's) or of H (vector, Rotation's) at an index: an expression
        ("n", "2n", "n+n'"), a number, or none (the family's label)."""
        if f in self.families:
            fam = self.families[f]
            template = fam["label_template"]
            if index is None:
                return DCN.label_tex(template)
            if isinstance(index, (dict, int, F)):
                n = fraction(index)
                inst = next((x for x in fam["instances"] if fraction(x["index"]) == n), None)
                text = inst["label"] if inst else template.replace("_n", "_%s" % half_text(n)).replace(
                    "(j", "(%s" % half_text(n))
                return DCN.label_tex(text)
            text = str(index)
            if template.startswith("D^(j"):
                return DCN.label_tex(template.replace("(j", "(%s" % index_text(text), 1))
            # |n-n'| as a vector family's label writes it (typeset.irrep_label), one form in both kinds
            text = re.sub(r"\|([^|]*)\|", r"\\lvert \1\\rvert", text)
            return DCN.label_tex(template.replace("_n", "_%s" % text, 1))
        fam = self.vfam[f]
        template = fam["label_template"]
        if index is not None:
            text = str(index) if not isinstance(index, dict) else half_text(fraction(index))
            if template.startswith("D^(J"):
                template = template.replace("J", text, 1)
            else:
                template = template.replace("_n", "_" + (text if text.isdigit() and len(text) == 1 else "{%s}" % text))
        return irrep_label(template)

    def corep_tex(self, f, index=None):
        """The label of a corepresentation by its irreps (sections 32.3 and 42.3), at an index."""
        c = self.corep_of[f]
        out = self.family_tex(c["family"], index)
        if c["case"] == "b":
            return out + r"\," + out
        return out + r"\," + self.family_tex(c["partner"], index) if c["case"] == "c" else out

    def corep_label(self, c):
        return self.corep_tex(c["family"])

    def term_tex(self, t):
        """A term of a decomposition: a corepresentation at its index with its multiplicity, or the direct sum over a
        range of its index."""
        if "index_range" in t:
            r = t["index_range"]
            first, last = index_text(r["from"]), index_text(r["to"])
            sym = r["symbol"].replace("j", "J")
            if r["step"] == 1:
                limits = "_{%s=%s}^{%s}" % (sym, first, last)
            else:
                second = half_frac_text(fraction_of_text(r["from"]) + r["step"])
                limits = r"_{%s=%s,%s,\dots,%s}" % (sym, first, second, last)
            m = "" if t["multiplicity"] == 1 else r"c_{K}\,"
            return r"\bigoplus%s %s%s" % (limits, m, self.corep_tex(t["corepresentation"], sym))
        return multiple(t["multiplicity"], self.corep_tex(t["corepresentation"], t.get("index")))

    def sum_tex(self, terms):
        return r" \oplus ".join(self.term_tex(t) for t in terms) or "0"

    def half_frac(self, two):
        return half_frac(two)

    def character(self, t, c, sym="n"):
        """A character (a trig in psi) on a component as a formula in omega, as volume II's documents write it."""
        return self.dc.family_character(t, c, sym)


def half_text(n):
    """A half-odd or whole index as the labels of volume II write it: 3/2, 2."""
    n = F(n)
    return str(n.numerator) if n.denominator == 1 else "%d/%d" % (n.numerator, n.denominator)


def half_frac_text(n):
    n = F(n)
    return str(n.numerator) if n.denominator == 1 else r"\tfrac{%d}{%d}" % (n.numerator, n.denominator)


def fraction_of_text(s):
    return F(s)


def index_text(s):
    r"""An index expression of a range: "2j" -> 2J, "1/2" -> \tfrac{1}{2}, "|J1-j2|" -> |J_1 - J_2|."""
    s = str(s)
    if re.fullmatch(r"\d+/\d+|\d+", s):
        return half_frac_text(F(s))
    s = s.replace("j1", "J_1").replace("j2", "J_2").replace("J1", "J_1").replace("J2", "J_2").replace("j", "J")
    s = s.replace("-", " - ").replace("+", " + ")
    return s.replace("|", r"\lvert ", 1).replace("|", r"\rvert", 1) if s.count("|") == 2 else s


# ---------------------------------------------------------------- The group: Names and structure
ROWS = (("symbol", "magnetic_type", "cover_of", "G", "H"),
        ("abstract_type",),
        ("normalizer", "centralizer"),
        ("alternative_names", "hermann_mauguin"))


def representative(D):
    if D.grey:
        return r"\varTheta"
    rep = D.stored["representative"]
    if rep["turn"] != [0, 1]:
        raise ValueError("%s: a representative at another angle" % D.name)
    return r"\varTheta" + AT_ZERO[rep["component"]]


def section_identification(D):
    """The table of the record's group block, then the sentences that read it."""
    g = D.stored["group"]
    D.section("Names and structure", "sections 2, 20.4, 30.4, 40.5 and 49.1")
    cells = []
    for theme in ROWS:
        rows = []
        for k in theme:
            if k not in g:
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
                cell = double_linked(D.H2) + ", index 2"
            elif k == "abstract_type":
                cell = "$%s$" % abstract_tex(follow(v) if "#" in v else v)
            elif k in ("normalizer", "centralizer"):
                cell = group_cells(v, k)
            elif k == "alternative_names":
                # the symbol with the prefix 2 of a spherical preimage, linked to the document as volume II links the
                # other names of its records
                cell = ", ".join(own_linked(D.name, a["symbol"]) for a in v)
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
                   r"section 40.1). The field \texttt{subgroup} names the entry of $%s$ among the closed subgroups of "
                   r"the record of $%s$." % (D.sym, D.H2sym, D.G2sym, D.H2sym, D.G2sym))
    out.append(r"The field \texttt{cover\symbol{95}of} names the magnetic group %s that it covers, and %s "
               r"(CONVENTIONS.pdf, section 40.4)." % (
                   magnetic_linked(D.M), r"\texttt{G} names the preimage of its group" if D.grey
                   else r"\texttt{G} and \texttt{H} name the preimages of its groups"))
    out.append(D.define("relation.central")
               + r"The abstract type is that of section 49.1, where $\centprod$ is the product of two groups whose "
                 r"elements $\elt{\barred{E}}$ are identified. The group is continuous, so it has no identifier of "
                 r"[GAP25] (\texttt{gap\symbol{95}smallgroup\symbol{95}id}).")
    out.append(r"The fields \texttt{normalizer} and \texttt{centralizer} are taken in $%s$." % PARENT)
    out.append(r"An element of $%s$ acts on vectors, tensors and the functions of the directions as its image in $%s$ "
               r"does (CONVENTIONS.pdf, section 40.5). The document of %s sets its images, tensor properties, "
               r"multipoles and invariants." % (D.sym, D.Msym, magnetic_linked(D.M)))
    D.w(" ".join(out))


# ---------------------------------------------------------------- The group: Class space
def section_class_space(D):
    """The components of the class space of 2G with the signs of the elements of 2M over them (magnetic type III), and
    the square and the inverse of each antiunitary element under the law of section 40.2 (antiunitary_components)."""
    comps = D.G2rec["character_functions"]["class_space"]["components"]
    anti = {x["component"]: x for x in D.stored["antiunitary_components"]}
    if not D.grey:
        signs = D.stored["signs"]
        if [x["component"] for x in signs] != [c["id"] for c in comps]:
            raise ValueError("%s: the signs are not those of the components of 2G" % D.name)
    for c, x in anti.items():
        arc = D.G2rec["character_functions"]["class_space"]["components"][[y["id"] for y in comps].index(c)]["kind"]
        want = ({"component": "Cphi", "t_multiplier": 2, "t_offset": [1, 1]} if arc == "arc"
                else {"component": "Cphi", "turn": [0, 1]})
        if x["square"] != want:
            raise ValueError("%s: the square of the antiunitary elements of %s" % (D.name, c))
    atoms = any(c["kind"] == "atom" for c in comps)
    D.section("Class space", "sections 21, 29.1, 40.2 and 49.1")
    text = [D.define("head.component", *(["mark.atom"] if atoms else []))
            + r"A row is a component of the class space of $%s$, as in %s." % (D.G2sym, section_of(D.G2, "Class space")),
            D.define("head.element", "angle.omega", *(["angle.psi"] if atoms else []))
            + r"A row gives the element $\elt{g}$ at each angle"]
    if D.grey:
        text[-1] += (r". Each element $\elt{g}$ of $%s$ lies in $%s$ with the antiunitary element $\varTheta\elt{g}$, "
                     r"whose square $\elt{\barred{E}}\elt{g}^{2}$ and inverse $\varTheta\elt{\barred{E}}\elt{g}^{-1}$ "
                     r"follow from the law of CONVENTIONS.pdf, section 40.2 (\texttt{antiunitary\symbol{95}components}); "
                     r"the row gives both." % (D.G2sym, D.sym))
    else:
        text[-1] += (r" and the sign $\theta$ of the element of $%s$ over it (\texttt{signs}). An element of sign $-1$ is "
                     r"antiunitary, the product $\varTheta\elt{g}$ of time reversal and an element $\elt{g}$ of $%s$ "
                     r"outside $%s$. The row of such an element gives its square $\elt{\barred{E}}\elt{g}^{2}$ and its "
                     r"inverse $\varTheta\elt{\barred{E}}\elt{g}^{-1}$, which follow from the law of CONVENTIONS.pdf, "
                     r"section 40.2 (\texttt{antiunitary\symbol{95}components})." % (D.sym, D.G2sym, D.H2sym))
    text.append(r"The antiunitary representative $\elt{a}$ of the corepresentations is $%s$%s." % (
        representative(D), "" if D.grey else r" (\texttt{representative})"))
    if not D.grey:
        text.append(r"The field \texttt{frame} names the frame of %s, the identity, so the elements of the record of $%s$ "
                    r"are those of $%s$ with the same matrices." % (magnetic_linked(D.M), D.H2sym, D.G2sym))
    D.w(" ".join(text))
    head = ["component", "element"] + ([] if D.grey else [r"$\theta$"]) + ["square", "inverse"]
    rows = []
    sign = {} if D.grey else {x["component"]: x["sign"] for x in D.stored["signs"]}
    for c in comps:
        cid = c["id"]
        row = ["$%s$" % DCN.COMPONENT_DISPLAY[cid], "$%s$" % DCN.COMPONENT_ELEMENT[cid]]
        if not D.grey:
            row.append("$%+d$" % sign[cid])
        if cid in anti:
            row += ["$%s$" % SQUARE[cid], "$%s$" % INVERSE[cid]]
        else:
            row += ["---", "---"]
        rows.append(row)
    D.w(r"{\small%s\begin{longtable}{@{}ll%sll@{}}\toprule" % (SNAKE_OFF, "" if D.grey else "r"))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    if not D.grey:
        D.w(r"A dash stands for an element of $%s$, which is unitary." % D.H2sym)


# ---------------------------------------------------------------- Representations: families
def index_range(fam):
    """The range of the index of a family: n >= 1/2, J >= 1/2."""
    ix = fam["index"]
    if ix.get("kind") != "family":
        return "---"
    sym = ix["symbol"].replace("j", "J")
    return r"$%s \ge %s$" % (sym, half_frac_text(fraction(ix["min"])))


def dimension(d):
    return "%d" % d if isinstance(d, int) else "$2J+1$"


def section_families(D):
    """The spinor families of 2H, each with its indicator (magnetic type III: the characters at the squares, whose Haar
    integral it is), its case and the corepresentation that it lies in (sections 42.1 and 49.2)."""
    families = [D.families[f] for f in D.families]
    pairs = any(f.get("conjugate_of") for f in families)
    joined = any(c["case"] == "c" for c in D.coreps)
    D.section("Families of irreps", "sections 7, 23, 29.2, 42.1 and 49.2")
    legend = [
        D.define("irrep.Delta", "head.family.irreps")
        + r"A row is a family of spinor irreps $\Lambda$ of $%s$, the preimage of the subgroup of the unitary elements of "
          r"$%s$, in the order of %s." % (D.H2sym, D.Msym, section_of(D.H2, "Families of irreps")),
        D.define("index.dimension", "index.frobenius", "head.index.family", *(["head.conjugate"] if pairs else []))
        + r"A row gives its dimension $d$, its Frobenius--Schur indicator $\fsind$%s, as in that section." % (
            r", the range of the index of its irreps and the family of the complex-conjugate irreps (conjugate)"
            if pairs else r" and the range of the index of its irreps")]
    if D.grey:
        legend.append(
            D.define("head.case.corep", "head.corep")
            + r"A row also gives the case of $\Lambda$ and the corepresentation that contains it (corep), named by its "
              r"irreps. In magnetic type II the indicator of a spinor irrep is $-\fsind$, so a pseudoreal family alone "
              r"is of case (a)%s." % (r", and a complex family forms a corepresentation of case (c) with its conjugate"
                                      if joined else ""))
        D.w(" ".join(legend))
    else:
        comps = [x["component"] for x in D.coreps[0]["indicator"]["integral"]]
        legend += [
            D.define("function.character", "angle.omega")
            + r"A row also gives the character $\irchar{\Lambda}(\elt{b}^2)$ at the squares of the antiunitary elements "
              r"$\elt{b} = \varTheta\elt{g}$, on %s of $%s$ outside $%s$ (section~\ref{s:elements}). The indicator "
              r"$\iota$ of $\Lambda$ under the representative $\elt{a}$ is the Haar integral of this character over "
              r"these elements, of mass 1%s (CONVENTIONS.pdf, section 49.2)." % (
                  "the component" if len(comps) == 1 else "each component", D.G2sym, D.H2sym, MC.masses(D, comps)),
            D.define("head.case.corep", "head.corep")
            + r"A row also gives $\iota$, which is the same for every index, the case of $\Lambda$ and the "
              r"corepresentation that contains it (corep), named by its irreps.",
            r"In case (a), $\iota = +1$ and $\Lambda$ alone forms the corepresentation."
            + (r" In case (c), $\iota = 0$ and $\Lambda$ forms it with its partner, another family." if joined else "")]
        D.w(" ".join(legend))
    D.w(CONSTANTS)
    head = (["family", "$d$", r"$\fsind$", "index"] + (["conjugate"] if pairs else [])
            + ([] if D.grey else ["$%s$" % DCN.COMPONENT_DISPLAY[c] for c in comps] + [r"$\iota$"])
            + ["case", "corep"])
    rows = [head]
    for f in families:
        c = D.corep_of[f["id"]]
        nu = f["frobenius_schur"]
        row = ["$%s$" % D.family_tex(f["id"]), dimension(f["dim"]), "$%s$" % ("%+d" % nu if nu else "0"),
               index_range(f)]
        if pairs:
            row.append("$%s$" % D.family_tex(f["conjugate_of"]) if f.get("conjugate_of") else "---")
        if not D.grey:
            values = {x["component"]: x["chi"] for x in c["indicator"]["integral"]}
            if f["id"] != c["family"]:
                values = {k: MC.conjugate_trig(t) for k, t in values.items()}
            row += ["$%s$" % D.character(values[x], x) for x in comps]
            iota = c["indicator"]["value"]
            row.append("$%s$" % ("%+d" % iota if iota else "0"))
        rows.append(row + [R.CASES[c["case"]], "$%s$" % D.corep_label(c)])
    D.w(r"{\small%s\begin{longtable}{@{}lrrl%s%sll@{}}\toprule" % (
        snake_mark(6.0, labels_width(rows, 6.0)), "l" if pairs else "", "" if D.grey else "l" * len(comps) + "r"))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the corepresentation table
def section_corep_table(D):
    """The characters of the spinor corepresentations on the components of 2H, whose classes are merged (sections 43
    and 49.4)."""
    table = D.stored["corepresentation_table"]
    D.section("Corepresentation table", "sections 29.1, 43 and 49.4")
    merged = (r"the union of a class and of the class of the inverses of its elements" if D.grey
              else r"the union of a class and of its image under $h \mapsto \elt{a} h^{-1} \elt{a}^{-1}$")
    H = {c["id"]: c for c in follow(D.stored["class_space"])["components"]}
    folded = [x["component"] for x in table["classes"] if H[x["component"]]["kind"] == "arc"
              and x["t1"] != H[x["component"]]["coordinate"]["t1"]]
    legend = [D.define("head.index.family")
              + r"A row is a family of spinor corepresentations of $%s$, named by its irreps "
                r"(section~\ref{s:irreps}), with the range of its index (index)." % D.sym,
              r"A column is a component of the class space of $%s$ (%s). Its merged classes are each %s." % (
                  D.H2sym, section_of(D.H2, "Class space"), merged)]
    if folded:
        legend.append(D.define("angle.omega") + r"The classes at the angles $\omega$ and $-\omega$ are merged, so that "
                                               r"$\omega$ runs from $0$ to $2\pi$.")
    else:
        legend.append(r"Each merged class of $%s$ is one class." % D.sym)
    legend.append(D.define("angle.omega")
                  + r"The entry of a row is the character of its corepresentations on the classes, the sum of the "
                    r"characters of its irreps, in the angle $\omega$ of the lift. The rows on which "
                    r"$\elt{\barred{E}}$ acts as $+1$ are those of the corepresentation table of %s, read on the "
                    r"elements over its classes (CONVENTIONS.pdf, section 43)." % magnetic_linked(D.M))
    D.w(" ".join(legend))
    D.w(CONSTANTS)
    comps = [x["component"] for x in table["classes"]]
    rows = [["$%s$" % D.sym, "index"] + ["$%s$" % DCN.COMPONENT_DISPLAY[c] for c in comps]]
    for row, chars in zip(table["rows"], table["characters"]):
        c = D.corep_of[row[0]]
        rows.append(["$%s$" % D.corep_label(c), index_range(D.families[row[0]])]
                    + ["$%s$" % D.character(chars[x], x) for x in comps])
    D.w(r"{\small%s\begin{longtable}{@{}ll%s@{}}\toprule" % (snake_mark(6.0, labels_width(rows, 6.0)),
                                                            "l" * len(comps)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the matrices N
def section_corep_matrices(D):
    """The matrix N of the representative in each family of spinor corepresentations of case (a) (sections 42.2 and
    49.3)."""
    joined = any(c["case"] == "c" for c in D.coreps)
    planes = any(not D.spherical and len(c["N"].get("diag") or c["N"]["antidiag"]) == 2
                 for c in D.coreps if "N" in c)
    D.section("Corepresentation matrices", "sections 23.3, 26.1, 42.2 and 49.3")
    D.w(r"A unitary element $h$ acts in a spinor corepresentation $\mathcal{D}$ by the transposes "
        r"$D^{\Lambda}(h)^{\top}$ of the matrices of its irreps $\Lambda$ (%s).%s The representative $\elt{a} = %s$ acts "
        r"by a unitary matrix times the complex conjugation $K$." % (
            section_of(D.H2, "Representation matrices"),
            r" The basis of a family of dimension 2 is that of its matrices there, the kets $\jm{n}{-n}$ and "
            r"$\jm{n}{n}$." if planes else "", representative(D)))
    a2 = (r"$\elt{a}^2 = \elt{\barred{E}}$, so that $D^{\Lambda}(\elt{a}^2)^{\top} = -1$" if (
        D.grey or D.stored["representative"]["component"] == "iCphi") else r"$\elt{a}^2 = \elt{E}$")
    D.w(r"In case (a), $\mathcal{D}(\elt{a}) = NK$%s." % (
        r". In case (c), $\mathcal{D}(\elt{a}) = \left(\begin{smallmatrix} 0 & D^{\Lambda}(\elt{a}^2)^{\top} \\ 1 & 0 "
        r"\end{smallmatrix}\right) K$, with %s, and no matrix $N$" % a2 if joined else ""))
    D.w(COMPLEX_CONJUGATE)
    if D.spherical:
        (formula,) = {c["N"]["antidiag"] for c in D.coreps}
        if formula not in SPINOR_KETS_N:
            raise ValueError("%s: the matrix N %s" % (D.name, formula))
        D.w(D.define("matrix.reversal.kets")
            + r"The matrix $N$ has the rows and columns of the kets $\jm{J}{m}$, $m = J, J-1, \dots, -J$, and is the "
              r"matrix $U_{\varTheta}$ of time reversal on them (CONVENTIONS.pdf, sections 41.1 and 49.3):")
        D.equation("N", r"N_{m,m'} = %s\,\delta_{m',-m}." % SPINOR_KETS_N[formula])
        return
    D.w(r"A row is a family of spinor corepresentations, by its irreps. A row gives its case and its matrix $N$%s, "
        r"which is the same for every index." % (" (a dash in case (c))" if joined else ""))
    D.w(CONSTANTS)
    rows = [["corep", "case", "$N$"]]
    for c in D.coreps:
        cell = "---"
        if c["case"] != "c":
            v = c["N"]
            entries = v.get("diag") or v["antidiag"]
            d = len(entries)
            matrix = [[ZERO] * d for _ in range(d)]
            for i, x in enumerate(entries):
                matrix[i][i if v["form"] == "diagonal" else d - 1 - i] = EXACT[x]
            cell = D.matrix(matrix)
        rows.append(["$%s$" % D.corep_label(c), R.CASES[c["case"]], cell])
    D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for i, r in enumerate(rows[1:]):
        D.w(" & ".join(r) + (row_end(i, len(rows) - 1) if planes else r"\\"))
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the powers
def section_symmetrized_powers(D):
    """The decompositions of the symmetrized square, the antisymmetrized square (into corepresentations of M) and the
    symmetrized cube (into spinor corepresentations) of each family of spinor corepresentations, as functions of its
    index (sections 45 and 49.4)."""
    D.section("Symmetrized powers", "sections 34, 45 and 49.4")
    powers = D.stored["symmetrized_powers"]
    if D.spherical:
        return spherical_powers(D, powers)
    D.w(r"A row is a family of spinor corepresentations $\mathcal{D}$ of $%s$, named by its irreps. " % D.sym
        + D.define("operator.power.symmetrized", "operator.power.antisymmetrized")
        + r"A row gives the decompositions of its symmetrized square $\sympow{\mathcal{D}}{2}$ and of its antisymmetrized "
          r"square $\altpow{\mathcal{D}}{2}$ into the corepresentations of %s, on which $\elt{\barred{E}}$ acts as $+1$, "
          r"and that of its symmetrized cube $\sympow{\mathcal{D}}{3}$ into spinor corepresentations, as functions of "
          r"the index. A power of dimension 0 has the entry 0." % magnetic_linked(D.M))
    rows = [["corep"] + ["$%s$" % h for _, h in ML.POWERS]]
    for x in powers:
        rows.append(["$%s$" % D.corep_label(D.corep_of[x["corepresentation"]])]
                    + ["$%s$" % D.sum_tex(x[key]) for key, _ in ML.POWERS])
    D.w(r"{\small%s\begin{longtable}{@{}llll@{}}\toprule" % snake_mark(6.0, ML.sums_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def spherical_powers(D, powers):
    """The powers of the corepresentations D^(J) of 2SO3-1p, 2O3-1p and 2O3-SO3: the rules for every half-integer J,
    and the cubes for the J of the record."""
    one = len(powers) == 1
    label = D.corep_tex(powers[0]["corepresentation"]) if one else r"\irrJp{J}{p}"
    D.w(D.define("operator.power.symmetrized", "operator.power.antisymmetrized")
        + r"The symmetrized square $\sympow{\mathcal{D}}{2}$, the antisymmetrized square $\altpow{\mathcal{D}}{2}$ and "
          r"the symmetrized cube $\sympow{\mathcal{D}}{3}$ of the spinor corepresentation $\mathcal{D} = %s$ of $%s$, "
          r"at half-integer $J$, decompose as" % (label, D.sym))
    lines = []
    for x in powers[:1]:
        for key, head in ML.POWERS:
            rhs = D.sum_tex(x[key])
            if not one and key == "symmetrized_cube":
                rhs = rhs.replace(D.corep_tex(x["corepresentation"], "K"), r"\irrJp{K}{p}")
            lines.append(r"{}%s &= %s" % (head, rhs))
    D.equation("powers", r"\begin{aligned}%s,\end{aligned}" % r",\\".join(lines))
    D.w(D.define("index.cube", "index.generating.variable")
        + r"where $c_{K}$ is the coefficient of $t^{3J-K}$ in")
    D.equation("cube", r"\frac{(1-t^{2J+1})(1-t^{2J+2})(1-t^{2J+3})}{(1-t^{2})(1-t^{3})}.")
    D.w(r"The squares are corepresentations of %s%s. A row is an angular momentum $J$. A row gives the decomposition "
        r"of the symmetrized cube%s." % (magnetic_linked(D.M), r", of parity $+$" if not one else "",
                                         "" if one else r", at either parity $p$"))
    rows = [["$J$", "$%s$" % ML.POWERS[2][1]]]
    for x in powers[0]["cubes"]:
        text = r" \oplus ".join(multiple(t["multiplicity"], D.corep_tex(t["corepresentation"], t["index"]))
                                for t in x["terms"])
        if not one:
            text = re.sub(r"\\irrJp\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{\+\}", r"\\irrJp{\1}{p}", text)
        rows.append(["$%s$" % half_frac_text(fraction(x["j"])), "$%s$" % text])
    D.w(r"{\small\begin{longtable}{@{}rl@{}}\toprule")
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the products
def condition_tex(cond, both):
    """A condition of a family law as a formula: volume III's, or one with the parity of the vector index among the
    three (section 49.5): "m > n, m even" -> n > n', n even."""
    if cond == "always":
        return ""
    parts = [p.strip() for p in cond.split(",")]
    out = []
    for p in parts:
        m = re.fullmatch(r"(m|m\+n) (even|odd)", p)
        if m:
            var = R.factor_indices(m.group(1), both).replace("+", " + ")
            out.append(r"%s \text{ %s}" % (var, m.group(2)))
        else:
            out.append(MC.condition_tex(p, both))
    return r",\ ".join(out)


def rule_rows(D, rules):
    """The rows (lhs, rhs, condition) of the family laws, each rule set once: the products of a vector and a spinor
    factor and of two spinor factors are set alike, and where they follow one rule a single row gives it, with the
    condition of the two spinor factors, "always" or m != n (a vector index never equals a spinor index, so the rule of
    a vector and a spinor factor, "always", holds there too).  The vector factors come first, so a rule of two spinor
    factors meets the rule of a vector and a spinor factor that it joins."""
    out, mixed_rows = [], {}
    for r in rules:
        both = "index" in r["a"] and "index" in r["b"]
        terms = []
        for t in r["terms"]:
            if "index_range" in t:
                terms.append(D.term_tex(t))
            else:
                terms.append(multiple(t["multiplicity"], MC.indexed(D, t, both)))
        row = (r"%s\irrprod %s" % (MC.indexed(D, r["a"], both), MC.indexed(D, r["b"], both)),
               r"\oplus ".join(terms), condition_tex(r["condition"], both))
        mixed = (r["a"]["corepresentation"] in D.spinor_ids) != (r["b"]["corepresentation"] in D.spinor_ids)
        if both and not D.spherical and mixed and r["condition"] == "always":
            mixed_rows[row[:2]] = len(out)
        elif both and not D.spherical and not mixed and r["condition"] in ("always", "m != n") and \
                row[:2] in mixed_rows:
            out[mixed_rows.pop(row[:2])] = row
            continue
        elif row in out:
            continue
        out.append(row)
    return out


ORDER = (r"the order of the corepresentations of the corepresentation table of the magnetic group, then the order of "
         r"section~\ref{s:character_table}")


def section_fusion(D):
    """The products of the families of corepresentations with a spinor factor, the record's family laws (sections 46
    and 49.5)."""
    fus = D.stored["fusion"]
    D.section("Products of corepresentations", "sections 46 and 49.5")
    rows = rule_rows(D, fus["rules"])
    sym = fus["index_symbols"]
    if D.spherical:
        D.w(D.define("index.J12")
            + r"The products with a spinor factor of the corepresentations, the vector ones of %s and the spinor ones, "
              r"decompose as follows, where a vector corepresentation has an integer index and a spinor one a "
              r"half-integer index:" % magnetic_linked(D.M))
        R.rules_align(D, rows)
        D.w(MC.SQUARES)
        return
    a, b = (index_tex(R.factor_indices(sym["a"])), index_tex(R.factor_indices(sym["b"])))
    D.w(r"A row is a rule for the products of two families of corepresentations with a spinor factor, the first in %s. "
        % ORDER + D.define("index.family")
        + r"A row gives the product of the families, of indices $%s$ and $%s$, and its decomposition, with the "
          r"condition on the indices where the rule has one. A vector index is an integer and a spinor index is "
          r"half-odd, so the two are never equal. Where the products of a vector and a spinor factor and those of two "
          r"spinor factors follow one rule, a single row gives it. The products of two corepresentations of the "
          r"magnetic group are those of %s (\texttt{vector\symbol{95}products}). %s" % (
              a, b, magnetic_linked(D.M), MC.SQUARES))
    rules_table(D, rows)


def rules_table(D, rows):
    """The rules lhs = rhs, condition, as representations.rules_table sets them, with the sign = in the cell of the right
    side, so that a table set in copies (typeset.snake_plan) shows no sign in the cells that fill its last copy."""
    D.w(r"{\small\begin{longtable}{@{}lll@{}}\toprule")
    for lhs, rhs, cond in rows:
        D.w(r"$%s$ & ${}= %s$ & %s\\" % (lhs, rhs, "$%s$" % cond if cond else ""))
    D.w(r"\bottomrule\end{longtable}}")


def corep_dim(D, ref):
    c = D.corep_of[ref["corepresentation"]]
    fam = D.families.get(c["family"]) or D.vfam[c["family"]]
    return fam["dim"] * (2 if c["case"] == "c" else 1)


def section_clebsch_gordan(D):
    """The Clebsch-Gordan coefficients of the families with a spinor factor (sections 46 and 49.5): for an axial group
    the record's blocks, each with the condition of its family law, a block of two factors of dimension 1 left out (its
    entry 1); for 2SO3-1p, 2O3-1p and 2O3-SO3 the sentence on volume II's SU(2) blocks and their phases."""
    cg = D.stored["clebsch_gordan"]
    if D.spherical:
        D.section("Clebsch--Gordan coefficients", "sections 24, 46 and 49.5")
        phases = set()
        for p in cg["products"]:
            entry = follow(p["table"])
            tj = [int(F(x[3:-1]) * 2) for x in (p["a"], p["b"])]
            for c in p["couplings"]:
                t = int(F(c["c"][3:-1]) * 2)
                J = next(x for x in tj + [t] if x % 2 == 0) // 2
                phases.add((c["phase"], J % 2))
            if not entry["path"].startswith("data/clebsch_gordan/SU2/"):
                raise ValueError("%s: a table %s" % (D.name, entry["path"]))
        if phases not in ({("1", 0), ("1", 1)}, {("1", 0), ("i", 1)}):
            raise ValueError("%s: phases that follow no rule: %s" % (D.name, sorted(phases)))
        phase = (r"times $\iunit$ when the integer one of $J_1$, $J_2$ and $J$ is odd and times 1 otherwise"
                 if ("i", 1) in phases else "with the phase 1")
        D.w(r"Each block of $\irrJ{J_1}\irrprod\irrJ{J_2}\to\irrJ{J}$ with a spinor factor and $J_1 \le J_2 \le %d$ is "
            r"that of %s %s (\texttt{table}, \texttt{product}, \texttt{phase}), on the kets of section 49.3 "
            r"(CONVENTIONS.pdf, section 49.5)%s. The section Clebsch--Gordan coefficients of that document sets the "
            r"blocks." % (cg["twoJ_max_tabulated"] // 2, double_linked("SU2"), phase,
                          r"; the coefficients do not depend on the parities, and the result has the parity $p_1 p_2$"
                          if D.M == "O3-1p" else ""))
        return
    D.section("Clebsch--Gordan coefficients", "sections 24, 38, 46 and 49.5")
    blocks, shown, ones, conditions, parity, kinds = [], [], False, False, False, False
    for p in cg["products"]:
        both = "index" in p["a"] and "index" in p["b"]
        cond = condition_tex(p["condition"], both)
        parity |= "even" in p["condition"] or "odd" in p["condition"]
        # the kinds of two factors with indices, whose labels a vector and a spinor family share, so that no heading
        # prints twice with different coefficients
        mixed = (p["a"]["corepresentation"] in D.spinor_ids) != (p["b"]["corepresentation"] in D.spinor_ids)
        note = ("a vector and a spinor factor" if mixed else "two spinor factors") if both else ""
        for c in p["couplings"]:
            if corep_dim(D, p["a"]) == corep_dim(D, p["b"]) == 1:
                if c["N"] != ONE or [[(t["i"], t["k"], t["e"]) for t in q["terms"]] for q in c["partners"]] != [
                        [(1, 1, ONE)]]:
                    raise ValueError("%s: a block of two factors of dimension 1 that is not (1)" % D.name)
                ones = True
                continue
            shown.append(c)
            conditions |= bool(cond)
            kinds |= bool(note)
            blocks.append((p, (MC.indexed(D, p["a"], both), MC.indexed(D, p["b"], both), MC.indexed(D, c["c"], both)),
                           c, cond, note))
    if not blocks:
        D.w(R.one_dimensional_sentence("corepresentation"))
        return
    ML.copy_sentences(D, "sections 46 and 49.5", " at every pair of indices of its family law")
    D.w(r"The partners of a corepresentation of dimension 2 are the basis of the matrices of its irrep, or its two "
        r"irreps in case (c) (CONVENTIONS.pdf, sections 42.2 and 49.3).")
    table = ML.blocks_of(D, blocks)
    ML.blocks_legend(D, shown, "".join([
        r" Where both factors carry an index, the product is followed by their kinds, a vector and a spinor factor or "
        r"two spinor factors, since the labels of a vector and of a spinor family are alike." if kinds else "",
        r" A condition on $n$ and $n'$ follows the product where the block holds only under it." if conditions else "",
        r" A condition may name the parity of the vector index among the three, $n$ or $n + n'$, since the matrices of "
        r"the spinor families of $%s$ carry the factor $\iunit^{2n}$ (CONVENTIONS.pdf, section 49.5)." % D.H2sym
        if parity else "",
        r" A block whose two factors have dimension 1 is left out, and its one entry has the value 1." if ones
        else ""]), R.continued(table))
    R.coupling_table(D, table, ML.BLOCKS_HEAD)


# ---------------------------------------------------------------- Subgroups: Closed subgroups
def shown_symbol(stem):
    """The symbol of a record of volume II or of this catalogue by its name, with the names C_s for C1v and C_i for S2 of
    the closed subgroups of volume III (names.display_symbol): 2C1v -> 2C_s, 2C2h-C1v -> 2C_2h(C_s), C1v-C1 -> C_s(C_1),
    and a spherical preimage by its name (names.magnetic_double_symbol), 2SO3-1p -> SU(2)1'; a section of the second
    class, b at the end of its name, without its b."""
    two = stem.startswith("2")
    base = stem[1:] if two else stem
    base = base[:-1] if base.endswith("b") and not base.endswith("1p") else base
    return names.magnetic_double_symbol(names.display_symbol(base)) if two else names.display_symbol(base)


def double_shown(symbol):
    """The symbol of a record of volume II with the names C_s for C_1v and C_1h and C_i for S_2 of volume III's closed
    subgroups: 2C_1v -> 2C_s, S_2b -> C_ib, SU(2) unchanged."""
    return re.sub(r"(?<![A-Za-z_])S_2(?![0-9])", "C_i", re.sub(r"C_1[vh](?![0-9])", "C_s", symbol))


def linked_record(pointer):
    """A record of volume II or of this catalogue, linked to its document, by its symbol as volume III's closed subgroups
    write it (shown_symbol, double_shown); a section of the second class with the mark of the second class."""
    cat, stem = target(pointer)[0], target(pointer)[1]
    second = stem.endswith("b") and not stem.endswith("1p")
    if cat == "double":
        symbol = double_shown(record_of("double", stem)["group"]["symbol"])
        symbol = symbol[:-1] if second and symbol.endswith("b") else symbol
        from .double_latex import pgrp
        tex = "$%s%s$" % (pgrp(symbol), r"\secondclass" if second else "")
        return r"\href{%s}{%s}" % (DOUBLE_PDF % stem, tex)
    tex = "$%s%s$" % (msym(shown_symbol(stem)), r"\secondclass" if second else "")
    return r"\href{%s.pdf}{%s}" % (stem, tex) if stem in names.MAGNETIC_DOUBLE_NAMES else tex


def section_subgroups(D):
    """The closed subgroups of M (volume III's list, by pointer), each with its preimage in 2M and the section records
    over it by record name (sections 47 and 49.6)."""
    sc = D.stored["subgroup_classes"]
    classes = follow(sc["classes"])
    # K as volume III's document of M writes it: its stored symbol (C_s and C_i as there), with the gray letter of the
    # classes of one symbol (magnetic_continuous.same_symbols); the cutoff N of its finite list as there
    letter = MC.same_symbols(classes["finite"])
    _, finite = MC.closed_subgroups(types.SimpleNamespace(stored={"subgroup_classes": classes}, grey=D.grey))
    cutoff = max(x["family"]["N"] for x in finite if x["family"])
    D.section("Closed subgroups", "sections 15, 36, 47 and 49.6")
    D.w(r"A row is a class of closed subgroups $\grp{K}$ of %s, in the order of the section Closed subgroups of its "
        r"document (\texttt{classes}), with its symbol there. A row gives the preimage $\grp{2K}$ of $\grp{K}$ in $%s$, "
        r"by its record (\texttt{preimage}), and the sections over $\grp{K}$, the subgroups of $%s$ that hold no "
        r"$\elt{\barred{E}}$ and map onto $\grp{K}$ one to one, by their records (\texttt{sections}, CONVENTIONS.pdf, "
        r"section 47). A continuous $\grp{K}$ has no section, and a dash stands for none." % (
            magnetic_linked(D.M), D.sym, D.sym)
        + (gray_letter(D, group=D.Msym, uses="") if letter else "")
        + r" Of the axial families, the record holds the members with at most %d rotations about the principal axis "
          r"(\texttt{subgroup\symbol{95}classes})." % cutoff)
    rows = [["$\\grp{K}$", "preimage", "sections"]]
    for key in ("continuous", "finite"):
        for x, e in zip(classes[key], sc[key]):
            k = "$%s$" % msym(MC.shown_symbol(x["symbol"])) + hasse.letter_tex(letter.get(id(x)))
            rows.append([k, linked_record(e["preimage"]), ", ".join(linked_record(s) for s in e["sections"]) or "---"])
    D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Subgroups: Descent of symmetry
def section_splitting(D):
    """The splitting table: each spinor corepresentation of 2G1' restricted to 2M (sections 44.1 and 49.4)."""
    if D.grey:
        return
    D.section("Descent of symmetry", "sections 44.1 and 49.4")
    D.w(r"A row is a family of spinor corepresentations of $%s1'$, named by the spinor irreps of $%s$ that it contains, a "
        r"pseudoreal family alone and a complex family with its conjugate (%s). A row gives its restriction to $%s$ "
        r"(\texttt{splitting}), as a function of the index, the Kramers pairs that the magnetic order splits." % (
            D.G2sym, D.G2sym, section_of(D.G2, "Families of irreps"), D.sym))
    rows = [["$%s1'$" % D.G2sym, "$%s$" % D.sym]]
    for x in D.stored["splitting"]:
        fam = D.gfam[x["irrep"]]
        label = DCN.label_tex(fam["label_template"])
        if fam.get("conjugate_of"):
            label += r"\," + DCN.label_tex(D.gfam[fam["conjugate_of"]]["label_template"])
        rows.append(["$%s$" % label, "$%s$" % D.sum_tex(x["terms"])])
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_level_operators(D):
    """The operators inside a spinor level (magnetic type III): for each family of spinor corepresentations with a
    member of dimension 2 or more, the irreps of G over R of the Hermitian operators on its space as functions of the
    index, as the record's level_operators gives them (sections 45.1 and 49.4)."""
    if D.grey:
        return
    stored = D.stored.get("level_operators")
    if not stored:
        return
    from .typeset import rotation_linked
    Gdoc = L.Document(D.Grot, None, D.Gstem)

    def g_label(f, index=None):
        template = Gdoc.pair_label.get(f) or Gdoc.families[f]["label_template"]
        if index is not None:
            text = str(index)
            if template.startswith("D^(J"):
                template = template.replace("(J", "(%s" % text, 1)
            else:
                template = template.replace("_n", "_" + (text if text.isdigit() and len(text) == 1 else "{%s}" % text))
        return irrep_label(template)

    def g_term(t):
        if "index_range" in t:
            r = t["index_range"]
            first, last = index_text(r["from"]), index_text(r["to"])
            limits = ("_{%s=%s}^{%s}" % (r["symbol"], first, last) if r["step"] == 1 else
                      r"_{%s=%s,%d,\dots,%s}" % (r["symbol"], first, int(r["from"]) + r["step"], last))
            return r"\bigoplus%s %s" % (limits, g_label(t["irrep"], r["symbol"]))
        return multiple(t["multiplicity"], g_label(t["irrep"], t.get("index")))
    D.section("Operators inside a level", "sections 34.1, 45.1 and 49.4")
    D.w(r"A row is a family of spinor corepresentations of $%s$, named by its irreps, whose members of dimension 2 or "
        r"more are spinor levels. " % D.sym
        + D.define("head.operators")
        + r"A row gives the irreps $\Gamma$ of %s over $\mathbb{R}$ in the Hermitian operators on the space of each "
          r"member, with their multiplicities (operators), as functions of the index. A quantity even under time "
          r"reversal that transforms as $\Gamma$ acts inside the level once for each copy of $\Gamma$ "
          r"(CONVENTIONS.pdf, sections 34.1 and 45.1). A quantity odd under time reversal acts once for each copy of the "
          r"product of $\Gamma$ and the irrep of $%s$ with kernel $%s$. Each of these actions has one real "
          r"constant, or a complex one when $\Gamma$ is a complex pair. The trivial irrep occurs once in each row, and "
          r"a quantity of another irrep of the row can split the level in first order." % (
              rotation_linked(D.Gstem), L.grp(names.schoenflies_of(D.Gstem)), L.grp(names.schoenflies_of(D.Hstem))))
    rows = [["corep", "operators"]]
    for x in stored:
        rows.append(["$%s$" % D.corep_tex(x["corepresentation"], x.get("index")),
                     "$%s$" % r" \oplus ".join(g_term(t) for t in x["terms"])])
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Angular momentum: subduction from the parent
def section_subduction_parent(D):
    """The rule of the spinor corepresentations in D^(J,p) of Pin^-(3)1' for every half-integer J, and their
    multiplicities for 2J <= twoJ_max at both parities (sections 44.2 and 49.4)."""
    sub = D.stored["subduction_corepresentations"]
    D.section(r"Subduction from \texorpdfstring{$%s$}{%s}" % (PARENT, PARENT_TEXT), "sections 25.1, 41.1, 44.2 and 49.4")
    rule = rule_tex(D)
    D.w(D.define("index.J", "index.parity")
        + r"At half-integer $J$, the spinor corepresentation $\irrJp{J}{p}$ of $%s$ has angular momentum $J$ and parity "
          r"$p$ ($\ptag{g}$ for $p = +1$, $\ptag{u}$ for $p = -1$), and time reversal acts on its kets as in "
          r"CONVENTIONS.pdf, section 41.1. A spinor corepresentation occurs in its restriction to $%s$ as often as its "
          r"first irrep occurs in the restriction to $%s$ (%s). For every half-integer $J$ (\texttt{rule})," % (
              PARENT, D.sym, D.H2sym, section_of(D.H2, r"Subduction from $\grp{Pin^{-}(3)}$")))
    D.equation("pinrule", r"\begin{aligned}%s\end{aligned}" % (rule + ".") if r"\\" in rule else rule + ".")
    if D.spherical:
        D.w(r"The record also holds the restrictions for $J \le %s$ (\texttt{subduction\symbol{95}corepresentations})."
            % half_frac_text(F(sub["twoJ_max"], 2)))
        return
    same = sub["g"] == sub["u"]
    D.w(r"A row is a half-integer $J \le %s$. A row gives the restriction of $\irrJp{J}{p}$ to $%s$." % (
        half_frac_text(F(sub["twoJ_max"], 2)), D.sym))
    for par, sign in (("g", "+"), ("u", "-")):
        if same and par == "u":
            continue
        D.w(r"\paragraph{Parity %s.}" % (r"$\ptag{g}$ and $\ptag{u}$ ($p = \pm1$)" if same
                                          else r"$\ptag{%s}$ ($p = %s1$)" % (par, sign)))
        if same:
            D.w(r"The restriction does not depend on the parity, so one table gives both.")
        head = r"$\restr{\irrJp{J}{%s}}{%s}$" % ("p" if same else sign, D.sym)
        rows = [["$J$", head]] + [["$%s$" % half_frac_text(F(2 * k + 1, 2)), "$%s$" % D.sum_tex(terms)]
                                  for k, terms in enumerate(sub[par])]
        width = ML.sums_width(rows, 6.0)
        if width > TEXT_WIDTH - WRAP_SLACK:
            # a row wider than the text breaks after a sign of the direct sum, in a paragraph column
            D.w(r"{\small%s%s\begin{longtable}{@{}r>{\RaggedRight\arraybackslash}p{\fillwidth}@{}}\toprule" % (
                fill_width(rows, 1), SNAKE_OFF))
        else:
            D.w(r"{\small%s\begin{longtable}{@{}rl@{}}\toprule" % snake_mark(6.0, width))
        D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
        for r in rows[1:]:
            D.w(" & ".join(r) + r"\\")
        D.w(r"\bottomrule\end{longtable}}")


# The subduction table: a table whose estimated width comes within this many points of the text width breaks its rows.
WRAP_SLACK = 24
PARENT_TEXT = r"Pin\unichar{8315}(3)1\unichar{8242}"
# a pair of case (c) in the rule of 2H, joined as one corepresentation (section 42.3)
JOINED = ((r"(\conjpair{1}\irr{e}_{n}\oplus\conjpair{2}\irr{e}_{n})", r"\conjpair{1}\irr{e}_{n}\,\conjpair{2}\irr{e}_{n}"),
          (r"(\conjpair{1}\irr{e}_{n,\ptag{g}}\oplus\conjpair{2}\irr{e}_{n,\ptag{g}})",
           r"\conjpair{1}\irr{e}_{n,\ptag{g}}\,\conjpair{2}\irr{e}_{n,\ptag{g}}"))


def rule_tex(D):
    """The record's rule for the restriction of D^(J,p) to 2M: the rule of the record of 2H with its pairs of case (c)
    joined, as the document of 2H sets it (angular.PARENT_RULE)."""
    text = D.H2rec["subduction_parent"]["rule"]
    rhs, tag = PARENT_RULE[text]
    joined = any(c["case"] == "c" for c in D.coreps)
    if joined:
        for a, b in JOINED:
            rhs = rhs.replace(a, b)
        if r"(\conjpair" in rhs:
            raise ValueError("%s: a pair left in the rule" % D.name)
    own = D.stored["subduction_corepresentations"]["rule"].partition(" = ")[2].strip()
    mine = text.partition(" = ")[2].strip()
    if joined:
        for x in ("", ",x"):
            mine = mine.replace("(1E_n%s + 2E_n%s)" % (x, x), "1E_n%s 2E_n%s" % (x, x))
    if own != mine:
        raise ValueError("%s: the rule %s is not that of %s" % (D.name, own, D.H2))
    if tag is None:
        return r"\restr{\irrJp{J}{p}}{%s} = %s" % (D.sym, rhs)
    return r"\restr{\irrJp{J}{+}}{%s} &= %s,\\\restr{\irrJp{J}{-}}{%s} &= %s" % (
        D.sym, rhs, D.sym, rhs.replace(r"\ptag{g}", r"\ptag{%s}" % tag))


# ---------------------------------------------------------------- assembly
# ---------------------------------------------------------------- Spinors and tensors: the couplings of a level
def section_level_couplings(D):
    """The couplings of the spinor levels of the group (CONVENTIONS.md sections 37.8 and 49.7), in the part Spinors and
    tensors: the rules of the spinor families, the table of their members up to the cap and of the restrictions of
    D^(1/2,+) and D^(3/2,+), and a line on the members of dimension 1, which couple through the multipoles of M."""
    lc = D.stored.get("level_couplings")
    if not lc:
        return
    D.section("Couplings of a level", "sections 37.8 and 49.7")
    D.half = D.spherical
    restrictions = [r"\irrJp{\nicefrac{1}{2}}{+1}", r"\irrJp{\nicefrac{3}{2}}{+1}"]
    parent = r"\grp{Pin^{-}(3)1'}"
    spins = (None if D.spherical else
             r"the restrictions of $%s$ and $%s$ of $%s$" % (restrictions[0], restrictions[1], parent))
    index = "J" if D.spherical else "n"
    rank = "K" if D.spherical else "J"

    def label(f, n):
        return D.corep_tex(f, n)

    MC.couplings_section(D, lc, label, spins, restrictions, parent, (index, rank),
                         r"the multipoles of %s (the section Multipoles of its document)." % magnetic_linked(D.M),
                         spinor="spinor ")
    D.w(MDL.vector_pairs_line(D))


PARTS = (
    ("The group", (("identification", section_identification), ("elements", section_class_space))),
    ("Representations", (("irreps", section_families), ("character_table", section_corep_table),
                         ("corep_matrices", section_corep_matrices), ("symmetrized_powers", section_symmetrized_powers),
                         ("fusion", section_fusion), ("clebsch_gordan", section_clebsch_gordan))),
    ("Subgroups", (("subgroups", section_subgroups), ("subduction", section_splitting),
                   ("level_operators", section_level_operators))),
    ("Angular momentum", (("subduction_parent", section_subduction_parent), ("bases", BB.section_bases))),
    ("Spinors and tensors", (("level_couplings", section_level_couplings), ("spin_orbitals", MS.section_spin_orbitals),
                             ("invariants", MS.section_invariants))),
)


def sections(name, rec, on_section=None):
    """The sections of a document as [(key, text)] (latex.assemble)."""
    return L.assemble(Doc(rec, name), PARTS, on_section)
