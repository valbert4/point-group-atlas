r"""The section Symmetry-adapted bases of the documents of the groups of magnetic type III (volume III, and their
preimages in volume IV): the copies of the corepresentations adapted to the representative a (magnetic/CONVENTIONS.md
section 32.4, magnetic-double/CONVENTIONS.md section 42.4), set as volume I sets its bases (angular.py) to J <= 4 in
volume III and J <= 11/2 in volume IV, then the line that names the rest: the record's blocks and the files or the
closed form of the bases of G (2G in volume IV) with the splitting matrices.  A continuous group sets the splitting
matrix of every index by its cases, then its blocks to J <= 4 (volume III) and J <= 7/2 (volume IV).

The four documents read the record through their Doc classes: the magnetic ones (magnetic_latex, magnetic_continuous)
and the magnetic-double ones (magnetic_double_latex, magnetic_double_continuous), which set J and m as half-integers.
"""
from fractions import Fraction

from .. import names
from ..exact.cyclo import Cyc
from ..exact.value import rat
from ..magnetic import bw_scale as BSC
from . import latex as L
from .angular import PRINTED_J, PRINTED_TWOJ, momenta, momentum_of, set_up_to, vector_lines
from .double_latex import follow, half_frac, record_of, target
from .typeset import (CONSTANTS, LOOSE_PAR, TABLE_MAX_WIDTH, VECTOR_LINES_TEXT, code, fill_width, integers,
                      irrep_label, ket, rotation_linked, snake_mark, visible)


def half(D):
    return D.catalogue == "magnetic-double"


def mom(D, value):
    """J or m as the record holds it (2J and 2m in volume IV) in a formula."""
    return half_frac(value) if half(D) else "%s" % value


def mom_cell(D, value):
    return "$%s$" % half_frac(value) if half(D) else "%s" % value


def terms_of(D, blk, vec):
    """One vector of a block as the pieces of its row (angular.enumerated_terms, with this document's J and m).  A
    vector without a `factor` is written c(sum q_m |J m>), c the phase of its first coefficient, when c is a root of
    unity other than +-1 and +-i and that print is no wider (bw_scale.print_form)."""
    J = mom(D, momentum_of(blk, "J"))
    out = []
    if "factor" not in vec:
        unit, qs, _ = BSC.print_form([Cyc.from_json(comp["e"]) for comp in vec["components"]])
        values = [q.to_json() for q in qs]
        for comp, value in zip(vec["components"], values):
            tex, compound = D.factor(value)
            m = mom(D, momentum_of(comp, "m"))
            if out and (compound or not tex.startswith("-")):
                out.append("$+$")
            if compound:
                e = "(" + tex + r")\,"
            elif tex in ("1", "-1"):
                e = tex[:-1]
            else:
                e = tex + r"\,"
            out.append(r"$%s%s$" % (e, ket(J, m)))
        if unit is not None:
            out[0] = r"$%s\,(%s" % (D.coefficient(unit.to_json()), out[0][1:])
            out[-1] = out[-1][:-1] + ")$"
        return out
    for comp in vec["components"]:
        n, d = comp["q"]
        size = Fraction(abs(n), d)
        m = mom(D, momentum_of(comp, "m"))
        body = ket(J, m) if size == 1 else r"%s\,%s" % (D.val(rat(size)), ket(J, m))
        if out:
            out.append("$-$" if n < 0 else "$+$")
        elif n < 0:
            body = "-" + body
        out.append("$%s$" % body)
    out[0] = r"$%s\,(%s" % (D.coefficient(vec["factor"]), out[0][1:])
    out[-1] = out[-1][:-1] + ")$"
    return out


# ---------------------------------------------------------------- the labels of the four documents
def continuous(D):
    return D.stored.get("domain") == "continuous"


def index_value(idx):
    """An index of the record ("3", "3/2") as the number that the subduction tables pass to corep_tex: an int or a
    Fraction, so that the label of a block is the label of the same corepresentation there."""
    q = Fraction(idx)
    return int(q) if q.denominator == 1 else q


def index_plain(idx):
    """An index as the labels of the families write it in their templates: 3, 3/2."""
    q = Fraction(idx)
    return "%d" % q if q.denominator == 1 else "%d/%d" % (q.numerator, q.denominator)


def corep_cell(D, blk):
    """The corepresentation of a block: its label, at its index in a continuous group, as the document's table of the
    subduction from the parent writes it."""
    if continuous(D):
        idx = blk.get("index")
        return D.corep_tex(blk["corepresentation"], index_value(idx) if idx is not None else None)
    return D.corep_label(D.corep_of[blk["corepresentation"]])


def index_text(D, idx):
    """An index of the record ("3", "3/2") as the documents set it: half_frac takes twice the value."""
    q = Fraction(idx)
    if q.denominator == 1:
        return "%d" % q
    return half_frac(q.numerator) if q.denominator == 2 else str(idx)


def g_family_tex(D, f, index=None):
    """The label of the irrep over R of a family of G (volume I) or of the corepresentation of 2G1' (volume II's
    spinor family) at an index, of the family without one, as the document's table Descent of symmetry names its row:
    a complex pair of volume I by the pair's label without the prefix, a complex pair of spinor families by both
    labels."""
    if half(D):
        fam = D.gfam[f] if f in D.gfam else None
        if fam is None:
            return D.family_tex(f, index)
        templates = [fam["label_template"]]
        if fam.get("conjugate_of"):
            templates.append(D.gfam[fam["conjugate_of"]]["label_template"])
    else:
        gdoc = getattr(D, "Gdoc", None)
        pair = gdoc.pair_label.get(f) if gdoc is not None else None
        templates = [pair or {x["id"]: x for x in D.Grec["character_functions"]["irrep_families"]}[f]["label_template"]]
    out = []
    for template in templates:
        if half(D):
            # volume II's spinor families, written as the document's spinor labels (double_continuous.label_tex)
            from .double_continuous import label_tex
            if index is not None:
                template = template.replace("(j", "(%s" % index, 1).replace("(J", "(%s" % index, 1) \
                    if ("(j" in template or "(J" in template) else template.replace("_n", "_%s" % index, 1)
            out.append(label_tex(template))
            continue
        if index is not None:
            if "(J" in template or "(j" in template:
                template = template.replace("J", index).replace("j", index)
            else:
                template = template.replace("_n", "_" + (index if len(index) == 1 else "{%s}" % index))
        out.append(irrep_label(template))
    return r"\,".join(out)


def from_cell(D, blk):
    """The block of G that a copy comes from: its irrep and its copy index."""
    src = blk["from"]
    if continuous(D):
        idx = src.get("index")
        label = g_family_tex(D, src["irrep"], index_plain(idx) if idx is not None else None)
    elif half(D):
        label = D.irrep_id(src["irrep"])
    else:
        label = D.g_irrep(src["irrep"])
    return "$%s, %d$" % (label, src["kappa"])          # one formula: the cell does not wrap on the site


def g_name(D):
    """(the stem of G or 2G, its symbol, its link) of the document."""
    if half(D):
        from .magnetic_double_latex import double_linked
        return D.G2, double_linked(D.G2)
    return D.G, rotation_linked(D.G)


# ---------------------------------------------------------------- the section
def section_bases(D):
    """Symmetry-adapted bases (magnetic type III): the kets, the copies and how they are made, the splitting matrices
    of every index in a continuous group, the table of the blocks to PRINTED_J (PRINTED_TWOJ), and the line naming the
    rest."""
    sb = D.stored.get("subduction_basis")
    if not sb or sb.get("status") != "split":
        return
    en = sb["enumerated"]
    cont = continuous(D)
    D.section("Symmetry-adapted bases", {
        "magnetic": "sections 14, 32.4 and %s" % ("37.4" if cont else "33.1"),
        "magnetic-double": "sections 14, 26, 42.4 and %s" % ("49.4" if cont else "44.1")})
    D.w(CONSTANTS)
    gstem, glink = g_name(D)
    gsym = "$%s$" % (D.G2sym if half(D) else D.Gsym)
    bases_of = r"the bases of %s (the section Symmetry-adapted bases of its document)" % glink
    if half(D):
        D.w(D.define("index.m")
            + r"At half-integer $J$ the kets $\jm{J}{m}$, $m = J, J-1, \dots, -J$, carry $\irrJp{J}{+1}$, and a "
            r"vector is listed by its coefficients $e_m$ as in %s. The bases at integer $J$ are those of %s." % (
                bases_of, magnetic_link(D)))
    else:
        D.w(D.define("index.m")
            + r"The kets $\jm{J}{m}$ are the spherical harmonics, and a vector is listed by its coefficients $e_m$ "
            r"as in %s." % bases_of)
    factored = any("factor" in v for b in en["blocks"] for v in b["vectors"])
    D.w((D.define("index.factor.c", "index.multiplicity.copies") if factored else "")
        + r"The amplitude of $\jm{J}{m}$ is $e_m\sqrt{F_m/\mathrm{tot}}$, with $F_m = (J+m)!\,(J-m)!$ and "
        r"$\mathrm{tot} = \sum_m |e_m|^2F_m$%s." % (
            r", and a vector written $c\sum_m q_m\jm{J}{m}$ has $e_m = c\,q_m$" if factored else ""))
    D.w(r"A block is a copy of a corepresentation of $%s$: its partners obey the partner law of the "
        r"corepresentation on the elements of $%s$, and %s acts on them by the complex conjugate of the unitary part "
        r"of the matrix of the representative (CONVENTIONS.pdf, section %s). The copies are the "
        r"blocks of %s, adapted to time reversal, times the splitting matrices of the field \texttt{splitting}%s, "
        r"each multiplied by the sign that puts the first nonzero coefficient of its partner 1 in the phase form, "
        r"in the order of its components. "
        % (D.sym, h_sym(D), "the antiunitary element whose label is the inverse of the representative's label"
           if half(D) else "the inverse of the representative", "42.4" if half(D) else "32.4", gsym,
           " at the index of each family" if cont else "")
        + D.define("index.copy", "head.from")
        + r"The index $\mult$ numbers the copies of a corepresentation at one $J$ in the irrep order of %s, then "
        r"by the copy index of the block of %s that they come from (from)." % (gsym, gsym))
    if cont:
        splitting_cases(D)
    top = momentum_of(en, "J_max")
    blocks = en["blocks"]
    longest = {}
    for b in blocks:
        for vec in b["vectors"]:
            J = momentum_of(b, "J")
            longest[J] = max(longest.get(J, 0), vector_lines(terms_of(D, b, vec)))
    shown_max = set_up_to(longest) if longest else top
    cap = PRINTED_TWOJ if half(D) else PRINTED_J
    stop = min(shown_max, cap, top)
    js = (r"\nicefrac{1}{2}, \nicefrac{3}{2}, \dots, %s" % mom(D, top) if half(D)
          else integers(en["J_min"], en["J_max"]))
    text = (r"The bases have %d blocks and %d vectors at $J = %s$. %sA row gives a vector of a block at $J$: its "
            r"corepresentation and copy index $\mult$, the irrep and the copy index of the block of %s it comes "
            r"from, the partner index $\intx$ and the vector." % (
                en["block_count"], en["vector_count"], js, D.define("head.vector", "head.corep"), gsym))
    if shown_max < min(cap, top):
        shown = [b for b in blocks if momentum_of(b, "J") <= shown_max]
        text += (r" A vector at $J = %s$ fills more than %s lines, so the table stops at $J = %s$ (%d blocks, %d "
                 r"vectors)." % (mom(D, shown_max + (2 if half(D) else 1)), VECTOR_LINES_TEXT,
                                 mom(D, shown_max), len(shown), sum(len(b["vectors"]) for b in shown)))
    D.w(text)
    rows = []
    for b in blocks:
        J = momentum_of(b, "J")
        if J > stop:
            continue
        label, src = corep_cell(D, b), from_cell(D, b)
        for vec in b["vectors"]:
            rows.append((J, label, b["kappa"], src, vec["mu"], terms_of(D, b, vec)))
    head = ["$J$", "corep", r"$\mult$", "from", r"$\intx$", "vector"]
    width = max(sum(visible(t) + 1 for t in r[5]) for r in rows)
    wrap = width + 16 + max(visible(r[3]) for r in rows) > TABLE_MAX_WIDTH
    fill = fill_width([head] + [[mom_cell(D, J), "$%s$" % label, "%s" % kappa, src, "%s" % mu, " ".join(terms)]
                                for J, label, kappa, src, mu, terms in rows], 5,
                      r"\dimexpr 8\tabcolsep+4pt\relax") if wrap else ""
    D.w(r"{\small\setlength{\tabcolsep}{3pt}%s%s\begin{longtable}{@{}rlrlr@{\hspace{4pt}}%s@{}}\toprule"
        % (fill, snake_mark(3), r">{\RaggedRight\arraybackslash}p{\fillwidth}" if wrap else "l"))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    last = None
    for i, (J, label, kappa, src, mu, terms) in enumerate(rows):
        if last is not None and J != last:
            D.w(r"\midrule")
        last = J
        joined = i + 1 < len(rows) and rows[i + 1][:3] == (J, label, kappa)
        D.w(r"%s & $%s$ & %s & %s & %s & %s\\%s" % (mom_cell(D, J), label, kappa, src, mu, " ".join(terms),
                                                   "*" if joined else ""))
    D.w(r"\bottomrule\end{longtable}}")
    D.w(rest_line(D, sb, stop, top, gstem, gsym))


def h_sym(D):
    return D.H2sym if half(D) else D.Hsym


def magnetic_link(D):
    from .magnetic_double_latex import magnetic_linked
    return magnetic_linked(D.M)


def rest_line(D, sb, stop, top, gstem, glink):
    """The line after the table: the J that the record also holds, and the larger J from the files (an exceptional
    group) or the closed form (an axial or continuous one) of the bases of G with the splitting matrices."""
    step = 2 if half(D) else 1
    out = []
    if stop < top:
        out.append(r"The record (\texttt{subduction\symbol{95}basis.\allowbreak enumerated}) also holds $J = %s$."
                   % momenta(D_mom(D), half(D), stop + step, top))
    if "full_set" in sb:
        fs = follow(sb["full_set"])
        jmax = momentum_of(fs, "J_max")
        out.append(r"The files of the bases of %s ($J \le %s$, \texttt{full\symbol{95}set} of its record) times the "
                   r"splitting matrices give the larger $J$." % (glink, mom(D, jmax)))
    else:
        out.append(r"The closed form of the bases of %s times the splitting matrices gives every larger $J$."
                   % glink)
    return " ".join(out)


class _Mom:
    """momenta() reads D.momentum: J as this document sets it."""

    def __init__(self, D):
        self.D = D

    def momentum(self, value):
        return mom(self.D, value)


def D_mom(D):
    return _Mom(D)


# ---------------------------------------------------------------- the splitting matrices of a continuous group
CONDITION = {"always": "every index"}


def condition_tex(D, cond, symbol):
    """A condition of the cases of a splitting matrix: every index, an even or odd index (n, J or j), or an even or odd
    n - 1/2 at a half-integer index."""
    if cond == "always":
        # a family without an index (such as the trivial one) has no case
        return "every $%s$" % symbol if symbol else ""
    word, parity = cond.rsplit(" ", 1)
    if word.endswith(" - 1/2"):
        return r"$%s - \tfrac{1}{2}$ %s" % (word[:-6], parity)
    return "$%s$ %s" % (word, parity)


def splitting_cases(D):
    """The splitting matrix S of every member of each family of G over R: its cases by the parity of the index, S as a
    matrix, or in a spherical group as the multiple of the identity."""
    rows = []
    for e in D.stored["splitting"]:
        sym = e.get("index")
        # the index j of a spinor family of Pin^-(3) as the documents write it, J
        sym = "J" if sym == "j" else sym
        f = e["irrep"]
        glabel = g_family_tex(D, f, sym)
        dhat = sum(len(blk["cases"][0].get("partners", [])) for blk in e["blocks"])
        for blk in e["blocks"]:
            idx = blk.get("index")
            label = D.corep_tex(blk["corepresentation"], "J" if idx == "j" else idx)
            for c in blk["cases"]:
                rows.append(("$%s$" % glabel, "$%s$" % label, condition_tex(D, c["condition"], sym),
                             s_tex(D, c, dhat)))
    spherical = any("diagonal" in c for e in D.stored["splitting"] for blk in e["blocks"] for c in blk["cases"])
    D.w(D.define("matrix.intertwiner", "head.case")
        + r"The table gives the splitting matrix $S$ of each family of %s over $\mathbb{R}$ (irrep) and each "
        r"corepresentation of its restriction (corep), by the case of the index%s." % (
            g_name(D)[1], ", as the multiple of the identity" if spherical else ""))
    D.w(r"{\small\setlength{\tabcolsep}{4pt}%s\begin{longtable}{@{}llll@{}}\toprule" % snake_mark(4))
    D.w(r"irrep & corep & case & $S$\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def s_tex(D, case, dhat):
    """A splitting matrix E / sqrt(N) as a matrix of exact values, or its multiple of the identity."""
    from ..exact.cyclo import Cyc
    from ..tables.clebsch_gordan import inv as cyc_inverse
    import math
    N = Cyc.from_json(case["N"])
    q = N.as_fraction() if N.is_rational() else None
    root = None
    if q is not None:
        a, b = q.numerator, q.denominator
        ra, rb = math.isqrt(a), math.isqrt(b)
        root = (ra, rb) if ra * ra == a and rb * rb == b else None
    def scaled(v):
        x = Cyc.from_json(v)
        if root is not None:
            return (x * Cyc.rational(Fraction(root[1], root[0]))).to_json()
        return x.to_json()
    if "diagonal" in case:
        return ("$%s$" % D.val(scaled(case["diagonal"])) if root is not None else
                r"$%s/\sqrt{%s}$" % (D.val(case["diagonal"]), D.val(case["N"])))
    cols = len(case["partners"])
    M = [[{"f": "q", "v": [0, 1]} for _ in range(cols)] for _ in range(dhat)]
    for p in case["partners"]:
        for t in p["terms"]:
            M[t["i"] - 1][p["mu"] - 1] = t["e"]
    if root is not None:
        M = [[scaled(x) for x in row] for row in M]
        return D.matrix(M)
    return r"%s$/\sqrt{%s}$" % (D.matrix(M), D.val(case["N"]))
