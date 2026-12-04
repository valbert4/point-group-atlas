"""The products with a spinor factor of the corepresentations of a continuous group of magnetic-double and their
Clebsch-Gordan coefficients, the fields `fusion` and `clebsch_gordan` (magnetic-double/CONVENTIONS.md sections 46 and
49): volume III's rule on families (continuous_clebsch_gordan.py), with the spinor families of volume II.

The corepresentations of 2M are volume III's corepresentations of M (on which E-bar acts as +1, their N volume III's)
and the spinor ones.  The products are D1 <= D2 in the order M's corepresentations, then the spinor ones, with a spinor
factor: vector x spinor -> spinor, spinor x spinor -> M's.

The axial groups.  The irreps of 2H have dimension 1 or 2 and monomial matrices on each component (dcontinuous.py), so
volume III's projection and rule apply unchanged (continuous_clebsch_gordan.first_basis, clebsch_gordan.couplings): the
representative's U is N in case (a) and ((0, D(a^2)^T), (1, 0)) in case (c), with a^2 = E-bar x_a^2 by the law of section
40.2, so D(a^2) = -1 on a spinor pair.  A closed form is the result at a pair of large indices (an integer index for a
vector family, a half-odd one for a spinor family), and the result at every pair up to INDEX_LAST must be it.  A vector
index never equals a spinor index, so a product of the two kinds has the conditions m > n and m < n only.

2SO3-1p, 2O3-1p and 2O3-SO3.  Every corepresentation is a D^(J) or D^(j) (with its parity in O(3)1') of case (a), and
the representative acts on its kets by N K: on the spinor kets U_Theta of section 41.1, (-1)^(j+m) in the row of m and
the column of -m; on the vector kets volume III's N.  Every block of D^(j1) (x) D^(j2) is volume II's SU(2) block
(double/CONVENTIONS.md section 24) times 1 or i: with <j1 -m1 j2 -m2 | j -M> = (-1)^(j1+j2-j) <j1 m1 j2 m2 | j M>,
(N1 (x) N2) C = s C N, and the phase is i where s = -1.  s is tested exactly, entry by entry, for every block of volume
II's table, j1 <= j2 <= 10."""
import re
from fractions import Fraction as F

from .. import names, serialize
from ..exact.cyclo import Cyc
from . import pointer
from . import clebsch_gordan as CGM
from . import continuous_clebsch_gordan as CC
from . import dcontinuous as DC
from . import point as PT

EXACT = {"1": Cyc.one(), "-1": Cyc.rational(-1), "i": Cyc.zeta(4, 1), "-i": Cyc.rational(-1) * Cyc.zeta(4, 1)}


def n_exact(N, d):
    """The exact matrix of a record's N of an axial family ("diagonal" or "anti-diagonal")."""
    out = CGM.zeros(d, d)
    if N["form"] == "diagonal":
        for i, v in enumerate(N["diag"]):
            out[i][i] = EXACT[v]
    else:
        for i, v in enumerate(N["antidiag"]):
            out[i][d - 1 - i] = EXACT[v]
    return out


class DCorep:
    """A corepresentation of 2M at the index n in the stored form: the monomial matrices of its constituents on the
    components of 2H, d, dL, N (case a) and U."""

    def __init__(self, M, entry, n, N):
        f, case, _, partner = entry
        H = M.H
        self.id, self.case, self.index = f, case, n
        self.dL = H.dim(f, n)
        L = H.monomials(f, n)
        parts = [L]
        if case == "c":
            if any(not H.arc(c) for c in L):
                raise AssertionError("%s: a pair of case (c) on an atom" % M.stem)
            # conj(D^L(a h a^-1)): a h a^-1 has the angle -x when a reverses the rotations
            tw = {c: [(r, s.conjugate(), k if M.reverses else -k) for r, s, k in cols] for c, cols in L.items()}
            if tw != H.monomials(partner, n):
                raise AssertionError("%s: the twisted %s is not %s" % (M.stem, f, partner))
            parts.append(tw)
        elif case != "a":
            raise AssertionError("%s: a family of case (%s)" % (M.stem, case))
        self.first = L
        self.mats = CC.direct_sum(parts)
        self.d = self.dL * len(parts)
        if case == "a":
            self.N = N
            self.U = N
        else:
            A2 = M.a_squared(f, n)
            if self.dL != 1 or abs(abs(A2[0][0]) - 1) > 1e-9 or abs(A2[0][0].imag) > 1e-9:
                raise AssertionError("%s: D(a^2) of %s" % (M.stem, f))
            s = Cyc.rational(1 if A2[0][0].real > 0 else -1)
            self.N = None
            self.U = CGM.blocks([[CGM.zeros(1, 1), [[s]]], [PT.identity(1), CGM.zeros(1, 1)]])
        if not PT.equal(PT.mat_mul(self.U, CGM.dagger(self.U)), PT.identity(self.d)):
            raise AssertionError("%s: U is not unitary" % f)


class Families:
    """The corepresentations of 2M (M's, then the spinor ones) with their exact N."""

    def __init__(self, M, coreps, vector):
        self.M = M
        self.vector, self.spinor = vector, coreps
        self.all = vector + coreps
        self.by = {e[0]: e for e in self.all}
        self.N = {}
        for e in vector:
            if e[1] == "a":
                self.N[e[0]] = M.vector_n(e[0])
        for e in coreps:
            if e[1] == "a":
                self.N[e[0]] = M.matrix_n(e[0])

    def corep(self, f, n):
        e = self.by[f]
        N = n_exact(self.N[f], self.M.H.dim(f, n)) if e[1] == "a" else None
        return DCorep(self.M, e, n, N)


def product_at(fam, a, b, m, n):
    """[(family, index or None, multiplicity, [(separation, E, N)])] of the corepresentations a at m and b at n."""
    M = fam.M
    H = M.H
    R1 = fam.corep(a, m)
    R2 = R1 if (a, m) == (b, n) else fam.corep(b, n)
    prod = CC.Product(R1, R2, R1 is R2)
    x1, x2 = M.character(fam.by[a], m), M.character(fam.by[b], n)
    x = {c: CC.CO.times(x1[c], x2[c]) for c in H.components}
    out, made = [], []
    for f, k, mult in DC.decompose(M, x, fam.all):
        R = fam.corep(f, k if k is not None else F(0))
        basis = CC.first_basis(H, prod, R, mult)
        copies = [(sep, E, N) for sep, E, N, _ in CGM.couplings(None, None, prod, R, mult, basis=basis)]
        out.append((f, k, mult, copies))
        made += [(E, N) for _, E, N in copies]
    CGM.unitary(made, prod)
    return out


def big(spinor, other=False):
    if spinor:
        return DC.OTHERH if other else DC.INDEXH
    return F(DC.OTHER if other else DC.INDEX)


# A condition of a family law: volume III's (CC.CONDITIONS), or one of them with the parity of the vector index among the
# three corepresentations, "m" (a vector factor) or "m+n" (a vector result, whose index m+n or |m-n| has the parity of
# m+n plus 1 for |m-n|, 2n being odd); "m > n, m even", "m+n odd".
PARITY = re.compile(r"\A(?:(?P<order>always|m == n|m != n|m > n|m < n), )?(?P<var>m|m\+n) (?P<par>even|odd)\Z")


def holds(cond, m, n):
    """Whether the indices m and n meet a condition."""
    if cond in CC.CONDITIONS:
        return CC.CONDITIONS[cond](m, n)
    x = PARITY.match(cond)
    if not x:
        raise AssertionError("a condition %r" % cond)
    if x.group("order") and not CC.CONDITIONS[x.group("order")](m, n):
        return False
    v = m if x.group("var") == "m" else m + n
    if F(v).denominator != 1:
        raise AssertionError("the parity of %s in %r" % (v, cond))
    return (int(v) % 2 == 0) == (x.group("par") == "even")


def merged(forms, eq, mixed):
    """[(condition, form)] from the closed forms at the points of the order conditions, merged where they agree:
    volume III's merging (always, m != n with |m-n|), the conditions m > n and m < n only for a vector index against a
    spinor index (they are never equal)."""
    gt, lt = forms["m > n"], forms["m < n"]
    if not mixed:
        eqf = forms["m == n"]
        at_equal = CC.evaluate(eqf, *forms["points"]["m == n"])
        if eq(gt, lt) and [x[1] for x in gt] == [x[1] for x in lt] and \
                eq(CC.evaluate(gt, *forms["points"]["m == n"]), at_equal):
            return [("always", gt)]
        if eq(CC.absolute(gt), CC.absolute(lt)) and \
                [x[1] for x in CC.absolute(gt)] == [x[1] for x in CC.absolute(lt)]:
            return [("m != n", CC.absolute(gt)), ("m == n", eqf)]
        return [("m > n", gt), ("m == n", eqf), ("m < n", lt)]
    if eq(gt, lt) and [x[1] for x in gt] == [x[1] for x in lt]:
        return [("always", gt)]
    if eq(CC.absolute(gt), CC.absolute(lt)) and [x[1] for x in CC.absolute(gt)] == [x[1] for x in CC.absolute(lt)]:
        return [("always", CC.absolute(gt))]
    return [("m > n", gt), ("m < n", lt)]


def with_parity(cond, var, par):
    return "%s %s" % (var, par) if cond == "always" else "%s, %s %s" % (cond, var, par)


def pair_rules(fam, a, b, indexed):
    """The closed forms of the product a <= b: ([(condition, form)] for clebsch_gordan, [(condition, form)] for fusion),
    each tested against the rule at every index pair up to INDEX_LAST that meets its condition.  Where the blocks of a
    condition differ with the parity of the vector index among the three (the factors of volume II's spinor matrices
    i^(2n) against a vector family without (-1)^n, in 2D_inf), the conditions of clebsch_gordan carry that parity."""
    H = fam.M.H
    sa, sb = H.is_spinor(a), H.is_spinor(b)
    both = indexed[a] and indexed[b]
    if not both:
        cond = "always"
        m = big(sa) if indexed[a] else F(0)
        n = big(sb) if indexed[b] else F(0)
        form = CC.closed_form(product_at(fam, a, b, m, n), m, n, cond, indexed)
        cg = fu = [(cond, form)]
    else:
        mixed = sa != sb
        var = "m" if mixed else "m+n"
        points = {"m > n": (big(sa, True), big(sb)), "m < n": (big(sa), big(sb, True))}
        if not mixed:
            points["m == n"] = (big(sa), big(sb))
        forms = {cond: CC.closed_form(product_at(fam, a, b, *mn), *mn, cond, indexed) for cond, mn in points.items()}
        forms["points"] = points
        fu = merged(forms, CC.same_terms, mixed)
        # the points of the other parity of the vector index: m or m + n one larger, the order kept
        odd_points = {cond: (mn[0] + 1, mn[1]) if (mixed or cond == "m > n") else (mn[0], mn[1] + 1)
                      for cond, mn in points.items() if cond != "m == n"}
        other = {cond: CC.closed_form(product_at(fam, a, b, *mn), *mn, cond, indexed)
                 for cond, mn in odd_points.items()}
        if all(CC.same(CC.evaluate(forms[c], *odd_points[c]), CC.evaluate(other[c], *odd_points[c]))
               for c in odd_points):
            cg = merged(forms, CC.same, mixed)
        else:
            def parity_of(mn):
                v = mn[0] if mixed else mn[0] + mn[1]
                return "even" if int(v) % 2 == 0 else "odd"
            cg = []
            by_parity = {}
            for c in odd_points:
                by_parity.setdefault(parity_of(points[c]), {})[c] = forms[c]
                by_parity.setdefault(parity_of(odd_points[c]), {})[c] = other[c]
            for par in ("even", "odd"):
                fs = dict(by_parity[par])
                pts = {c: (points[c] if parity_of(points[c]) == par else odd_points[c]) for c in odd_points}
                if not mixed:
                    fs["m == n"] = forms["m == n"]
                    pts["m == n"] = points["m == n"]
                fs["points"] = pts
                for cond, form in merged(fs, CC.same, mixed):
                    if cond == "m == n":
                        # 2n is odd, so m + n = 2n is odd at m == n: the condition needs no parity
                        if par == "odd":
                            cg.append((cond, form))
                        continue
                    cg.append((with_parity(cond, var, par), form))
    ms = H.indices(a, DC.INDEX_LAST) if indexed[a] else [F(0)]
    ns = H.indices(b, DC.INDEX_LAST) if indexed[b] else [F(0)]
    for m in ms:
        for n in ns:
            got = product_at(fam, a, b, m, n)
            for rules, eq in ((cg, CC.same), (fu, CC.same_terms)):
                hit = [form for cond, form in rules if holds(cond, m, n)]
                if len(hit) != 1 or not eq(CC.evaluate(hit[0], m, n), got):
                    raise AssertionError("%s: %s (x) %s at (%s, %s) is not its closed form" % (fam.M.stem, a, b, m, n))
    return cg, fu


def axial(M, coreps, vector, group):
    """(fusion, clebsch_gordan) of an axial record."""
    H = M.H
    fam = Families(M, coreps, vector)
    ids = [e[0] for e in fam.all]
    spinor = {e[0] for e in coreps}
    indexed = {f: H.indexed(f) for f in H.ids}
    fu_rules, products, words = [], [], []
    for i, a in enumerate(ids):
        for b in ids[i:]:
            if a not in spinor and b not in spinor:
                continue
            ea = "m" if indexed[a] else None
            eb = "n" if indexed[b] else None
            cg, fu = pair_rules(fam, a, b, indexed)
            for cond, form in fu:
                fu_rules.append({"a": CC.reference(a, ea), "b": CC.reference(b, eb), "condition": cond,
                                 "terms": [dict(CC.reference(f, e), multiplicity=mult) for f, e, mult, _ in form]})
            d2 = fam.corep(b, big(b in spinor) if indexed[b] else F(0)).d
            for cond, form in cg:
                rows = []
                for f, e, mult, copies in form:
                    rows += [CC.coupling_json(f, e, kappa, sep, E, N, d2) for kappa, (sep, E, N) in enumerate(copies, 1)]
                products.append({"a": CC.reference(a, ea), "b": CC.reference(b, eb), "condition": cond,
                                 "couplings": rows})
                words.append(rule_text(M, fam.all, a, b, cond, form, ea, eb, d2))
    grammar = H.rec["fusion"]
    fusion = {"kind": "family-law", "corepresentations": ids, "rules": fu_rules,
              "condition_grammar": grammar["condition_grammar"], "index_grammar": grammar["index_grammar"],
              "index_symbols": grammar["index_symbols"]}
    table = {"kind": "family-law", "group": group, "corepresentations": ids,
             "rules": list(axial_header(fam)) + words, "products": products}
    return fusion, table


def factor_kinds(H, a, b):
    """The kinds of the factors of a product with a spinor factor, in the words of volume II's documents."""
    return "a vector and a spinor factor" if H.is_spinor(a) != H.is_spinor(b) else "two spinor factors"


def rule_text(M, coreps, a, b, cond, form, ea, eb, d2):
    """volume III's rule in words (continuous_clebsch_gordan.rule_text), the kinds of the factors after the product and
    before its condition, so that a vector and a spinor family, whose labels are alike, give distinct rules."""
    head, sep, rest = CC.rule_text(M, coreps, a, b, "always", form, ea, eb, d2).partition(": ")
    if not sep:
        raise AssertionError("%s: a rule without its colon" % M.stem)
    head += ", " + factor_kinds(M.H, a, b) + ("" if cond == "always" else ", " + cond)
    return head + ": " + rest


def axial_header(fam):
    """The rules that state the layout and the equations, in words."""
    cases = sorted({e[1] for e in fam.all})
    us = []
    if "a" in cases:
        us.append("N in case (a)")
    if "c" in cases:
        us.append("((0, D(a^2)), (1, 0)) on the two irreps of a pair in case (c), D(a^2) = -1 on a spinor pair and +1 "
                  "on a vector pair")
    yield ("e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of volume "
           "I's section 9 for a vector family, the kets of volume II's section 26.1 for a spinor family of its section "
           "29.2, or the two irreps of a pair), the kinds of the factors named after the product (a vector and a spinor "
           "factor, or two spinor factors); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)")
    yield ("every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the "
           "representative, U = %s; its rows and coefficients are the same at every index pair of its condition"
           % " and ".join(us))
    yield ("the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; "
           "otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is "
           "i times a positive number (case a), or is positive (case c)")


# ---------------------------------------------------------------- 2SO3-1p, 2O3-1p, 2O3-SO3
def ket_sign(kind, formula):
    """sign(2j, i): N of a family in the row i (m = j - i), at the column of -m."""
    if kind == "spinor":
        # (-1)^(j+m) = (-1)^(2j - i) = -(-1)^i, 2j odd
        return lambda tj, i: -(-1) ** i
    if formula == "(-1)^m, m = J, ..., -J":
        return lambda tj, i: (-1) ** (tj // 2 - i)
    if formula == "(-1)^(J-m), m = J, ..., -J":
        return lambda tj, i: (-1) ** i
    raise AssertionError("a vector N %r" % formula)


def commutes(t1, t2, t, coupling, s1, s2, s3):
    """The sign s of (N1 (x) N2) C = s C N for volume II's block of D^(j1) (x) D^(j2) -> D^(j) (2j = t), exactly:
    every entry at (m1, m2; M) against the entry at (-m1, -m2; -M), signs and squares; None when neither holds."""
    d1, d2, d = t1 + 1, t2 + 1, t + 1
    C = {}
    for part in coupling["partners"]:
        for x in part["terms"]:
            C[(x["i"] - 1, x["k"] - 1, part["mu"] - 1)] = CC.signed_square(x["e"])
    for s0 in (1, -1):
        ok = True
        for i in range(d1):
            for k in range(d2):
                for mu in range(d):
                    s, q = C.get((d1 - 1 - i, d2 - 1 - k, mu), (0, 0))
                    left = (s * s1(t1, i) * s2(t2, k), q)
                    s, q = C.get((i, k, d - 1 - mu), (0, 0))
                    right = (s0 * s * s3(t, d - 1 - mu), q)
                    if left != right:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            return s0
    return None


def twice(label):
    """2j of a label D^(j) of SU2's table."""
    return int(F(label[3:-1]) * 2)


def spherical(M, coreps, vector, group):
    """(fusion, clebsch_gordan) of 2SO3-1p, 2O3-1p and 2O3-SO3: the family law and the phases of volume II's SU(2)
    blocks."""
    H = M.H
    fam_all = vector + coreps
    by = {e[0]: e for e in fam_all}
    spinor_ids = [e[0] for e in coreps]
    ids = [e[0] for e in fam_all]
    for e in fam_all:
        if e[1] != "a":
            raise AssertionError("%s: the corepresentation %s" % (M.stem, e[0]))
    # the family law, tested by the characters
    fu_rules = []
    for i, a in enumerate(ids):
        for b in ids[i:]:
            if a not in spinor_ids and b not in spinor_ids:
                continue
            targets = set()
            sa, sb = H.is_spinor(a), H.is_spinor(b)
            for ja in H.indices(a, F(9, 2) if sa else F(4)):
                for jb in H.indices(b, F(9, 2) if sb else F(4)):
                    x1, x2 = M.character(by[a], ja), M.character(by[b], jb)
                    x = {c: CC.CO.times(x1[c], x2[c]) for c in H.components}
                    got = DC.decompose(M, x, fam_all, ja + jb)
                    fams = {f for f, _, _ in got}
                    want, k = [], abs(ja - jb)
                    while k <= ja + jb:
                        want.append((k, 1))
                        k += 1
                    if len(fams) != 1 or sorted((k, mult) for _, k, mult in got) != want:
                        raise AssertionError("%s: the product of %s and %s" % (M.stem, a, b))
                    targets |= fams
            target, = targets
            sym_a = ("j1" if sa else "J1")
            fu_rules.append({"a": {"corepresentation": a, "index": sym_a},
                             "b": {"corepresentation": b, "index": "j2"}, "condition": "always",
                             "terms": [{"corepresentation": target, "index_range": {
                                 "from": "|%s-j2|" % sym_a, "step": 1, "symbol": "J" if H.is_spinor(target) is False
                                 else "j", "to": "%s+j2" % sym_a}, "multiplicity": 1}]})
    grammar = H.rec["fusion"]
    fusion = {"kind": "family-law", "corepresentations": ids, "rules": fu_rules,
              "condition_grammar": grammar["condition_grammar"], "index_grammar": grammar["index_grammar"],
              "index_symbols": grammar["index_symbols"]}
    # the table: SU2's blocks with a spinor factor, each with its phase
    su2 = serialize.read_json(names.catalogue_path("double", "data/json/SU2.json"))["clebsch_gordan"]
    if su2["twoJ_max_tabulated"] != 20 or len(su2["files"]) != DC.SU2_FILES:
        raise AssertionError("SU2's table")
    vec = vector[0][0] if len(vector) == 1 else next(e[0] for e in vector if e[0].endswith("g"))
    spin = coreps[0][0] if len(coreps) == 1 else next(e[0] for e in coreps if e[0].endswith("g"))
    sv = ket_sign("vector", M.vector_n(vec)["antidiag"])
    ss = ket_sign("spinor", None)
    products = []
    for fi, entry in enumerate(su2["files"]):
        data = serialize.read_json(names.catalogue_path("double", entry["path"]))
        if data["twoj1"] != fi or len(data["products"]) != entry["products"]:
            raise AssertionError("SU2's file %s" % entry["path"])
        for pi, p in enumerate(data["products"]):
            t1, t2 = twice(p["a"]), twice(p["b"])
            rows = []
            for k, c in enumerate(p["couplings"]):
                t = twice(c["c"])
                if (c["kappa"], c["separation"], c["N"]) != (1, "unique", {"f": "q", "v": [1, 1]}):
                    raise AssertionError("SU2's coupling %s %d %d" % (entry["path"], pi, k))
                signs = [ss if x % 2 else sv for x in (t1, t2, t)]
                s = commutes(t1, t2, t, c, *signs)
                expected = expected_sign(M, t1, t2, t)
                if s != expected:
                    raise AssertionError("%s: D^(%s/2) (x) D^(%s/2) -> D^(%s/2): s = %s" % (M.stem, t1, t2, t, s))
                rows.append({"c": c["c"], "kappa": 1, "separation": "unique", "phase": "1" if s == 1 else "i"})
            products.append({"a": p["a"], "b": p["b"], "table": pointer("double", "SU2", "/clebsch_gordan/files/%d" % fi),
                             "product": pi, "couplings": rows})
    table = {"kind": "table", "group": group, "twoJ_max_tabulated": 20, "corepresentations": [vec, spin],
             "rules": list(spherical_rules(M)), "products": products}
    return fusion, table


def expected_sign(M, t1, t2, t):
    """The sign that the conventions state: in 2SO3-1p and 2O3-1p (-1)^J for the integer J among j1, j2 and j (the
    vector factor or the vector result); in 2O3-SO3 always 1."""
    if M.m == "O3-SO3":
        return 1
    J = next(x for x in (t1, t2, t) if x % 2 == 0) // 2
    return (-1) ** J


def spherical_rules(M):
    yield ("D^(J1) (x) D^(j2) = sum_{j=|J1-j2|}^{J1+j2} D^(j) and D^(j1) (x) D^(j2) = sum_{J=|j1-j2|}^{j1+j2} D^(J), "
           "each once; the table lists the blocks of volume II's SU(2) table with a spinor factor, j1 <= j2 <= 10, "
           "in its order (the field clebsch_gordan of volume II's record SU2, one file per 2j1)")
    if M.m == "O3-SO3":
        yield ("every coupling is volume II's Condon-Shortley block C with the phase 1: <j1 -m1 j2 -m2 | j -M> = "
               "(-1)^(j1+j2-j) <j1 m1 j2 m2 | j M> gives (N1 (x) N2) C = C N, N = (-1)^(j+m) on the spinor kets "
               "(U_Theta, CONVENTIONS.md 41.1) and (-1)^(J-m) on the vector kets, in the row of m and the column of -m, "
               "the representative i~ Theta")
    else:
        yield ("every coupling is volume II's Condon-Shortley block C with the phase 1 when the integer J among j1, j2 "
               "and j is even and i when it is odd: <j1 -m1 j2 -m2 | j -M> = (-1)^(j1+j2-j) <j1 m1 j2 m2 | j M> gives "
               "(N1 (x) N2) C = (-1)^J C N, N = (-1)^(j+m) on the spinor kets (U_Theta, CONVENTIONS.md 41.1) and "
               "(-1)^m on the vector kets, in the row of m and the column of -m")
    if M.m == "O3-1p":
        yield ("Pin^-(3)1' only: the coefficients do not depend on the parities; the table lists the blocks of SU(2), "
               "whose labels carry no parity, and c has the parity p1 p2")


def tables(M, coreps, vector, group):
    """(fusion, clebsch_gordan) of the record of the continuous group 2M."""
    if M.H.spherical:
        return spherical(M, coreps, vector, group)
    return axial(M, coreps, vector, group)
