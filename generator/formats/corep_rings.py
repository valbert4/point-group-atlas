r"""The section Invariants of the corepresentations of volume III's part Tensors (magnetic/CONVENTIONS.md section 35.3):
for each corepresentation, its holomorphic Molien series and the generators of the invariants that the group fixes,
read from the record's `invariants.corepresentations`, the series and the ring of a level of volume I by its pointers.

A finite group sets one table: the corepresentation, its dimension, its series H(t), and its generators: the
polynomials in the partners x_1, ..., x_d (dimensions 1 and 2), the combinations of the generators of the image's ring
in volume I (dimension 3), or their degrees (the levels G and H of I and Ih, whose forms the record holds).  A
continuous group sets the series and the degrees of the generators of each family, and the series of the instances of
D^(J)."""
from collections import Counter

from ..exact.cyclo import Cyc
from ..magnetic import bw_scale as BSC
from . import latex as L
from .double_latex import follow, series_tex, target
from .typeset import fill_columns, snake_mark, visible


def variable(k):
    return "x_{%d}" % k


def monomial_tex(key):
    exps = [int(t) for t in key.split(",")]
    if len(exps) == 1:
        e = exps[0]
        return "x" if e == 1 else "x^{%d}" % e
    out = []
    for i, e in enumerate(exps, 1):
        if e == 1:
            out.append(variable(i))
        elif e > 1:
            out.append("%s^{%d}" % (variable(i), e))
    return "".join(out)


def vector_values(vec):
    if "factor" in vec:
        return vec["factor"], [(c, {"f": "q", "v": list(c["q"])}) for c in vec["components"]]
    unit, qs, _ = BSC.print_form([Cyc.from_json(c["e"]) for c in vec["components"]])
    return (None if unit is None else unit.to_json()), [(c, q.to_json()) for c, q in zip(vec["components"], qs)]


def generator_tex(D, g, key="exponents", symbol=monomial_tex):
    unit, comps = vector_values(g)
    poly = {str(c[key]): v for c, v in comps}
    order = sorted(poly, key=lambda k: tuple(-int(t) for t in k.split(","))) if key == "exponents" else \
        sorted(poly, key=int)
    body = D.polynomial(poly, symbol=symbol, order=order)
    if unit is None:
        return body
    return r"%s\left(%s\right)" % (D.coefficient(unit), body)


def series_of(e):
    hs = e["hilbert_series"]
    if isinstance(hs["numerator"], str):
        return {"numerator": follow(hs["numerator"]), "denominator": follow(hs["denominator"])}
    return hs


def section_corep_invariants(D):
    inv = D.stored.get("invariants", {})
    entries = inv.get("corepresentations")
    if not entries:
        return
    D.section("Invariants of the corepresentations", "section 35.3")
    if D.stored.get("domain") == "continuous":
        return continuous(D, entries)
    # the copies: the section Symmetry-adapted bases of a group of magnetic type III, or in magnetic type II those of G
    # in volume I, adapted to time reversal (rotation/CONVENTIONS.md section 14)
    if D.stored.get("subduction_basis"):
        copies = r"section~\ref{s:bases} for the copies"
    else:
        copies = r"the copies are the bases of %s, adapted to time reversal" % L.rotation_linked(
            D.stored["group"]["G"].split("/", 1)[1].split("#", 1)[0])
    D.w(D.define("local.partner.corep", "function.molien.corep")
        + r"A polynomial in the partners $x_1, \dots, x_d$ of a copy of a corepresentation (%s"
          r") is invariant when every element of $%s$ leaves it unchanged, an antiunitary element "
          r"conjugating its coefficients. The invariants of $%s$ in these polynomials are those of the "
          r"irreps of the corepresentation. The antiunitary elements act on them as one antilinear map, and the "
          r"polynomials that it fixes are the invariants of $%s$, with the Molien series $H(t)$ of those of $%s$ "
          r"(CONVENTIONS.pdf, section 35.3)." % (copies, D.sym, D.Hsym, D.sym, D.Hsym)
        + D.define("head.generators.corep")
        + r" A row gives a corepresentation, its dimension $d$, $H(t)$ and the generators that the antiunitary map "
          r"fixes. A generator of dimension 1 is written in $x = x_1$."
        + ((" " + D.define("local.generator.image", "matrix.conjugator.level")
            + r"For a level whose image has a record in volume I, $f_k$ is the $k$-th generator of the invariant "
              r"polynomials of that record, read in the partners through the matrix $u$ of the level's chain "
              r"(\texttt{conjugator}).") if any("ring" in e for e in entries) else ""))
    rows = []
    for e in entries:
        c = D.corep_by_irrep(e["corepresentation"])
        label = D.corep_label(c)
        hs = series_tex(series_of(e))
        if "ring" in e:
            stem = target(e["ring"])[1]
            gens = ", ".join("$%s$" % generator_tex(D, g, "generator", lambda k: "f_{%s}" % k) for g in e["generators"])
            text = r"%s, with the $f_k$ of %s" % (gens, L.rotation_linked(stem))
        elif e["dim"] >= 4:
            degs = Counter(g["degree"] for g in e["generators"])
            text = r"degrees %s%s" % (", ".join(r"%d\,(%d)" % (d, k) if k > 1 else "%d" % d
                                                for d, k in sorted(degs.items())),
                                       "" if e["complete"] else r", to degree %d" % e["degree_cap"])
        else:
            text = ", ".join("$%s$" % generator_tex(D, g) for g in e["generators"])
        rows.append((label, e["dim"], hs, text))
    head = ["corep", "$d$", "$H(t)$", "generators"]
    cells = [["$%s$" % a, "%d" % b, "$%s$" % c, t] for a, b, c, t in rows]
    table(D, head, cells, [max(visible(r[0]) for r in cells), 3, max(visible(r[2]) for r in cells),
                           max(visible(r[3]) for r in cells)], "lrll")
    high = [e for e in entries if e["dim"] >= 4]
    if high:
        D.w(r"The record holds the generators of dimension %s (\texttt{invariants.corepresentations}), computed with "
            r"Sage and Singular to degree %d.%s" % (
                " and ".join(sorted({"%d" % e["dim"] for e in high})), high[0]["degree_cap"],
                "" if all(e["complete"] for e in high) else
                " Where the row stops at that degree, the generators are not known to generate the ring."))


def continuous(D, entries):
    heads = ("head.generators.corep",) if any("instances" not in e for e in entries) else ()
    D.w(D.define("local.partner.corep", "function.molien.corep", *heads)
        + r"A polynomial in the partners $x_1, \dots, x_d$ of a member of a family of corepresentations is invariant "
          r"when every element of $%s$ leaves it unchanged, an antiunitary element conjugating its coefficients. "
          r"A row gives a family, its dimension $d$, the Molien series $H(t)$ of its invariants and the degrees of "
          r"their generators (generators), each member alike (CONVENTIONS.pdf, section 35.3)." % D.sym)
    rows = []
    spherical = []
    for e in entries:
        if "instances" in e:
            spherical.append(e)
            continue
        label = D.corep_tex(e["corepresentation"], e.get("index"))
        degs = e.get("generator_degrees", [])
        rows.append((label, e["dim"], series_tex(e["hilbert_series"]),
                     ", ".join("%d" % d for d in degs) if degs else "none"))
    if rows:
        cells = [["$%s$" % a, "%d" % b, "$%s$" % c, t] for a, b, c, t in rows]
        table(D, ["family", "$d$", "$H(t)$", "generators"], cells,
              [max(visible(r[0]) for r in cells), 3, max(visible(r[2]) for r in cells),
               max(visible(r[3]) for r in cells)], "lrll", snake=False)
    for e in spherical:
        D.w(r"The family $%s$ gives the series of its members of $J \le %d$, the invariants%s of the binary forms of "
            r"degree $2J$:" % (D.corep_tex(e["corepresentation"], None), max(x["J"] for x in e["instances"]),
                               " of even degree" if e["corepresentation"].endswith("u") else ""))
        cells = [["%d" % x["J"], "%d" % x["dim"], "$%s$" % series_tex(x["hilbert_series"])] for x in e["instances"]]
        table(D, ["$J$", "$d$", "$H(t)$"], cells, [2, 3, max(visible(r[2]) for r in cells)], "rrl", snake=False)


def table(D, head, cells, widths, align, snake=True):
    """A longtable of the section: its columns as `align` gives them when the table fits the text width, otherwise
    the widest column a paragraph column of the width that the others leave (typeset.fill_columns), as volume II sets
    its table of Molien series; a table that fits may be set in copies (snake_mark)."""
    spec, fill = fill_columns(widths, [head] + cells)
    if not fill:
        spec = list(align)
    else:
        spec = [s if s.startswith(">") else a for s, a in zip(spec, align)]
    D.w(r"{\small%s%s\begin{longtable}{@{}%s@{}}\toprule" % (fill, snake_mark() if snake and not fill else "",
                                                              "".join(spec)))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for row in cells:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
