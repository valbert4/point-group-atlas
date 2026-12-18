r"""The section Couplings of a level of the documents of volumes I and II (rotation/CONVENTIONS.md sections 13.4 and
16.2, double/CONVENTIONS.md sections 26.5 and 29.7): a row for each level of dimension 2 or more and for each
restriction, with the numbers of couplings to a polar and to an axial quantity at the ranks l = 0 to 4, the
coefficients of degrees 0 to 4 of its series in a polar vector (the column k.p, from vector_series), the two g numbers
of the couplings of axial rank 1, the kinds and ranks up to 2 that split the level in first order, and the least rank
at which a quantity splits it; in a continuous group first the rule of each family for each kind, its conditions with
the rank written l (\ell).  A last line names the levels of dimension 1, which couple through the identity alone, and
points to the trivial irrep's numbers in the section Subduction from O(3) (of the document of G in volume II).  The
section key is level_couplings, as in volumes III and IV, the table's heads the records head.couplings.* of the
registry."""
import re
from fractions import Fraction as F

from .typeset import TEXT_WIDTH, label_width, listed, rotation_linked, snake_mark

KINDS = ("polar", "axial")
# The head of the column k.p, and its estimated width (pt, the \small font: two bold letters and the dot between).
KP = r"$\mathbf{k}\cdot\mathbf{p}$"
KP_WIDTH = 19.0
HEAD = ["level", "$d$", "polar", "axial", KP, r"\mbox{$\mathnormal{g}$ span}", r"\mbox{$\mathnormal{g}$ rank}",
        "splits", "first"]
SPEC = "lrlllrrlr"
# The columns of a table set in two blocks: the counts and k.p, then the other numbers, each with the level; and, when
# the first of these blocks would come within SLACK of the text width, k.p in the second block (table()).
BLOCKS = ([0, 1, 2, 3, 4], [0, 5, 6, 7, 8])
BLOCKS_KP_SECOND = ([0, 1, 2, 3], [0, 4, 5, 6, 7, 8])
# The series of a level that the column k.p reads (vector_series), and its degrees.
KP_SERIES = "polar"
KP_TOP = 4
# A table whose estimated width comes within this many points of the text width is set in two blocks.
SLACK = 12


def series_coefficients(series, top=KP_TOP):
    """The coefficients of t^0 to t^top of a series in the form of rotation/CONVENTIONS.md section 14: the numerator's
    coefficients over the product of the factors 1 - t^a of its denominator (the zero series has no numerator)."""
    out = [0] * (top + 1)
    for n, c in enumerate(series.get("numerator", [])[:top + 1]):
        out[n] = c
    for a in series.get("denominator", []):
        for n in range(a, top + 1):
            out[n] += out[n - a]
    return out


def kp_cell(series, kind=KP_SERIES):
    """The cell of the column k.p: the coefficients of degrees 0 to 4 of the level's series of `kind`, joined as the
    counts are."""
    return "~".join("%d" % c for c in series_coefficients(series["series"][kind]))


def series_by_level(record):
    """{(level, index): the entry of vector_series of that level} of a record."""
    return {(e["level"], e.get("index")): e for e in record.get("vector_series", [])}
# The estimated widths (pt, the \small font) of the characters of the cells other than the levels: a digit, a space or
# a nonbreaking space, a comma, a dash of ---, an uppercase and a lowercase letter.
GLYPHS = {"~": 3.0, " ": 3.0, ",": 2.5, "-": 3.0}
DIGIT, UPPER, LOWER = 4.5, 7.5, 4.6
RULE_ATOMS = {"even": "%s even", "odd": "%s odd", "<": "%s < %s", ">=": r"%s \ge %s", "<=": r"%s \le %s",
              ">": "%s > %s"}


def splits_cell(splits):
    """The kinds and ranks up to 2 that split a level in first order: each kind by its name, then its ranks."""
    out = ["%s~%s" % (k, ",".join("%d" % r for r in splits[k])) for k in KINDS if k in splits]
    return "~".join(out) if out else "---"


def rows_of(entries, label, series):
    """The rows of the table: the level and its dimension, the counts of the two kinds at the ranks 0 to 4, the
    coefficients of degrees 0 to 4 of its series in a polar vector (`series`, by level and index), the two g numbers,
    the first-order splitters and the least rank that splits the level."""
    rows = []
    for e in entries:
        p = e["properties"]
        first = p.get("first_rank_splitting")
        rows.append([label(e), "%d" % e["dimension"]]
                    + ["~".join("%d" % c for c in e["rows"][k]["count"]) for k in KINDS]
                    + [kp_cell(series[(e["level"], e.get("index"))])]
                    + ["%d" % p["operator_span"], "%d" % p["g_matrix_rank"], splits_cell(p["splits_first_order"]),
                       "%d" % first if first is not None else "---"])
    return rows


def cell_width(cell):
    """The estimated width (pt) of a cell: a level by label_width, a number, a list of counts or of splitters, or a
    head by its characters, the g of the heads g span and g rank as a letter, the head k.p by KP_WIDTH."""
    if cell == KP:
        return KP_WIDTH
    cell = re.sub(r"\\mbox\{(.*)\}\Z", r"\1", cell).replace(r"$\mathnormal{g}$", "g")
    if "$" in cell:
        return label_width(cell)
    return sum(GLYPHS.get(c, DIGIT if c.isdigit() else UPPER if c.isupper() else LOWER) for c in cell)


def width(rows, cols, tabcolsep):
    table = [HEAD] + rows
    return sum(max(cell_width(r[j]) for r in table) for j in cols) + 2 * tabcolsep * (len(cols) - 1)


def blocks(rows, all_blocks, kp_second, fit):
    """The blocks of columns of a table: all of them when the table fits (`fit(cols)`), else the two blocks with the
    column k.p beside the counts, or with it in the second block when the first of those would not fit."""
    allcols = sorted(set(all_blocks[0]) | set(all_blocks[1]))
    if fit(allcols):
        return [allcols]
    if fit(all_blocks[0]):
        return [list(b) for b in all_blocks]
    return [list(b) for b in kp_second]


def table(D, rows):
    """The table at its width when its estimate stays SLACK within the text width, and otherwise in two blocks of
    columns, the counts and k.p first, each with the column of the levels (blocks())."""
    parts = blocks(rows, BLOCKS, BLOCKS_KP_SECOND, lambda cols: width(rows, cols, 6.0) <= TEXT_WIDTH - SLACK)
    for cols in parts:
        D.w(r"{\small%s\begin{longtable}{@{}%s@{}}\toprule" % (snake_mark(6.0, width(rows, cols, 6.0)),
                                                               "".join(SPEC[j] for j in cols)))
        D.w(" & ".join(HEAD[j] for j in cols) + r"\\\midrule\endhead")
        for r in rows:
            D.w(" & ".join(r[j] for j in cols) + r"\\")
        D.w(r"\bottomrule\end{longtable}}")


def framing(D, g_letter, zeeman, stark):
    """The sentences on what a count means (rotation/CONVENTIONS.md section 13.4, magnetic/CONVENTIONS.md section 35.2),
    after the sentence that names the kinds and the ranks: `zeeman` is the kind of the couplings of rank 1 of the g
    tensor, `stark` that of the linear Stark effect and of the terms of rank 2 (axial and polar in volumes I and II,
    magnetic and electric in volumes III and IV), `g_letter` the record of the letter g."""
    return (r"A count is the number of independent real constants in the most general term of that kind and rank in an "
            r"effective Hamiltonian of the level. "
            + D.define(g_letter)
            + r"For example, the %s couplings of rank 1 are the independent entries of the level's "
              r"\mbox{$\mathnormal{g}$~tensor} (Zeeman effect), and the %s couplings of rank 1 are those of a linear "
              r"Stark effect. The %s couplings of rank 2 are the quadrupole, strain and crystal-field terms. "
            % (zeeman, stark, stark))


def kp_note(D, odd=False):
    """The sentences on the column k.p, whose head is the symbol of the record operator.kp: the terms of degree 0 to 4
    in the wave vector, odd under time reversal in volumes III and IV (`odd`), and where such a Hamiltonian applies."""
    return (D.define("operator.kp")
            + r"The column $\mathbf{k}\cdot\mathbf{p}$ counts the independent terms of degree 0 to 4 in the wave "
              r"vector%s of a $\mathbf{k}\cdot\mathbf{p}$ Hamiltonian of the level. Such a Hamiltonian applies at a "
              r"point of this symmetry, such as a band extremum, a defect level or the center of the pseudo-Brillouin "
              r"zone of a quasicrystal (the 8-, 10-, 12-fold and icosahedral groups). "
            % (", odd under time reversal," if odd else ""))


def lead(D, rows):
    """The sentences before the table: what a row is (`rows`), then the columns, the rank written l.  The g of g span,
    g rank and g-matrix stays with its word in an \\mbox, a no-break span on the site."""
    return (D.define("head.couplings.level") + rows
            + D.define("head.couplings.polar", "head.couplings.axial", "index.couplings.rank")
            + r"A row gives the numbers of couplings of the level to a polar quantity of rank $\ell$, of parity "
              r"$(-1)^{\ell}$, and to an axial one, of parity $-(-1)^{\ell}$, at the ranks $\ell = 0$ to 4. "
            + framing(D, "index.couplings.g", "axial", "polar")
            + kp_note(D)
            + D.define("head.couplings.span", "head.couplings.rank")
            + r"A row also gives the operator span (\mbox{$\mathnormal{g}$~span}) and the "
              r"\mbox{$\mathnormal{g}$-matrix} rank (\mbox{$\mathnormal{g}$~rank}) of the level's couplings of axial "
              r"rank 1. "
            + D.define("head.couplings.splits", "head.couplings.first")
            + r"The column splits lists the kinds and ranks $\ell \le 2$ that split the level in first order. The column "
              r"first gives the least rank at which a quantity splits the level (a dash for none up to rank 12). The "
              r"record and its file of couplings hold every coupling and the series "
              r"(\texttt{level\symbol{95}couplings}, \texttt{vector\symbol{95}series}).")


def one_dimensional(D, names_, spinor, where, members=None):
    """The line on the levels of dimension 1: they couple through the identity alone, so their numbers are those of
    the trivial irrep in `where`.  `names_` are the levels, `members` (a continuous group) the families whose members
    all have dimension 1."""
    parts = []
    if names_:
        parts.append("the %slevel%s %s" % (spinor, "" if len(names_) == 1 else "s", listed(names_)))
    if members:
        parts.append("the members of %s" % listed(members))
    one = len(parts) == 1 and not members and len(names_) == 1
    text = listed(parts)
    return (r"%s%s %s dimension 1 and %s to a quantity only through the identity. %s numbers of couplings at rank "
            r"$\ell$ are the multiplicities $b_\Gamma(\ell, p)$ of the trivial irrep $\Gamma$ in %s, with "
            r"$p = (-1)^{\ell}$ for a polar and $p = -(-1)^{\ell}$ for an axial quantity." % (
                text[0].upper(), text[1:], "has" if one else "have", "couples" if one else "couple",
                "Its" if one else "Their", where))


# ---------------------------------------------------------------- the rules of a continuous group
def condition_tex(cond):
    r"""A condition of a rule as the documents set it: "l even, l < 2n" -> $\ell$ even and $\ell < 2n$.  The first
    symbol of a term is the rank, l in the records (rotation/CONVENTIONS.md section 16.2, the grammar of
    magnetic/CONVENTIONS.md section 37.8) and \ell in the documents; the index j of a spinor family is set as J."""
    out = []
    for term in cond.split(", "):
        parts = term.split()
        if len(parts) == 2:
            out.append(RULE_ATOMS[parts[1]] % r"$\ell$")
        else:
            _, op, v = parts
            out.append("$%s$" % (RULE_ATOMS[op] % (r"\ell", v.replace("j", "J"))))
    return " and ".join(out)


def rule_tex(pieces):
    """A rule of a family: its nonzero counts, each with its condition, or 0."""
    out = []
    for p in pieces:
        if p["count"] == 0:
            continue
        out.append("%d" % p["count"] if p["condition"] == "always" else
                   "%d for %s" % (p["count"], condition_tex(p["condition"])))
    return ", ".join(out) or "0"


def rule_cell_width(cell):
    t = re.sub(r"\\(ge|le)\b", "X", cell)
    t = re.sub(r"\\[A-Za-z]+", "", t).replace("$", "").replace("{", "").replace("}", "")
    return sum(GLYPHS.get(c, DIGIT if c.isdigit() else UPPER if c.isupper() or c in "<>" else LOWER) for c in t)


def rules_width(rows, tabcolsep):
    return (max(label_width(r[0]) for r in rows) + max(rule_cell_width(r[1]) for r in rows)
            + max(rule_cell_width(r[2]) for r in rows) + 2 * tabcolsep * 2)


# ---------------------------------------------------------------- the section
def member_label(D, fams, f, index):
    """The typeset label of the member of the family f at the index (an exact rational string), or of the family's
    one irrep."""
    fam = next(x for x in fams if x["id"] == f)
    if index is None:
        return D.family_label(fam["label_template"])
    n = F(index)
    for inst in fam["instances"]:
        v = inst["index"]
        k = F(v["v"][0], v["v"][1]) if isinstance(v, dict) else F(v)
        if k == n:
            return D.family_label(inst["label"])
    raise ValueError("%s: no instance %s of %s" % (D.name, index, f))


def couplings(D, lc, label, spins, spin_labels, where, spinor=""):
    """The section's text and tables.  `label(level, index)` sets a level (index None: an irrep of a finite group, or
    the label of a family); `spins` names the restrictions in the rows' sentence, `spin_labels` set them; `where` is
    the section that holds the trivial irrep's numbers."""
    levels = lc["levels"]
    restricted = [e for e in levels if e["level"].startswith("D(")]
    spin_label = dict(zip([e["level"] for e in restricted], spin_labels))

    def row_label(e):
        if e in restricted:
            return "$%s$" % spin_label[e["level"]]
        return "$%s$" % label(e["level"], e.get("index"))
    members = [e for e in levels if e not in restricted]
    big = [e for e in members if e["dimension"] >= 2]
    small = [e for e in members if e["dimension"] < 2]
    continuous = "families" in lc
    if continuous:
        index = lc["symbols"].get("index")
        bigf = {e["level"] for e in big}
        fams = [x for x in lc["families"] if x["family"] in bigf]
        # the index j of the spinor families of SU(2) and Pin^-(3) is set as J, as their labels set it
        index = "J" if index == "j" else index
        if fams:
            D.w(D.define("head.couplings.family", "head.couplings.kind", "head.couplings.rule", "index.couplings.rank")
                + r"A row of the first table is a family of %sirreps with a member of dimension 2 or more (family), "
                  r"and a kind of quantity, polar or axial (kind). It gives the number of couplings of each member to "
                  r"a quantity of that kind at every index $%s$ and rank $\ell$ (rule): the numbers other than 0, each "
                  r"with its condition, and 0 at every other index and rank (\texttt{rules})." % (spinor, index))
            rows = [["family", "kind", "rule"]]
            for x in fams:
                lab = "$%s$" % label(x["family"], None)
                for kind in KINDS:
                    rows.append([lab, kind, rule_tex(x["rules"][kind])])
            D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark(6.0, rules_width(rows, 6.0)))
            D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
            for r in rows[1:]:
                D.w(" & ".join(r) + r"\\")
            D.w(r"\bottomrule\end{longtable}}")
            cap = r"\nicefrac{7}{2}" if spinor and lc["symbols"].get("index") == "j" else "4"
            what = (r"A row of the second table is a level: a member of dimension $d$ at least 2 and of index $%s \le "
                    r"%s$%s. " % (index, cap, ", then %s" % spins if spins else ""))
        else:
            what = (r"Every %sirrep of $\grp{G}$ has dimension 1, so the rows are %s. " % (spinor, spins))
    elif big:
        what = (r"A row is a level of dimension $d$ at least 2: the %sirreps of section~\ref{s:irreps}, then %s. "
                % (spinor, spins))
    else:
        what = r"Every %sirrep of $\grp{G}$ has dimension 1, so the rows are %s. " % (spinor, spins)
    shown = big + restricted
    if shown:
        D.w(lead(D, what))
        table(D, rows_of(shown, row_label, series_by_level(D.rec)))
    if small:
        if continuous:
            seen, fams1 = [], []
            for e in small:
                fam_one = next(x for x in lc["families"] if x["family"] == e["level"])
                if "index" not in fam_one:
                    t = "$%s$" % label(e["level"], None)
                elif all(x["dimension"] < 2 for x in members if x["level"] == e["level"]):
                    t = "$%s$" % label(e["level"], None)
                    if t not in fams1:
                        fams1.append(t)
                    continue
                else:
                    t = row_label(e)
                if t not in seen:
                    seen.append(t)
            D.w(one_dimensional(D, seen, spinor, where, fams1))
        else:
            D.w(one_dimensional(D, [row_label(e) for e in small], spinor, where))


def section_couplings(D):
    """Volume I: the section after the isotypic components of the part Tensors (CONVENTIONS.md section 13.4, and
    16.2 for a continuous group)."""
    lc = D.rec.get("level_couplings")
    if not lc:
        return
    continuous = "families" in lc
    D.section("Couplings of a level", "sections 13.4 and 16.2" if continuous else "section 13.4")
    restrictions = [r"\irrJp{1}{+1}", r"\irrJp{2}{+1}"]
    spherical = continuous and lc["symbols"].get("index") == "J"
    spins = (None if spherical else
             r"the restrictions of $%s$ and $%s$ of \href{O3.pdf}{$\grp{O(3)}$}" % tuple(restrictions))
    fams = D.rec["character_functions"]["irrep_families"] if continuous else None

    def label(level, index):
        if continuous:
            return member_label(D, fams, level, index)
        return D.irrep_id(level)
    couplings(D, lc, label, spins, restrictions, r"section~\ref{s:subduction_o3}")


def section_couplings_double(D):
    """Volume II: the section in the part Spinors and tensors (CONVENTIONS.md section 26.5, and 29.7 for a continuous
    preimage); a section record has none."""
    lc = D.rec.get("level_couplings")
    if not lc:
        return
    continuous = "families" in lc
    D.section("Couplings of a level", "sections 26.5 and 29.7" if continuous else "section 26.5")
    restrictions = [r"\irrJp{\nicefrac{1}{2}}{+1}", r"\irrJp{\nicefrac{3}{2}}{+1}"]
    spherical = continuous and lc["symbols"].get("index") == "j"
    spins = (None if spherical else
             r"the restrictions of $%s$ and $%s$ of $\grp{Pin^{-}(3)}$" % tuple(restrictions))
    fams = D.rec["character_functions"]["irrep_families"] if continuous else None

    def label(level, index):
        if continuous:
            return member_label(D, fams, level, index)
        return D.irrep_id(level)
    where = (r"the section Subduction from $\grp{O(3)}$ of the document of %s in volume I"
             % rotation_linked(D.cover))
    couplings(D, lc, label, spins, restrictions, where, spinor="spinor ")
