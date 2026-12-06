r"""The section Couplings of a level of the documents of volumes I and II (rotation/CONVENTIONS.md sections 13.4 and
16.2, double/CONVENTIONS.md sections 26.5 and 29.7): a row for each level of dimension 2 or more and for each
restriction, with the numbers of couplings to a polar and to an axial quantity at the ranks 0 to 4, the two g numbers
of the couplings of axial rank 1, the kinds and ranks up to 2 that split the level in first order, and the least rank
at which a quantity splits it; in a continuous group first the rule of each family for each kind.  A last line names
the levels of dimension 1, which couple through the identity alone, and points to the trivial irrep's numbers in the
section Subduction from O(3) (of the document of G in volume II).  The section key is level_couplings, as in volumes III
and IV, the table's heads the records head.couplings.* of the registry."""
import re
from fractions import Fraction as F

from .typeset import TEXT_WIDTH, label_width, listed, rotation_linked, snake_mark

KINDS = ("polar", "axial")
HEAD = ["level", "$d$", "polar", "axial", r"\mbox{$\mathnormal{g}$ span}", r"\mbox{$\mathnormal{g}$ rank}",
        "splits", "first"]
SPEC = "lrllrrlr"
# A table whose estimated width comes within this many points of the text width is set in two blocks.
SLACK = 12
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


def rows_of(entries, label):
    """The rows of the table: the level and its dimension, the counts of the two kinds at the ranks 0 to 4, the two g
    numbers, the first-order splitters and the least rank that splits the level."""
    rows = []
    for e in entries:
        p = e["properties"]
        first = p.get("first_rank_splitting")
        rows.append([label(e), "%d" % e["dimension"]]
                    + ["~".join("%d" % c for c in e["rows"][k]["count"]) for k in KINDS]
                    + ["%d" % p["operator_span"], "%d" % p["g_matrix_rank"], splits_cell(p["splits_first_order"]),
                       "%d" % first if first is not None else "---"])
    return rows


def cell_width(cell):
    """The estimated width (pt) of a cell: a level by label_width, a number, a list of counts or of splitters, or a
    head by its characters, the g of the heads g span and g rank as a letter."""
    cell = re.sub(r"\\mbox\{(.*)\}\Z", r"\1", cell).replace(r"$\mathnormal{g}$", "g")
    if "$" in cell:
        return label_width(cell)
    return sum(GLYPHS.get(c, DIGIT if c.isdigit() else UPPER if c.isupper() else LOWER) for c in cell)


def width(rows, cols, tabcolsep):
    table = [HEAD] + rows
    return sum(max(cell_width(r[j]) for r in table) for j in cols) + 2 * tabcolsep * (len(cols) - 1)


def table(D, rows):
    """The table at its width when its estimate stays SLACK within the text width, and otherwise in two blocks of
    columns, the counts first, each with the column of the levels."""
    allcols = list(range(len(HEAD)))
    if width(rows, allcols, 6.0) <= TEXT_WIDTH - SLACK:
        parts = [allcols]
    else:
        parts = [[0, 1, 2, 3], [0, 4, 5, 6, 7]]
    for cols in parts:
        D.w(r"{\small%s\begin{longtable}{@{}%s@{}}\toprule" % (snake_mark(6.0, width(rows, cols, 6.0)),
                                                               "".join(SPEC[j] for j in cols)))
        D.w(" & ".join(HEAD[j] for j in cols) + r"\\\midrule\endhead")
        for r in rows:
            D.w(" & ".join(r[j] for j in cols) + r"\\")
        D.w(r"\bottomrule\end{longtable}}")


def lead(D, rows, rank="J"):
    """The sentences before the table: what a row is (`rows`), then the columns.  The g of g span, g rank and g-matrix
    stays with its word in an \\mbox, a no-break span on the site."""
    return (D.define("head.couplings.level") + rows
            + D.define("head.couplings.polar", "head.couplings.axial")
            + r"A row gives the numbers of couplings of the level to a polar quantity of rank $%s$, of parity "
              r"$(-1)^{%s}$, and to an axial one, of parity $-(-1)^{%s}$, at the ranks $%s = 0$ to 4. "
            % (rank, rank, rank, rank)
            + D.define("index.couplings.g", "head.couplings.span", "head.couplings.rank")
            + r"It also gives the operator span (\mbox{$\mathnormal{g}$~span}) and the \mbox{$\mathnormal{g}$-matrix} "
              r"rank (\mbox{$\mathnormal{g}$~rank}) of its couplings of axial rank 1. "
            + D.define("head.couplings.splits", "head.couplings.first")
            + r"The column splits lists the kinds and ranks $%s \le 2$ that split it in first order, and the column "
              r"first gives the least rank at which a quantity splits it (a dash for none up to rank 12). The record "
              r"and its file of couplings hold every coupling and the series (\texttt{level\symbol{95}couplings}, "
              r"\texttt{vector\symbol{95}series})." % rank)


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
    return (r"%s%s %s dimension 1 and %s to a quantity only through the identity. %s numbers of couplings at rank $J$ "
            r"are the multiplicities $b_\Gamma(J, p)$ of the trivial irrep $\Gamma$ in %s, with $p = (-1)^{J}$ for a polar "
            r"and $p = -(-1)^{J}$ for an axial quantity." % (
                text[0].upper(), text[1:], "has" if one else "have", "couples" if one else "couple",
                "Its" if one else "Their", where))


# ---------------------------------------------------------------- the rules of a continuous group
def condition_tex(cond):
    r"""A condition of a rule as the documents set it: "J even, J < 2n" -> $J$ even and $J < 2n$, the index j of a
    spinor family set as J."""
    out = []
    for term in cond.split(", "):
        parts = term.split()
        if len(parts) == 2:
            out.append(RULE_ATOMS[parts[1]] % ("$%s$" % parts[0]))
        else:
            r, op, v = parts
            out.append("$%s$" % (RULE_ATOMS[op] % (r, v.replace("j", "J"))))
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
    rank = lc["symbols"]["rank"] if continuous else "J"
    if continuous:
        index = lc["symbols"].get("index")
        bigf = {e["level"] for e in big}
        fams = [x for x in lc["families"] if x["family"] in bigf]
        # the index j of the spinor families of SU(2) and Pin^-(3) is set as J, as their labels set it
        index = "J" if index == "j" else index
        if fams:
            D.w(D.define("head.couplings.family", "head.couplings.kind", "head.couplings.rule")
                + (D.define("index.couplings.rank") if rank == "K" else "")
                + r"A row of the first table is a family of %sirreps with a member of dimension 2 or more (family), "
                  r"and a kind of quantity, polar or axial (kind). It gives the number of couplings of each member to "
                  r"a quantity of that kind at every index $%s$ and rank $%s$ (rule): the numbers other than 0, each "
                  r"with its condition, and 0 at every other index and rank (\texttt{rules})." % (spinor, index, rank))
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
        D.w(lead(D, what, rank))
        table(D, rows_of(shown, row_label))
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
    spherical = continuous and lc["symbols"]["rank"] == "K"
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
    spherical = continuous and lc["symbols"]["rank"] == "K"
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
