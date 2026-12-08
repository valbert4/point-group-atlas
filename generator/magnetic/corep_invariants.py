"""The invariants of each corepresentation of a finite magnetic point group (magnetic/CONVENTIONS.md section 35.3): the
field `invariants.corepresentations`.

The partners x_1, ..., x_d of a copy of a corepresentation D (section 32.4) are kets; a polynomial in them is a ket of
a symmetric power, on which the group acts as on the copy: h in H by the partner law, the representative's inverse by
U^* with the coefficients conjugated (D(a) = U K).  As sets of operators these are the matrices of the level (the
convention in which a function moves with the points, level_couplings.corep_level), which this module uses.  The
invariant polynomials of D are those of H on its space (the irrep, twice the irrep, or the irrep and its partner); the
antiunitary half acts on them as an antilinear involution and fixes a real form of the same Hilbert series (Galois
descent).  For each corepresentation the field holds:

- hilbert_series: the holomorphic Molien series |H|^-1 sum_h 1/det(1 - t D(h)) over the denominator of the rule of
  the levels (rotation/CONVENTIONS.md section 19), or, where D is a level of H of volume I (case (a), dimension >= 2),
  the pointers to that level's denominator and to the numerator of its trivial irrep;
- the generators fixed by the representative: where volume I holds the ring of the level's image (dimension 3, the
  image record's invariants carried by the conjugator of the level's chain), the pointer to it and the fixed
  combinations of its generators, degree by degree; otherwise the generators themselves, chosen degree by degree as
  the reduced row echelon basis over R of the fixed invariants orthogonal (Fischer product) to the products of the
  generators of lower degree, in descending lexicographic order of the monomials, at the scale of bw_scale; up to the
  bound of Noether (the order of the image) for dimension 1 and 2, so that the generators are complete, and to degree 12
  for the levels G and H of I, whose complex generators and certificate are read from
  generator/data/magnetic_invariants.json.gz."""
import math
from fractions import Fraction as Fr

from ..exact.cyclo import Cyc
from . import pointer
from . import lc_field as LF
from . import level_couplings as LC
from . import polyinv as PI

DATA_PATH = "data/magnetic_invariants.json.gz"
HIGH_CAP = 12


def to_cyc(x):
    return Cyc.from_json(x.to_json())


def key_str(k):
    return ",".join(str(t) for t in k)


def scaled_poly(F, p):
    """A polynomial at the scale of bw_scale (its monomials keyed "a,b,...", in descending lexicographic order)."""
    from . import bw_scale as BSC
    keys = sorted(p, reverse=True)
    vec = BSC.scaled_vector([{"exponents": key_str(k)} for k in keys], [to_cyc(p[k]) for k in keys], 0)
    vec.pop("mu", None)
    return vec


def poly_from_scaled(F, vec):
    fac = F.exact(vec["factor"]) if "factor" in vec else None
    out = {}
    for c in vec["components"]:
        k = tuple(int(t) for t in c["exponents"].split(","))
        out[k] = F.exact(c["e"]) if "e" in c else fac * Fr(c["q"][0], c["q"][1])
    return out


# ---------------------------------------------------------------- the group on the partners
class CorepRing:
    """One corepresentation as a level: the unitary operators of a generating set of H and sigma (the representative)
    on polynomials in its partners."""

    def __init__(self, G, cr):
        self.G, self.cr = G, cr
        F = G.F
        self.F = F
        self.lv = LC.corep_level(G, cr)
        self.d = self.lv.dim
        hgens = []
        span = {G.identity()}
        for u in G.H:
            i = G.idx[(u, 0)]
            if i in span:
                continue
            hgens.append(i)
            frontier = list(span)
            while frontier:
                new = []
                for s in frontier:
                    for g in hgens:
                        p = G.mul(s, g)
                        if p not in span:
                            span.add(p)
                            new.append(p)
                frontier = new
            if len(span) == len(G.H):
                break
        self.hgens = hgens
        self.ops = sorted([PI.Operator(F, self.lv.T[i]) for i in hgens], key=lambda o: 0 if o.diagonal else 1)
        self.sigma = PI.Operator(F, self.lv.T[G.a], anti=True)
        # the image: the distinct matrices of H
        keys = set()
        for u in G.H:
            keys.add(tuple(x for row in self.lv.T[G.idx[(u, 0)]] for x in row))
        self.image_order = len(keys)

    def is_invariant(self, p):
        return all(op(p) == p for op in self.ops)

    def character(self):
        """[trace of D(h)] over the elements of H, in G.H's order."""
        return [LF.trace(self.lv.T[self.G.idx[(u, 0)]]) for u in self.G.H]


# ---------------------------------------------------------------- Molien series
class _Rep:
    """The duck-typed representation that double.invariants.molien reads: the series dim (Sym^n V)^H and the orders of
    the eigenvalues, from the matrices of the level on H."""

    def __init__(self, R):
        self.R = R
        G = R.G
        self.N = R.d
        self.order = len(G.H)
        self.mats = [R.lv.T[G.idx[(u, 0)]] for u in G.H]
        F = R.F
        self._esyms = {}
        for M in self.mats:
            ps = []
            P = M
            for k in range(1, self.N + 1):
                ps.append(LF.trace(P))
                P = LF.mat_mul(P, M)
            e = [F.one]
            for i in range(1, self.N + 1):
                s = F.zero
                for j in range(1, i + 1):
                    term = e[i - j] * ps[j - 1]
                    s = s + term if j % 2 else s - term
                e.append(s * Fr(1, i))
            key = tuple(e)
            self._esyms[key] = self._esyms.get(key, 0) + 1

    def series(self, top):
        F = self.R.F
        acc = [F.zero] * (top + 1)
        for e, count in self._esyms.items():
            h = [F.one]
            for n in range(1, top + 1):
                s = F.zero
                for i in range(1, min(n, self.N) + 1):
                    term = e[i] * h[n - i]
                    s = s + term if i % 2 else s - term
                h.append(s)
            for n in range(top + 1):
                acc[n] = acc[n] + h[n] * count
        out = []
        for a in acc:
            q = a * Fr(1, self.order)
            if not q.is_rational() or q.as_fraction().denominator != 1:
                raise AssertionError("a Molien coefficient is not an integer")
            out.append(int(q.as_fraction()))
        return out

    def eigen_orders(self):
        """{m: the largest multiplicity of a primitive m-th root of unity among the eigenvalues of one matrix}."""
        F = self.R.F
        out = {}
        for M in self.mats:
            # the order of M
            o, P = 1, M
            I = LF.identity(F, self.N)
            while not LF.mat_equal(P, I):
                P = LF.mat_mul(P, M)
                o += 1
            ps = [LF.trace(LF.identity(F, self.N))]
            P = M
            for k in range(1, o):
                ps.append(LF.trace(P))
                P = LF.mat_mul(P, M)
            if F.L % o:
                raise AssertionError("an element of order %d outside the field Q(zeta_%d)" % (o, F.L))
            for j in range(o):
                s = F.zero
                for i in range(o):
                    s = s + ps[i] * F.zeta(o, -j * i)
                mult = int((s * Fr(1, o)).as_fraction())
                if mult:
                    m = o // math.gcd(j, o)
                    out[m] = max(out.get(m, 0), mult)
        return out


def molien(R):
    from ..double import invariants as DI
    den, num = DI.molien(_Rep(R))
    return {"numerator": num, "denominator": den}


def expand_series(hs, top):
    """The coefficients t^0..t^top of numerator / prod (1 - t^a)."""
    c = list(hs["numerator"]) + [0] * (top + 1)
    c = c[:top + 1]
    for a in hs["denominator"]:
        for n in range(a, top + 1):
            c[n] += c[n - a]
    return c


# ---------------------------------------------------------------- generators
def real_ring(R, cap):
    """[(degree, real generator)] of degree <= cap (module docstring)."""
    from ..double.invariants import exponents
    F, d = R.F, R.d
    gens = []
    for n in range(1, cap + 1):
        inv = PI.invariants(F, d, n, R.ops)
        if not inv:
            continue
        prods = []
        if gens:
            for e in exponents([g for g, _ in gens], n):
                p = {(0,) * d: F.one}
                for (dg, f), a in zip(gens, e):
                    for _ in range(a):
                        p = PI.pmul(F, p, f)
                prods.append(p)
        if prods:
            rows = [[PI.fischer(F, p, f) for f in inv] for p in prods]
            comp = [PI.combine(F, c, inv) for c in PI.nullspace(F, rows, len(inv))]
        else:
            comp = inv
        if not comp:
            continue
        for g in real_basis(R, comp, n):
            gens.append((n, g))
    return gens


def real_basis(R, comp, n, check_invariant=True):
    """The reduced row echelon basis over R, in descending lexicographic order of the monomials, of the fixed vectors of
    sigma in the span of `comp`, each at the scale of bw_scale."""
    F = R.F
    fixed = PI.fixed_combinations(F, comp, R.sigma)
    polys = [PI.combine(F, c, comp) for c in fixed]
    mons = list(PI.monomials(R.d, n))
    index = {m: i for i, m in enumerate(mons)}
    coords = [PI.to_vector(F, p, index) for p in polys]
    out = []
    for c in PI.real_echelon(F, coords):
        p = PI.from_vector(c, mons)
        if R.sigma(p) != p or (check_invariant and not R.is_invariant(p)):
            raise AssertionError("a generator that is not a fixed invariant")
        vec = scaled_poly(F, p)
        out.append(poly_from_scaled(F, vec))
    return out


def gens_json(F, gens):
    return [dict({"degree": d}, **scaled_poly(F, p)) for d, p in gens]


# ---------------------------------------------------------------- volume I's rings
def level_index(Hrec, iid):
    for k, lv in enumerate(Hrec.get("subduction_unitary", {}).get("levels", [])):
        if lv["irrep_id"] == iid:
            return k, lv
    return None, None


def image_ring(R, Hstem, Hrec, k, lv):
    """The ring of the level's image in volume I carried to the partners (F_k(x) = f_k(x u^-1), u the conjugator), or
    None when the chain names no image record."""
    img = lv["chain"].get("image", {})
    if "record" not in img:
        return None
    F = R.F
    stem = img["record"].split("/")[-1][:-5]
    irec = LC._read("rotation", stem)
    u = LC.mat(F, img["conjugator"])
    ui = inverse(F, u)
    sub = PI.Operator(F, ui)
    gens = []
    for p in irec["invariants"]["polynomials"]:
        f = {tuple(int(t) for t in key.split(",")): F.exact(v) for key, v in p["poly"].items()}
        g = sub(f)
        if not R.is_invariant(g):
            raise AssertionError("volume I's invariant of %s carried to the partners is not invariant" % stem)
        gens.append((p["degree"], g))
    return stem, gens


def inverse(F, M):
    n = len(M)
    A = [list(M[i]) + [F.one if j == i else F.zero for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if not A[r][c].is_zero())
        A[c], A[p] = A[p], A[c]
        inv = A[c][c].inverse()
        A[c] = [x * inv for x in A[c]]
        for r in range(n):
            if r != c and not A[r][c].is_zero():
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


def fixed_combinations_of(R, gens):
    """[(degree, combination)] of the generators `gens` fixed by sigma, degree by degree (md_invariants)."""
    from .md_invariants import scaled, vector_values
    F = R.F
    blocks = {}
    for k, (d, _) in enumerate(gens):
        blocks.setdefault(d, []).append(k)
    out = []
    for d, idx in sorted(blocks.items()):
        basis = [gens[k][1] for k in idx]
        for c in PI.fixed_combinations(F, basis, R.sigma):
            nz = [j for j in range(len(idx)) if not c[j].is_zero()]
            vec = scaled([{"generator": idx[j] + 1} for j in nz], [c[j] for j in nz])
            vals = vector_values(F, vec)
            form = {}
            for comp, v in zip(vec["components"], vals):
                form = PI.padd(F, form, gens[comp["generator"] - 1][1], v)
            if R.sigma(form) != form:
                raise AssertionError("a combination that sigma does not fix")
            out.append(dict({"degree": d}, **vec))
    return out


def high_data(name):
    import os
    from .. import serialize
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), DATA_PATH)
    return serialize.read_json_gz(path)["I"][name]


# ---------------------------------------------------------------- the record's field
def corep_entries(stem, rec):
    """invariants.corepresentations of the finite record being built."""
    G = LC.Group("magnetic", stem, rec)
    g = rec["group"]
    Hstem = LC.split(g["H"] if g["magnetic_type"] == "III" else g["G"])[1]
    Hrec = LC._read("rotation", Hstem)
    out = []
    for cr in rec["corepresentations"]:
        R = CorepRing(G, cr)
        F = R.F
        e = {"corepresentation": cr["irrep"], "case": cr["case"], "dim": R.d}
        series = molien(R)
        k, lv = (level_index(Hrec, cr["irrep"]) if cr["case"] == "a" and R.d >= 2 else (None, None))
        if lv is not None:
            gf = lv["symmetric"]["generating_function"]
            j = next(i for i, x in enumerate(gf["numerators"]) if x["irrep_id"] == Hrec["character_table"]["irreps"][0]["id"])
            mine = expand_series(series, 60)
            theirs = expand_series({"numerator": gf["numerators"][j]["coefficients"], "denominator": gf["denominator"]}, 60)
            if mine != theirs:
                raise AssertionError("%s: the Molien series of %s is not volume I's" % (stem, cr["irrep"]))
            base = "/subduction_unitary/levels/%d/symmetric/generating_function" % k
            e["hilbert_series"] = {"numerator": pointer("rotation", Hstem, base + "/numerators/%d/coefficients" % j),
                                   "denominator": pointer("rotation", Hstem, base + "/denominator")}
        else:
            e["hilbert_series"] = series
        ring = image_ring(R, Hstem, Hrec, k, lv) if lv is not None else None
        if ring is not None:
            istem, igens = ring
            e["ring"] = pointer("rotation", istem, "/invariants")
            e["conjugator"] = pointer("rotation", Hstem, "/subduction_unitary/levels/%d/chain/image/conjugator" % k)
            e["generators"] = fixed_combinations_of(R, igens)
            e["complete"] = True
        elif R.d >= 4:
            # the ring of the data file (computed and certified with Sage and Singular); sigma maps each degree's
            # generators onto their span, or sigma_matrix stops
            name = cr["irrep"][:-1] if cr["irrep"].endswith("g") else cr["irrep"]
            data = high_data(name)
            gens = [(x["degree"], {tuple(int(t) for t in key.split(",")): F.exact(v) for key, v in x["poly"].items()})
                    for x in data["generators"]]
            real = []
            blocks = {}
            for kk, (dg, _) in enumerate(gens):
                blocks.setdefault(dg, []).append(kk)
            for dg, idx in sorted(blocks.items()):
                for p in real_basis(R, [gens[kk][1] for kk in idx], dg, check_invariant=False):
                    real.append((dg, p))
            e["generators"] = gens_json(F, real)
            e["degree_cap"] = data["degree_cap"]
            e["complete"] = data["complete"]
        else:
            cap = R.image_order
            e["generators"] = gens_json(F, real_ring(R, cap))
            e["complete"] = True
        out.append(e)
    return out


# ---------------------------------------------------------------- continuous groups
# The spherical families D^(J): their series for J <= SPHERICAL_J (invariant_counts: the invariants of SU(2) in the
# binary forms of degree 2J, which are those of SO(3) in D^(J)), over the denominator of the rule of the levels.
SPHERICAL_J = 4


def spherical_series(J, even_only):
    from ..double import invariants as DI
    from ..tables import unitary as UN
    top = 160
    counts = DI.invariant_counts(2 * J, top)
    if even_only:
        counts = [c if n % 2 == 0 else 0 for n, c in enumerate(counts)]
    if J == 0:
        return {"numerator": [1], "denominator": [2] if even_only else [1]}
    d = 2 * J + 1 - 3                       # the dimension of the ring of D^(J), J >= 1
    if J == 1:
        return {"numerator": [1], "denominator": [2]}

    def numerator(den, n):
        c = counts[:n + 1]
        for a in den:
            c = [c[k] - (c[k - a] if k >= a else 0) for k in range(len(c))]
        return c
    p = 1
    while True:
        for f in UN.factorizations(p, d, 1, p):
            den = sorted(f)
            c = numerator(den, 40)
            if min(c) < 0:
                continue
            n_top = 2 * sum(den) + 2 * J
            if n_top > top:
                continue
            c = numerator(den, n_top)
            deg = max((k for k, x in enumerate(c) if x), default=0)
            if min(c) < 0 or deg > sum(den):
                continue
            return {"numerator": c[:deg + 1], "denominator": den}
        p += 1


def continuous_entries(stem, rec):
    """invariants.corepresentations of a continuous record: per family, the Molien series and the degrees of its
    generators, by the image of the family of H (volume I's `image`): a one-dimensional family of image C_1 or C_2
    (x or x^2), of image C_inf (the constants only), a two-dimensional family (the invariant quadratic form), a complex
    pair of one-dimensional families (their product), and the spherical families D^(J) for J <= SPHERICAL_J by their
    series alone."""
    g = rec["group"]
    Hstem = LC.split(g["H"] if g["magnetic_type"] == "III" else g["G"])[1]
    Hrec = LC._read("rotation", Hstem)
    fams = {f["id"]: f for f in Hrec["character_functions"]["irrep_families"]}
    out = []
    for c in rec["corepresentations"]:
        f = fams[c["family"]]
        e = {"corepresentation": c["family"], "case": c["case"]}
        if c.get("index"):
            e["index"] = c["index"]
        image = f.get("image")
        if isinstance(image, list):                           # D^(J) of SO(3) or O(3)
            even = any(x.get("schoenflies") == "O(3)" for x in image)
            e["instances"] = [{"J": J, "dim": 2 * J + 1, "hilbert_series": spherical_series(J, even and J >= 0 and
                                                                                         f["id"].endswith("u"))}
                              for J in range(0, SPHERICAL_J + 1)]
            out.append(e)
            continue
        d = f["dim"] * (1 if c["case"] == "a" else 2)
        e["dim"] = d
        if c["case"] == "c":
            e["hilbert_series"] = {"numerator": [1], "denominator": [2]}
            e["generator_degrees"] = [2]
        elif d == 1 and image == "C_1":
            e["hilbert_series"] = {"numerator": [1], "denominator": [1]}
            e["generator_degrees"] = [1]
        elif d == 1 and image == "C_2":
            e["hilbert_series"] = {"numerator": [1], "denominator": [2]}
            e["generator_degrees"] = [2]
        elif d == 1:
            e["hilbert_series"] = {"numerator": [1], "denominator": []}
            e["generator_degrees"] = []
        elif d == 2:
            e["hilbert_series"] = {"numerator": [1], "denominator": [2]}
            e["generator_degrees"] = [2]
        else:
            raise NotImplementedError("%s: the family %s" % (stem, c["family"]))
        out.append(e)
    return out
