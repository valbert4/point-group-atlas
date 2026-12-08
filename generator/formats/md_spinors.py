r"""The sections Spin--orbitals and Invariant polynomials of volume IV's part Spinors and tensors (magnetic-double/
CONVENTIONS.md sections 45.3 and 45.4), after Couplings of a level: volume II's items for a magnetic double group.

Spin--orbitals: a preimage of magnetic type II, and a continuous preimage, name volume II's (their copies adapted to
time reversal with the matrices N); a finite preimage of magnetic type III sets the states of the s, p and d shells
adapted to its representative, as volume II sets its own (double_latex.section_spin_orbitals), each vector at the
scale of magnetic/CONVENTIONS.md section 32.4.

Invariant polynomials: the binary forms that the group fixes (the combinations of the generators of 2H's ring, the
relation with real coefficients and the label of the real form), the semi-invariants by their case, the Molien series
of the spinor corepresentations (pointers to volume II and the new levels), and the invariants of the levels of
dimension 4 and 6."""
from collections import Counter

from ..exact.cyclo import Cyc
from ..magnetic import bw_scale as BSC
from . import latex as L
from .double_latex import binary_form_tex, follow, record_of, series_tex, target
from .typeset import fill_columns, listed, snake_mark, visible

SHELLS = 3                       # the shells s, p, d (the records hold f as well)
SPIN = {1: "u", -1: "v"}


def double_link(D, stem):
    from .magnetic_double_latex import double_linked
    return double_linked(stem)


def vector_values(vec):
    """(unit, [(key, value json)]) of a scaled vector: its factor (or the root of unity that print_form puts in
    front) and its coefficients."""
    if "factor" in vec:
        return vec["factor"], [(c, {"f": "q", "v": list(c["q"])}) for c in vec["components"]]
    unit, qs, _ = BSC.print_form([Cyc.from_json(c["e"]) for c in vec["components"]])
    return (None if unit is None else unit.to_json()), [(c, q.to_json()) for c, q in zip(vec["components"], qs)]


def wrap_unit(D, unit, body):
    if unit is None:
        return body
    return r"%s\left(%s\right)" % (D.coefficient(unit), body)


# ---------------------------------------------------------------- Spin--orbitals
def state_tex(D, vec, order):
    """sum c f s with the terms of each spin together, as volume II writes its states."""
    unit, comps = vector_values(vec)
    parts = []
    for s in (1, -1):
        poly = {c["function"]: v for c, v in comps if c["twoMs"] == s}
        if not poly:
            continue
        tex = D.polynomial(poly, symbol=L.function_name, order=order)
        if len(poly) > 1:
            neg = D.polynomial({k: L.negate(v) for k, v in poly.items()}, symbol=L.function_name, order=order)
            tex = (r"-\left(%s\right)" % neg if neg.count("-") < tex.count("-") else r"\left(%s\right)" % tex)
        parts.append(tex + SPIN[s])
    out = parts[0]
    for p in parts[1:]:
        out += p if p.startswith("-") else "+" + p
    if unit is not None and len(parts) == 1:
        return D.coefficient(unit) + out
    return wrap_unit(D, unit, out)


def orbital_tex(D, level):
    ids = [level["orbital_id"]] + ([level["partner"]] if level.get("partner") else [])
    disp = {ir["id"]: ir["display"] for ir in D.Grot["character_table"]["irreps"]}
    return r"\,".join(L.irrep(disp[i]) for i in ids)


def section_spin_orbitals(D):
    if D.section_record:
        return
    so = D.stored.get("spin_orbitals")
    if so is None:
        return
    D.section(r"Spin--orbitals", "sections 25.4 and 45.3")
    g2 = target(so)[1] if isinstance(so, str) else target(so["from"])[1]
    link = double_link(D, g2)
    if isinstance(so, str):
        if D.grey:
            D.w(r"The spin--orbitals of $%s$ are those of %s, in the section Spin--orbitals of its document. Their "
                r"copies are adapted to time reversal with the matrices $N$ of this catalogue (CONVENTIONS.pdf, "
                r"section 45.3)." % (D.sym, link))
        else:
            D.w(r"The spin--orbitals of $%s$ follow from those of %s, in the section Spin--orbitals of its "
                r"document. Their copies times the splitting matrices of the section Symmetry-adapted bases, at "
                r"the index of each family, give the copies of $%s$ (CONVENTIONS.pdf, section 45.3)."
                % (D.sym, link, D.sym))
        return
    rows = []
    for sh in so["shells"][:SHELLS]:
        order = sh["functions"]
        for lv in sh["levels"]:
            gam = orbital_tex(D, lv)
            for cp in lv["copies"]:
                for vec in cp["vectors"]:
                    rows.append((sh["shell"], gam, D.label(cp["corepresentation"]), cp["kappa"], vec["mu"],
                                 state_tex(D, vec, order)))
    copies = any(r[3] > 1 for r in rows)
    D.w(D.define("index.orbital.l")
        + r"The states of an electron of orbital angular momentum $l$ and spin $\nicefrac{1}{2}$ are each given "
          r"up to a positive factor. "
        + D.define("local.spinor.uv", "local.function.f")
        + r"They are written in the functions $f$ of the $\orbital{s}$, $\orbital{p}$ and $\orbital{d}$ shells "
          r"of %s times the spin kets $u = \jm{1/2}{1/2}$ and $v = \jm{1/2}{-1/2}$, as in the section "
          r"Spin--orbitals of the document of %s. The record also holds the $\orbital{f}$ shell "
          r"(\texttt{spin\symbol{95}orbitals}). An orbital level is that of an irrep $\Gamma$ of %s over "
          r"$\mathbb{R}$, a complex pair named by both its irreps. With the spin, it splits into the spinor "
          r"corepresentations of $%s$. " % (L.rotation_linked(D.Gstem), link, L.rotation_linked(D.Gstem), D.sym)
        + D.define("head.state")
        + r"Under the heading of its shell, a row gives $\Gamma$, the corepresentation%s, its partner $\intx$ and "
          r"the state. The copies are those of %s, grouped by time reversal and multiplied by the splitting "
          r"matrices of section~\ref{s:subduction}, each in the phase form. The representative acts on them by "
          r"the matrices of section~\ref{s:corep_matrices}, as on the bases (CONVENTIONS.pdf, section 45.3)."
          % (r", its copy index $\mult$" if copies else "", link))
    ncol = 5 if copies else 4
    D.w(r"{\small%s\begin{longtable}{@{}ll%sl@{}}\toprule" % (snake_mark(), "rr" if copies else "r"))
    D.w(r"$\Gamma$ & corep & %s$\intx$ & state\\\midrule\endhead" % (r"$\mult$ & " if copies else ""))
    for i, (shell, gam, lab, kappa, mu, state) in enumerate(rows):
        if i == 0 or rows[i - 1][0] != shell:
            D.w(r"\multicolumn{%d}{@{}l@{}}{$\orbital{%s}$ shell}\\*" % (ncol, shell))
        first = i == 0 or rows[i - 1][:2] != (shell, gam)
        last = i == len(rows) - 1 or rows[i + 1][:2] != (shell, gam)
        D.w(r"%s & $%s$ & %s%d & $%s$%s" % ("$%s$" % gam if first else "", lab, "%d & " % kappa if copies else "",
                                             mu, state, r"\\" if last else r"\\*"))
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Invariant polynomials
def combination_tex(D, vec, symbol="f"):
    """sum c_k f_k of a combination of generators."""
    unit, comps = vector_values(vec)
    poly = {str(c["generator"]): v for c, v in comps}
    body = D.polynomial(poly, symbol=lambda k: "%s_{%s}" % (symbol, k), order=sorted(poly, key=int))
    return wrap_unit(D, unit, body)


def relation_tex(D, rel):
    poly = {",".join(map(str, t["exponents"])): t["value"] for t in rel["terms"]}

    def mono(key):
        return "".join(r"\mathnormal{g}_{%d}^{%s}" % (i + 1, a) if a != "1" else r"\mathnormal{g}_{%d}" % (i + 1)
                       for i, a in enumerate(key.split(",")) if a != "0")
    return r"%s = 0" % D.polynomial(poly, symbol=mono)


REAL_FORM = {
    "pointless": r"pointless: no antiunitary element squares to $\elt{E}$, so the magnetic group contains no $2'$ and "
                 r"no $m'$, and the only real point of the quotient of the plane by the image on $u$, $v$ is the "
                 r"origin",
    "non-split": r"non-split: an antiunitary element squares to $\elt{E}$, and the antiunitary half pairs two irreps "
                 r"of the image on $u$, $v$ (case (c))",
    "split": r"split: an antiunitary element squares to $\elt{E}$, and the antiunitary half pairs no two irreps of the "
             r"image on $u$, $v$"}


def module_forms(D, entry, vec, n):
    """The explicit binary form of a combination of the generators of a module of semi-invariants of 2H."""
    from fractions import Fraction
    mod = follow(entry["module"])
    unit, comps = vector_values(vec)
    total = {}
    for c, v in comps:
        g = mod["generators"][c["generator"] - 1]
        cv = Cyc.from_json(v)
        for k, x in g["poly"].items():
            total[k] = (total.get(k, Cyc.zero()) + cv * Cyc.from_json(x)).minimal()
    total = {k: x.to_json() for k, x in total.items() if not x.is_zero()}
    return wrap_unit(D, unit, binary_form_tex(D, total, n))


def section_invariants(D):
    if D.section_record:
        return
    inv = D.stored.get("invariants", {})
    b = inv.get("binary")
    if b is None:
        return
    D.section(r"Invariant polynomials", "sections 26.4 and 45.4")
    h2 = target(b["ring"])[1]
    hlink = double_link(D, h2)
    D.w(D.define("local.spinor.uv", "local.binary.form")
        + r"A binary form $f$ in the spin kets $u = \jm{1/2}{1/2}$ and $v = \jm{1/2}{-1/2}$ is invariant when every "
          r"element of $%s$ leaves it unchanged. A unitary element acts as in volume II at the parity $+1$, and an "
          r"antiunitary one as its label followed by time reversal, which takes $f(u, v)$ to the conjugate of $f$ "
          r"at $(v, -u)$ (CONVENTIONS.pdf, section 45.4)." % D.sym)
    gens = b.get("generators", [])
    ring = follow(b["ring"])
    if "relation" not in b:
        # a continuous preimage
        if not gens:
            D.w(r"The invariant forms of %s are the constants (the section Invariant polynomials of its document), "
                r"and so are those of $%s$." % (hlink, D.sym))
        else:
            g = gens[0]
            D.w(D.define("local.binary.real")
                + r"The invariant forms of %s are the polynomials in $f_1 = %s$ (the section Invariant polynomials "
                  r"of its document). Those of $%s$ are the polynomials with real coefficients in "
                  r"$\mathnormal{g}_1 = %s$, the "
                  r"multiple of $f_1$ that the antiunitary elements leave unchanged."
                % (hlink, binary_form_tex(D, ring["generators"][0]["poly"], ring["generators"][0]["degree"]),
                   D.sym, combination_tex(D, g)))
        molien_continuous(D, inv)
        return
    D.w(D.define("local.binary.real", "head.degree", "head.form")
        + r"The invariant forms of %s, the functions on the singularity of type %s, are the polynomials in its "
          r"generators $f_1$, $f_2$, $f_3$ (the "
          r"section Invariant polynomials of its document). The antiunitary elements act on them as one antilinear "
          r"map of square 1. The forms that this map fixes are the polynomials with real coefficients in the "
          r"generators $\mathnormal{g}_{1}$, $\mathnormal{g}_{2}$, $\mathnormal{g}_{3}$ of the table, a real form of "
          r"the same series." % (
              hlink, type_text(ring["type"])))
    rows = [[r"$\mathnormal{g}_{%d}$" % i, "%d" % g["degree"], "$%s$" % combination_tex(D, g)]
            for i, g in enumerate(gens, 1)]
    D.w(r"{\small\begin{longtable}{@{}lrl@{}}\toprule")
    D.w(r"& degree & form\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    D.w(r"The generators satisfy one relation, of degree %d, with real coefficients:" % b["relation"]["degree"])
    D.equation("relation-real", relation_tex(D, b["relation"]) + ".")
    D.w(r"The real form of the quotient is %s (CONVENTIONS.pdf, section 45.4)." % REAL_FORM[b["real_form"]])
    semi_invariants(D, b)
    molien_finite(D, inv)
    higher(D, inv)


def type_text(t):
    letter, n = t.split("_")
    return r"%s\textsubscript{%s}" % (letter, n)


def semi_invariants(D, b):
    semis = b.get("semi_invariants", [])
    if not semis:
        D.w(r"The trivial irrep is the only one-dimensional irrep of $%s$ that a form carries, so the group has no "
            r"semi-invariants." % (D.H2sym if not D.grey else D.G2sym))
        return
    D.w(D.define("function.character.plain", "head.generators")
        + r"A form with $\elt{x} f = \chi(\elt{x}) f$ for a one-dimensional irrep $\chi$ of $%s$ is a semi-invariant of $\chi$, "
        r"and the semi-invariants of $\chi$ are those of the document of %s. The antiunitary elements act on them by "
        r"the case of $\chi$. In case (a) they fix a real form, whose generators the table gives. In case (b) the "
        r"forms come in pairs of a form and its image, and the table gives the first form of each pair. In case (c) "
        r"they take the semi-invariants of $\chi$ onto those of its partner." % (
            D.H2sym if not D.grey else D.G2sym, double_link(D, target(b["ring"])[1])))
    rows = []
    for e in semis:
        chi = D.irrep_id(e["irrep"]) if e["irrep"] in D.display else D.irrep_id(e["irrep"])
        if e["case"] == "c":
            forms = r"the images of those of $%s$" % D.irrep_id(e["partner"])
        elif e["case"] == "a":
            forms = ", ".join("$%s$" % module_forms(D, e, g, g["degree"]) for g in e["generators"])
        else:
            forms = ", ".join("$%s$" % module_forms(D, e, g, g["degree"]) for g in e["pairs"])
        rows.append((chi, e["case"], forms))
    D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark())
    D.w(r"$\chi$ & case & generators\\\midrule\endhead")
    for chi, case, forms in rows:
        D.w(r"$%s$ & (%s) & %s\\" % (chi, case, forms))
    D.w(r"\bottomrule\end{longtable}}")


def molien_finite(D, inv):
    m = inv["molien"]
    if isinstance(m, str):
        D.w(r"\paragraph{Molien series.}")
        D.w(D.define("function.hilbert")
            + r"The spinor corepresentations $V$ of $%s$ are the spinor irreps and the spinor levels of %s, whose "
              r"Molien series its document gives (the section Invariant polynomials)."
            % (D.sym, double_link(D, D.G2)))
        return
    levels = m["levels"]
    D.w(r"\paragraph{Molien series.}")
    text = (D.define("function.hilbert")
            + r"A spinor corepresentation $V$ of $%s$ of case (a) has the Molien series $H_V(t)$ of its irrep, in the "
              r"section Invariant polynomials of the document of %s." % (D.sym, double_link(D, D.H2)))
    old = [e for e in levels if isinstance(e["hilbert_series"], str)]
    new = [e for e in levels if not isinstance(e["hilbert_series"], str)]
    if old:
        text += (r" The %s %s %s of %s, with the series of that document."
                 % ("levels" if len(old) > 1 else "level", listed(["$%s$" % D.label(e["corepresentation"])
                                                                    for e in old]),
                    "are levels" if len(old) > 1 else "is a level", "$%s$" % D.H2sym))
    if not new:
        D.w(text)
        return
    D.w(text
        + r" The table gives the Molien series $H_V(t)$ of the other levels, whose coefficient of $t^n$ is the number "
          r"of independent invariant polynomials of degree $n$ in the partners.")
    D.w(r"{\small\begin{longtable}{@{}lrl@{}}\toprule")
    D.w(r"$V$ & $d$ & $H_V(t)$\\\midrule\endhead")
    for e in new:
        D.w(r"$%s$ & %d & $%s$\\" % (D.label(e["corepresentation"]), e["dim"], series_tex(e["hilbert_series"])))
    D.w(r"\bottomrule\end{longtable}}")


def molien_continuous(D, inv):
    m = inv["molien"]
    D.w(r"\paragraph{Molien series.}")
    if isinstance(m, str):
        D.w(r"The Molien series of the spinor corepresentations of $%s$ are those of the families and levels of %s, "
            r"in the section Invariant polynomials of its document." % (D.sym, double_link(D, D.G2)))
        return
    levels = m["levels"]
    text = (r"A family of spinor corepresentations of $%s$ of case (a) has the Molien series of its family in the "
            r"document of %s." % (D.sym, double_link(D, D.H2)))
    if levels:
        text += r" A family of case (c) has the series of the level of its two families there."
    D.w(text)


def summary_combinations(D, gens):
    """The generators fixed by the antiunitary map as a list of combinations, or their count by kind."""
    out = []
    for g in gens:
        out.append("$%s$" % combination_tex(D, g))
    return ", ".join(out)


def higher(D, inv):
    hi = inv.get("higher")
    if not hi:
        return
    dims = sorted({e["dim"] for e in hi})
    D.w(r"\paragraph{Spinor levels of dimension %s.}" % " and ".join("%d" % d for d in dims))
    rows = []
    for e in hi:
        if "ring" in e and isinstance(e["ring"], str):
            ring = follow(e["ring"])
            source = r"the entry of %s" % double_link(D, target(e["ring"])[1])
        else:
            ring = e["ring"] if "ring" in e else follow(e["same_as"])
            source = None
        kinds = Counter()
        for g in e["generators"]:
            unit, comps = vector_values(g)
            if len(comps) == 1:
                c = Cyc.from_json(comps[0][1]) * (Cyc.from_json(unit) if unit else Cyc.one())
                kinds["i" if c == Cyc.zeta(4) else "1" if c == Cyc.one() else "other"] += 1
            else:
                kinds["combination"] += 1
        degs = Counter(g["degree"] for g in e["generators"])
        rows.append((D.label(e["corepresentation"]), e["dim"],
                     ", ".join(r"%d\,(%d)" % (d, k) if k > 1 else "%d" % d for d, k in sorted(degs.items())),
                     fixed_text(kinds), source, ring))
    D.w(D.define("local.ket.X", "head.fixed", "head.generators")
        + r"The invariant polynomials in the partners of a spinor level of dimension %s are written in the kets "
          r"$X_i = u^i v^{2J-i}$, as in volume II. The antiunitary elements act on the invariants of $%s$ as one "
          r"antilinear map, and a row gives the degrees of the generators that it fixes, combinations of the "
          r"generators of the ring of $%s$ of one degree (the record holds them, \texttt{invariants.higher}), "
          r"and how they arise from those generators (fixed): as they are, times $\iunit{}$, or as combinations. "
          % (" or ".join("%d" % d for d in dims), D.H2sym if not D.grey else D.G2sym,
             D.H2sym if not D.grey else D.G2sym)
        + (r"Its ring is that of volume II, or for the level of two irreps the ring of $\grp{2T}$ on "
           r"$\irrJp{3/2}{+1}$, whose generators of degree at most 12 the record holds (CONVENTIONS.pdf, "
           r"section 45.4)." if any(e["case"] == "c" for e in hi) else
           r"Its ring is that of volume II (CONVENTIONS.pdf, section 45.4)."))
    D.w(r"{\small\begin{longtable}{@{}lrll@{}}\toprule")
    D.w(r"$V$ & $d$ & generators & fixed\\\midrule\endhead")
    for v, d, g, fx, src, ring in rows:
        D.w(r"$%s$ & %d & %s & %s\\" % (v, d, g, fx))
    D.w(r"\bottomrule\end{longtable}}")


def fixed_text(kinds):
    parts = []
    if kinds.get("1"):
        parts.append("%d as they are" % kinds["1"])
    if kinds.get("i"):
        parts.append(r"%d times $\iunit{}$" % kinds["i"])
    if kinds.get("other"):
        parts.append("%d times a root of unity" % kinds["other"])
    if kinds.get("combination"):
        parts.append("%d combinations" % kinds["combination"])
    return ", ".join(parts)
