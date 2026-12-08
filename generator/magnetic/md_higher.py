"""The invariants of the spinor levels of dimension 4 and 6 of a preimage of magnetic type II or III
(magnetic-double/CONVENTIONS.md section 45.4, field invariants.higher): the real form that the antiunitary half fixes in
volume II's ring of a spinor irrep of dimension 4 or 6 of 2H (double/CONVENTIONS.md section 26.4, `higher`), and in the
ring of 2T on D^(3/2) for the joined level 1G3/2 2G3/2 (case (c)) of the groups whose 2H is 2T or 2Th.

The partners are the kets X_i = u^i v^(2J-i) of D^(J); an element with SU(2) part U acts on them as on the forms of
degree 2J (md_binary), time reversal by X_i -> (-1)^(2J-i) X_(2J-i) after conjugating the coefficients, the
antiunitary element (x, 1) as Theta after x.  On the invariants every element of the antiunitary coset acts alike, so
sigma is computed with an element of the coset whose SU(2) part acts on the X_i as a monomial matrix (the identity when
the coset holds the lift of the inversion).  The Fischer product weighs X^a by prod a_i! (i! (2J-i)!)^(a_i), as volume
II's does.

The ring of 2T on D^(3/2), which no record of volume II holds: its generators of degree at most DEGREE_CAP, chosen in each
degree as volume II chooses its `higher` generators (the invariants orthogonal to the products of lower degree, the
reduced echelon basis in descending lexicographic order of the exponents, each scaled to coprime cyclotomic integers),
computed here; its primary invariants and its completeness are read from generator/data/magnetic_invariants.json.gz
(computed with Sage and Singular), which also holds the generators: the two must be equal."""
import math
from fractions import Fraction as Fr
from math import comb, factorial

from .. import serialize
from ..exact.cyclo import Cyc
from . import pointer
from . import lc_field as LF
from . import level_couplings as LC
from . import md_binary as MB
from . import polyinv as PI

DEGREE_CAP = 12
DATA_PATH = "data/magnetic_invariants.json.gz"
# the base of volume II's `higher` entries, by the base of 2H
HIGHER_BASES = ("O", "Td", "Oh", "I", "Ih")
JOINED_BASES = ("T", "Th")


def weights(twoJ):
    return [factorial(i) * factorial(twoJ - i) for i in range(twoJ + 1)]


def key_tuple(k):
    return tuple(int(t) for t in k.split(","))


def poly_of(F, poly):
    return {key_tuple(k): F.exact(v) for k, v in poly.items()}


def poly_json(p):
    return {",".join(str(t) for t in k): v.to_json() for k, v in sorted(p.items(), reverse=True)}


def x_matrix(F, M, twoJ):
    """The substitution u -> M00 u + M10 v, v -> M01 u + M11 v on X_i = u^i v^(2J-i), as the matrix C with
    X_mu -> sum_nu X_nu C[nu][mu] (rows nu: the X of the image)."""
    C = LF.zeros(F, twoJ + 1, twoJ + 1)
    a, c = M[0][0], M[1][0]          # image of u: a u + c v
    b, d = M[0][1], M[1][1]          # image of v: b u + d v
    for i in range(twoJ + 1):
        j = twoJ - i
        # (a u + c v)^i (b u + d v)^j
        for r in range(i + 1):
            for s in range(j + 1):
                term = F.one * (comb(i, r) * comb(j, s))
                for _ in range(r):
                    term = term * a
                for _ in range(i - r):
                    term = term * c
                for _ in range(s):
                    term = term * b
                for _ in range(j - s):
                    term = term * d
                if term.is_zero():
                    continue
                k = r + s                    # the power of u
                C[k][i] = C[k][i] + term
    return C


def theta_x(F, twoJ):
    """Theta on the X_i: X_i -> (-1)^(2J-i) X_(2J-i) (u -> v, v -> -u)."""
    C = LF.zeros(F, twoJ + 1, twoJ + 1)
    for i in range(twoJ + 1):
        C[twoJ - i][i] = F.int((-1) ** (twoJ - i))
    return C


class XGroup:
    """2H on the kets X_i of D^(J): its unitary operators and sigma."""

    def __init__(self, B, twoJ):
        F = B.F
        self.F, self.twoJ, self.B = F, twoJ, B
        self.w = weights(twoJ)
        self.ops = [PI.Operator(F, x_matrix(F, LF.dagger(U), twoJ)) for U in B.UH]
        self.gens = B.gens
        # sigma by a coset element whose SU(2) part acts monomially, the representative otherwise
        U = coset_monomial(B)
        X = PI.Operator(F, x_matrix(F, LF.dagger(U), twoJ))
        T = PI.Operator(F, theta_x(F, twoJ), anti=True)
        self.sigma = lambda p: T(X(p))

    def is_invariant(self, p):
        return all(self.ops[k](p) == p for k in self.gens)


def coset_monomial(B):
    """The SU(2) part (in 2H's frame) of an element of the antiunitary coset that is diagonal or antidiagonal, the
    representative's when none is."""
    F = B.F
    cands = []
    for U in B.UH:
        V = LF.mat_mul(B.Ux, U)
        cands.append(V)
    for V in cands:
        if (V[0][1].is_zero() and V[1][0].is_zero()) or (V[0][0].is_zero() and V[1][1].is_zero()):
            return V
    return B.Ux


def data():
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), DATA_PATH)
    return serialize.read_json_gz(path)


# ---------------------------------------------------------------- the ring of 2T on D^(3/2)
def ring_generators(XG, cap=DEGREE_CAP):
    """[(degree, form)] of the generators of degree <= cap of the invariants of XG's group, by volume II's rule."""
    from ..double.invariants import exponents
    F = XG.F
    d = XG.twoJ + 1
    ops = [XG.ops[k] for k in XG.gens]
    gens = []
    for n in range(1, cap + 1):
        inv = PI.invariants(F, d, n, ops)
        if not inv:
            continue
        mons = list(PI.monomials(d, n))
        index = {m: i for i, m in enumerate(mons)}
        prods = []
        if gens:
            for e in exponents([g for g, _ in gens], n):
                p = {(0,) * d: F.one}
                for (dg, f), a in zip(gens, e):
                    for _ in range(a):
                        p = PI.pmul(F, p, f)
                prods.append(p)
        # the invariants orthogonal to the products (Fischer, weights of the X_i)
        if prods:
            rows = [[PI.fischer(F, p, f, XG.w) for f in inv] for p in prods]
            comp = []
            for c in PI.nullspace(F, rows, len(inv)):
                comp.append(PI.combine(F, c, inv))
        else:
            comp = inv
        if not comp:
            continue
        ech = LF.Echelon(len(mons))
        for f in comp:
            ech.add(PI.to_vector(F, f, index))
        for v in ech.basis():
            f = PI.from_vector(v, mons)
            gens.append((n, coprime_cyc(F, f)))
    return gens


def coprime_cyc(F, f):
    """f scaled by a positive rational so that the coordinates of its coefficients in the power basis at their least
    conductors are coprime integers (volume II's `coprime`)."""
    num, den = 0, 1
    for v in f.values():
        for q in to_cyc(v).minimal().c:
            if q:
                num = math.gcd(num, abs(q.numerator))
                den = den * q.denominator // math.gcd(den, q.denominator)
    lam = Fr(den, num)
    return {k: v * lam for k, v in f.items()}


def to_cyc(x):
    return Cyc.from_json(x.to_json())


def _blocks(gens):
    out = {}
    for k, (d, _) in enumerate(gens):
        out.setdefault(d, []).append(k)
    return out


def fixed_generators_w(F, gens, sigma, w):
    from .md_invariants import scaled, vector_values
    out = []
    for d, idx in sorted(_blocks(gens).items()):
        basis = [gens[k][1] for k in idx]
        for c in PI.fixed_combinations(F, basis, sigma, w):
            nz = [j for j in range(len(idx)) if not c[j].is_zero()]
            vec = scaled([{"generator": idx[j] + 1} for j in nz], [c[j] for j in nz])
            vals = vector_values(F, vec)
            form = {}
            for comp, v in zip(vec["components"], vals):
                form = PI.padd(F, form, gens[comp["generator"] - 1][1], v)
            if sigma(form) != form:
                raise AssertionError("a generator that sigma does not fix")
            out.append((d, vec, form))
    return out


def higher_block(rec, stem, B):
    """invariants.higher of the record being built, or []."""
    hbase = B.Hstem[1:]
    out = []
    coreps = rec["corepresentations"]
    if hbase in HIGHER_BASES:
        higher = B.H2["invariants"].get("higher", [])
        for j, h in enumerate(higher):
            cr = next((c for c in coreps if c["irrep"] == h["irrep_id"] or c.get("partner") == h["irrep_id"]), None)
            if cr is None or cr["irrep"] != h["irrep_id"]:
                continue
            if cr["case"] != "a":
                raise NotImplementedError("%s: a spinor irrep of dimension %d in case %s" % (stem, h["dim"], cr["case"]))
            if "same_as" in h:
                ring_ptr = h["same_as"]
                entry = LC.resolve(ring_ptr)
            else:
                ring_ptr = pointer("double", B.Hstem, "/invariants/higher/%d" % j)
                entry = h
            twoJ = h["dim"] - 1
            XG = XGroup(B, twoJ)
            F = B.F
            # volume II's generators, certified there; sigma maps each degree's span onto itself, or sigma_matrix stops
            gens = [(x["degree"], poly_of(F, x["poly"])) for x in entry["generators"]]
            fixed = fixed_generators_w(F, gens, XG.sigma, XG.w)
            out.append({"corepresentation": cr["irrep"], "case": "a", "dim": h["dim"], "ring": ring_ptr,
                        "generators": [dict({"degree": d}, **vec) for d, vec, _ in fixed]})
    if hbase in JOINED_BASES:
        for cr in coreps:
            if cr["case"] != "c":
                continue
            d1 = LC.irrep_entry(B.H2, cr["irrep"])["dim"]
            if d1 != 2:
                continue
            members = [cr["irrep"], cr["partner"]]
            labels = [LC.irrep_entry(B.H2, m)["label"] for m in members]
            if not all("G_3/2" in l for l in labels):
                continue
            XG = XGroup(B, 3)
            F = B.F
            ring = joined_ring(XG)
            gens = [(x["degree"], poly_of(F, x["poly"])) for x in ring["generators"]]
            for d, f in gens:
                if not XG.is_invariant(f):
                    raise AssertionError("%s: a generator of 2T's ring on D^(3/2) is not invariant" % stem)
            fixed = fixed_generators_w(F, gens, XG.sigma, XG.w)
            e = {"corepresentation": cr["irrep"], "case": "c", "members": members, "dim": 4}
            e.update(ring_reference(stem, cr["irrep"], ring))
            e["generators"] = [dict({"degree": d}, **vec) for d, vec, _ in fixed]
            out.append(e)
    return out


# The record that holds the ring of 2T on D^(3/2); the others name it (same_as).
JOINED_HOLDER = ("2T-1p", "1G3h")


def ring_reference(stem, irrep, ring):
    if (stem, irrep) == JOINED_HOLDER:
        return {"ring": {"generators": ring["generators"], "degree_cap": ring["degree_cap"],
                         "complete": ring["complete"], "primary": ring["primary"]}}
    return {"same_as": pointer("magnetic-double", JOINED_HOLDER[0], "/invariants/higher/0/ring")}


_JOINED = {}


def joined_ring(XG):
    """The generators of 2T's ring on D^(3/2) (ring_generators, computed once), with the primary invariants and the
    completeness of the data file, whose generators must be these."""
    if "ring" not in _JOINED:
        gens = ring_generators(XG)
        stored = data()["2T"]["D(3/2)"]
        mine = [{"degree": d, "poly": poly_json(f)} for d, f in gens]
        if mine != stored["generators"]:
            raise AssertionError("the generators of 2T's ring on D^(3/2) are not those of %s" % DATA_PATH)
        _JOINED["ring"] = {"generators": mine, "degree_cap": DEGREE_CAP, "complete": stored["complete"],
                           "primary": stored["primary"]}
    return _JOINED["ring"]
