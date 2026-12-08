"""The couplings of a level of the continuous records of magnetic and magnetic-double (magnetic/CONVENTIONS.md section
37.8, magnetic-double/CONVENTIONS.md section 49.7): the fields level_couplings and vector_series and the gzipped files
data/level_couplings/<record>.json.gz, as level_couplings.py writes them for the finite records (section 35.2).

The levels are the families of corepresentations of the record (single-valued in magnetic, spinor in magnetic-double),
each at every index, and in an axial group the restrictions D(j) of the parent's D^(j,+) (j = 1, 2 in magnetic, 1/2,
3/2 in magnetic-double).  Every count is a Haar integral over the class space (continuous.py, dcontinuous.py): the group
M is read through its preimage 2M in Pin^-(3)1', whose unitary half is the group 2H of volume II and whose antiunitary
elements (x, 1), x in 2G, square to (E-bar x^2, 0) (magnetic-double/CONVENTIONS.md section 40.2); a vector level and a
quantity of integer rank do not see E-bar, so the integrals of volume III are those of its preimage.

For each family and kind a rule gives the count at every index and rank: pieces (condition, count) over the rank's
parity and its bound by twice the index, found on the counts of the indices up to RULE_INDEX and the ranks up to
RULE_RANK and tested against all of them.  The members of index up to the cap (CAP_AXIAL; J <= 4 in SO(3)1', O(3)1' and
O(3)(SO(3)), j <= 7/2 in their preimages) and the restrictions carry the fields of a finite level, and their coupling
tensors at ranks up to 4 are in the record's file.

The tensors follow the copy rules of section 35.2, by the same code (level_couplings.py) on a model of the record: in
magnetic type II the copies of the record's Clebsch-Gordan family laws carried into the operators by Theta and the
blocks of volume I at J = l (section 14.1, both parities), or on a restriction or a member of D^(J) the unit tensor
operators; in magnetic type III the inherited rule on the bases adapted to the representative (bw_continuous.py).
A coupling is invariant under the circle of rotations about z when its keys have total weight 0, and under the rest of
the group when the elements at angle 0 of its components fix it (with a rotation about y in a spherical group); every
set of couplings is tested exactly against these, Hermitian, independent and as many as the count."""
import functools
from fractions import Fraction as Fr
from math import comb, factorial

from .. import names, serialize
from ..exact.cyclo import Cyc
from . import dcontinuous as DC
from . import lc_field as LF
from . import level_couplings as LC

KINDS = LC.KINDS
VECTORS = LC.VECTORS
PAIRS = LC.PAIRS
LMAX = LC.LMAX              # coupling tensors and counts of a member, l <= 4
LCHECK = LC.LCHECK          # a member's series against its counts to l = 12 (one vector: n = 8)
NCHECK = LC.NCHECK
BIDEG = LC.BIDEG
FIRST_MAX = LC.FIRST_MAX
DIR = LC.DIR
# the members whose fields and tensors the record holds: the axial index up to 4, J up to 4 (magnetic) and 7/2
# (magnetic-double) in the spherical groups
CAP_AXIAL = Fr(4)
CAP_SPHERICAL = {"magnetic": Fr(4), "magnetic-double": Fr(7, 2)}
# the rules are found on, and tested against, the Haar counts of every index up to RULE_INDEX above the least and
# every rank up to RULE_RANK
RULE_INDEX = 12
RULE_RANK = 16
# the field of the tensors: the rotation by 2 pi / CIRCLE about z (a test element), sqrt 2 (the rotation about y of a
# spherical group) and i
CIRCLE = 16
FIELD = 4 * CIRCLE // 2


def tag(catalogue):
    return LC.tag(catalogue)


def frac_text(q):
    """An index as an exact rational string: "3/2", "2", "0"."""
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else "%d/%d" % (q.numerator, q.denominator)


# ---------------------------------------------------------------- Laurent polynomials in e^(i x), integer coefficients
def lp(p):
    """{h: int} of a Laurent polynomial of continuous.py / dcontinuous.py ({h: Cyc})."""
    out = {}
    for h, v in p.items():
        v = v.minimal() if hasattr(v, "minimal") else v
        if not v.is_rational() or v.as_fraction().denominator != 1:
            raise AssertionError("a character that is not integral: %r" % (v,))
        k = int(v.as_fraction())
        if k:
            out[int(h)] = k
    return out


def lp_mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            out[a + b] = out.get(a + b, 0) + x * y
    return {h: v for h, v in out.items() if v}


def lp_add(*ps):
    out = {}
    for p in ps:
        for h, v in p.items():
            out[h] = out.get(h, 0) + v
    return {h: v for h, v in out.items() if v}


def lp_scale(p, s):
    return {h: v * s for h, v in p.items() if v * s}


def lp_conj(p):
    return {-h: v for h, v in p.items()}


def lp_double(p):
    """p(2x)."""
    return {2 * h: v for h, v in p.items()}


def lp_shift(p):
    """p(x + pi)."""
    return {h: (v if h % 2 == 0 else -v) for h, v in p.items()}


def lp_zero(p):
    """The value at x = 0."""
    return sum(p.values())


def chi_l(l):
    """The character of D^(l) at the rotation by 2x: sum_{|k| <= l} e^(2 i k x)."""
    return {2 * k: 1 for k in range(-l, l + 1)}


def chi_spin(twoj):
    """The character of D^(j) at the element R~(2x): sum_m e^(2 i m x), m = j, ..., -j."""
    return {twoj - 2 * i: 1 for i in range(twoj + 1)}


def h_seq(sig, n, arc):
    """h_k (k = 0..n) of the eigenvalues sig {1, e^(2ix), e^(-2ix)} (an arc) or sig {1, -1, -1} (an atom, the rotation
    by pi), as Laurent polynomials."""
    if arc:
        ev = [{0: sig}, {2: sig}, {-2: sig}]
    else:
        ev = [{0: sig}, {0: -sig}, {0: -sig}]
    e1 = lp_add(*ev)
    e2 = lp_add(lp_mul(ev[0], ev[1]), lp_mul(ev[0], ev[2]), lp_mul(ev[1], ev[2]))
    e3 = lp_mul(lp_mul(ev[0], ev[1]), ev[2])
    h = [{0: 1}]
    for k in range(1, n + 1):
        v = lp_mul(e1, h[k - 1])
        if k >= 2:
            v = lp_add(v, lp_scale(lp_mul(e2, h[k - 2]), -1))
        if k >= 3:
            v = lp_add(v, lp_mul(e3, h[k - 3]))
        h.append(v)
    return h


# ---------------------------------------------------------------- the model of a continuous record
class Model:
    """A continuous record of magnetic or magnetic-double read through its preimage 2M: the unitary half 2H and the
    antiunitary elements (x, 1), x in 2G (outside 2H in magnetic type III), each component with its Haar mass, its
    sign epsilon (proper or improper), whether it is an arc, and the group's families of corepresentations (the
    record's) and vector corepresentations (volume III's)."""

    def __init__(self, catalogue, stem, rec):
        self.catalogue, self.stem, self.rec = catalogue, stem, rec
        self.double = catalogue == "magnetic-double"
        self.m = stem[1:] if self.double else stem
        g, h = self.m.split("-", 1)
        self.grey = h == "1p"
        self.G = DC.dpoint(names.preimage_stem(g))
        self.H = self.G if self.grey else DC.dpoint(names.preimage_stem(h))
        self.spherical = self.G.spherical
        self.inside = list(self.H.components)
        self.anti = list(self.G.components) if self.grey else [c for c in self.G.components if c not in self.inside]
        self.a = None if self.grey else self.anti[0]
        if not self.grey and rec["representative"]["component"] != self.a:
            raise AssertionError("%s: the representative" % stem)
        if rec["group"]["magnetic_type"] != ("II" if self.grey else "III"):
            raise AssertionError("%s: the magnetic type" % stem)
        self.coreps = rec["corepresentations"]
        self.vcoreps = LC.resolve(rec["vector_corepresentations"]) if self.double else rec["corepresentations"]
        # the components of the preimage: (component, t, Haar mass, the point group of the component)
        half = Fr(1, 2)
        self.parts = [(c, 0, self.H.mass[c] * half, self.H) for c in self.inside]
        self.parts += [(c, 1, self.G.mass[c] * (half if self.grey else 1), self.G) for c in self.anti]
        if sum(x[2] for x in self.parts) != 1:
            raise AssertionError("%s: the masses" % stem)
        for c in self.anti:
            sq = self.G.component[c]["square"]
            if sq != ({"component": "Cphi", "t_multiplier": 2} if self.G.arc(c) else
                      {"component": "Cphi", "turn": [1, 1]}):
                raise AssertionError("%s: the square of %s" % (stem, c))
        self.F = LF.Field(FIELD)

    # -- the families
    def entry(self, f):
        return next(e for e in self.coreps if e["family"] == f)

    def constituents(self, f):
        e = self.entry(f)
        return [f, e["partner"]] if e["case"] == "c" else [f]

    def indexed(self, f):
        return self.H.indexed(f)

    def least(self, f):
        return self.H.least(f)

    def symbol(self, f):
        return self.H.symbol(f)

    def dim(self, f, n):
        return sum(self.H.dim(x, n) for x in self.constituents(f))

    def indices(self, f, top):
        return self.H.indices(f, top)

    def epsilon(self, P, c):
        return 1 if P.component[c]["coset"] == "proper" else -1

    # -- characters (Laurent polynomials in e^(ix) on each component of the preimage)
    def chi_member(self, f, n):
        """{component of 2H: chi} of the corepresentation of the family f at the index n."""
        out = {}
        for c in self.inside:
            out[c] = lp_add(*[lp(self.H.chi(x, n)[c]) for x in self.constituents(f)])
        return out

    def chi_spin(self, twoj):
        """{component of 2H: chi} of the restriction of D^(j,+)."""
        out = {}
        for c in self.inside:
            if self.H.arc(c):
                out[c] = chi_spin(twoj)
            else:
                # the rotation by pi of an atom: e^(i m pi) summed
                out[c] = {0: ((-1) ** (twoj // 2)) if twoj % 2 == 0 else 0}
                out[c] = {k: v for k, v in out[c].items() if v}
        return out

    def herm(self, chi):
        """{(component, t): the character of the Hermitian operators}: |chi|^2 on the unitary components and chi(E-bar
        x^2) on the antiunitary ones (an arc's square in Cphi at twice the angle, an atom's square E-bar)."""
        out = {}
        for c in self.inside:
            out[(c, 0)] = lp_mul(chi[c], lp_conj(chi[c]))
        p = chi["Cphi"]
        for c in self.anti:
            out[(c, 1)] = lp_double(lp_shift(p)) if self.G.arc(c) else {0: lp_zero(p)}
        return out

    def quantity(self, kind, l):
        """{(component, t): the character of a quantity of the kind and rank l}: tau^t p^[epsilon = -1] chi_l."""
        tau = LC.kind_tau(kind)
        p = LC.kind_parity(kind, l)
        out = {}
        for c, t, _, P in self.parts:
            s = (tau if t else 1) * (p if self.epsilon(P, c) == -1 else 1)
            out[(c, t)] = lp_scale(chi_l(l) if P.arc(c) else {0: (-1) ** l}, s)
        return out

    def integral(self, x):
        """The Haar integral over the preimage of {(component, t): Laurent polynomial}."""
        total = Fr(0)
        for c, t, mass, P in self.parts:
            p = x.get((c, t), {})
            if P.arc(c):
                v = Fr(p.get(0, 0))
                if P.spherical:
                    v -= Fr(p.get(2, 0) + p.get(-2, 0), 2)
            else:
                v = Fr(lp_zero(p))
            total += mass * v
        return total

    def count(self, herm, kind, l):
        q = self.quantity(kind, l)
        v = self.integral({k: lp_mul(herm[k], q[k]) for k in herm})
        if v.denominator != 1 or v < 0:
            raise AssertionError("%s: a count %s" % (self.stem, v))
        return int(v)

    def counts(self, herm, kind, top):
        return [self.count(herm, kind, l) for l in range(top + 1)]

    def vector_counts(self, herm, X, top):
        """sum_n dim (Herm (x) S^n(X))^M t^n, n = 0..top."""
        acc = [Fr(0)] * (top + 1)
        for c, t, mass, P in self.parts:
            eps = self.epsilon(P, c)
            sig = LC.vec_sigma(X, eps, -1 if t else 1)
            hs = h_seq(sig, top, P.arc(c))
            for n in range(top + 1):
                acc[n] += mass * self._value(P, c, lp_mul(herm[(c, t)], hs[n]))
        return [self._int(v) for v in acc]

    def bivariate(self, herm, X, Y, deg):
        acc = {}
        for c, t, mass, P in self.parts:
            eps = self.epsilon(P, c)
            th = -1 if t else 1
            hX = h_seq(LC.vec_sigma(X, eps, th), deg, P.arc(c))
            hY = h_seq(LC.vec_sigma(Y, eps, th), deg, P.arc(c))
            for a in range(1, deg + 1):
                for b in range(1, deg + 1 - a):
                    v = self._value(P, c, lp_mul(herm[(c, t)], lp_mul(hX[a], hY[b])))
                    acc[(a, b)] = acc.get((a, b), Fr(0)) + mass * v
        return {"%d,%d" % k: self._int(v) for k, v in sorted(acc.items())}

    @staticmethod
    def _value(P, c, p):
        if P.arc(c):
            v = Fr(p.get(0, 0))
            if P.spherical:
                v -= Fr(p.get(2, 0) + p.get(-2, 0), 2)
            return v
        return Fr(lp_zero(p))

    def _int(self, v):
        if v.denominator != 1 or v < 0:
            raise AssertionError("%s: a count %s" % (self.stem, v))
        return int(v)

    def identity(self):
        """The character of the operators of a level of dimension 1 with the trivial character: the multipoles."""
        return {(c, t): {0: 1} for c, t, _, _ in self.parts}


# ---------------------------------------------------------------- the rules for every index
def symbols(model):
    """(index symbol, rank symbol) of a record's rules: the families' index (n in an axial group, J or j in a spherical
    one) and the rank, J in an axial group and K in a spherical one, whose operators on D^(J) are the D^(K) (sections
    37.4 and 49.4)."""
    idx = sorted({model.symbol(e["family"]) for e in model.coreps if model.indexed(e["family"])})
    if len(idx) > 1:
        raise AssertionError("%s: the index symbols %s" % (model.stem, idx))
    i = idx[0] if idx else None
    return i, ("K" if model.spherical else "J")


def atoms(model):
    """{name: test(n, l)} of the conditions of the rules (the grammar of section 37.8): the rank's parity and its
    bound by twice the index, strict below in an axial group (the weights 2n of the operators) and up to
    twice the index in a spherical one (the ranks K <= 2J of the operators)."""
    i, r = symbols(model)
    out = [("%s even" % r, lambda n, l: l % 2 == 0), ("%s odd" % r, lambda n, l: l % 2 == 1)]
    if i is not None:
        if model.spherical:
            out += [("%s <= 2%s" % (r, i), lambda n, l: l <= 2 * n), ("%s > 2%s" % (r, i), lambda n, l: l > 2 * n)]
        else:
            out += [("%s < 2%s" % (r, i), lambda n, l: l < 2 * n), ("%s >= 2%s" % (r, i), lambda n, l: l >= 2 * n)]
    return out


def grammar(model):
    return ["always"] + [a for a, _ in atoms(model)]


def fit_rule(model, table, indexed):
    """The pieces [(condition, count)] of a rule that the counts table {(n, l): count} obeys: the coarsest of the
    partitions always, by parity, by the bound, by both (cells of equal count merged), each cell of one count."""
    at = atoms(model)
    parity, bound = at[:2], at[2:]
    cands = [[("always", lambda n, l: True)], parity]
    if indexed:
        cands.append(bound)
        both = [("%s, %s" % (a, b), (lambda fa, fb: lambda n, l: fa(n, l) and fb(n, l))(fa, fb))
                for a, fa in parity for b, fb in bound]
        cands.append(both)
    for cells in cands:
        values = []
        ok = True
        for name, test in cells:
            seen = {v for (n, l), v in table.items() if test(n, l)}
            if len(seen) > 1:
                ok = False
                break
            values.append(seen.pop() if seen else None)
        if not ok:
            continue
        pieces = [(name, v) for (name, _), v in zip(cells, values) if v is not None]
        if len(cells) == 4:
            pieces = merge(pieces, [a for a, _ in parity], [b for b, _ in bound])
        return pieces
    raise AssertionError("%s: a rule outside the grammar" % model.stem)


def merge(pieces, pa, pb):
    """Cells of the partition by parity and bound with equal counts merged: two of one parity into the parity, else
    two of one bound into the bound."""
    d = dict(pieces)
    for a in pa:
        cells = ["%s, %s" % (a, b) for b in pb]
        if all(c in d for c in cells) and len({d[c] for c in cells}) == 1:
            v = d[cells[0]]
            pieces = [(n, x) for n, x in pieces if n not in cells]
            pieces.insert(pa.index(a) if pa.index(a) < len(pieces) else len(pieces), (a, v))
            d = dict(pieces)
    if len(pieces) == 4:
        for b in pb:
            cells = ["%s, %s" % (a, b) for a in pa]
            if all(c in d for c in cells) and len({d[c] for c in cells}) == 1:
                v = d[cells[0]]
                pieces = [(n, x) for n, x in pieces if n not in cells] + [(b, v)]
                d = dict(pieces)
    order = {n: k for k, n in enumerate(pa + pb + ["%s, %s" % (a, b) for a in pa for b in pb])}
    return sorted(pieces, key=lambda x: (min(order.get(p, 99) for p in [x[0]] + x[0].split(", ")),
                                         order.get(x[0], 99)))


def rule_value(model, pieces, n, l):
    """The count that a rule gives at the index n and rank l."""
    tests = dict(atoms(model))
    tests["always"] = lambda n, l: True
    hits = [v for cond, v in pieces if all(tests[a](n, l) for a in cond.split(", "))]
    if len(hits) != 1:
        raise AssertionError("%s: a rule that does not give one count at (%s, %d)" % (model.stem, n, l))
    return hits[0]


def family_rules(model, f):
    """{kind: pieces} of the family f, found on and tested against the Haar counts of every index up to RULE_INDEX
    above its least and every rank up to RULE_RANK."""
    indexed = model.indexed(f)
    lo = model.least(f)
    ns = model.indices(f, lo + RULE_INDEX) if indexed else [Fr(0)]
    tables = {k: {} for k in KINDS}
    for n in ns:
        h = model.herm(model.chi_member(f, n))
        for kind in KINDS:
            for l, v in enumerate(model.counts(h, kind, RULE_RANK)):
                tables[kind][(n, l)] = v
    out = {}
    for kind in KINDS:
        pieces = fit_rule(model, tables[kind], indexed)
        for (n, l), v in tables[kind].items():
            if rule_value(model, pieces, n, l) != v:
                raise AssertionError("%s: the rule of %s %s at (%s, %d)" % (model.stem, f, kind, n, l))
        out[kind] = [{"condition": c, "count": v} for c, v in pieces]
    return out


# ---------------------------------------------------------------- exact elements and levels
def exact_su2(F, text, z):
    """An entry of a class space's SU(2) matrix, pre exp(k i x), at e^(ix) = z (an element of F)."""
    if text.strip() == "0":
        return F.zero
    pre, k = DC.su2_parts(text)
    s = {1: F.one, -1: -F.one, 1j: F.i, -1j: -F.i}[pre]
    return s * (z if k == 1 else z.conjugate())


def exact_cyc(F, v):
    return F.from_cyc(v.minimal() if hasattr(v, "minimal") else v)


def zpow(z, k):
    F = z.F
    out = F.one
    base = z if k >= 0 else z.conjugate()
    for _ in range(abs(k)):
        out = out * base
    return out


class Elements:
    """The test elements of a model: the rotation by 2 pi / CIRCLE about z, the element at angle 0 of every other
    component of 2H, a rotation by pi/2 about y in a spherical group, and the representative a (Theta in magnetic
    type II), each as (key, component, x, U (SU(2), the transpose of the class space's matrix), epsilon, t)."""

    def __init__(self, model):
        F = model.F
        self.model = model
        self.z = F.zeta(2 * CIRCLE)                 # e^(ix) at x = pi / CIRCLE
        out = []
        P = model.H
        out.append(("circle", "Cphi", "circle", self.su2(P, "Cphi", self.z), 1, 0))
        for c in model.inside:
            if c != "Cphi":
                out.append((c, c, "zero", self.su2(P, c, F.one), model.epsilon(P, c), 0))
        if model.spherical:
            s2 = (F.zeta(8) + F.zeta(8, 7)) * Fr(1, 2)          # 1/sqrt 2
            out.append(("rot_y", None, None, [[s2, -s2], [s2, s2]], 1, 0))
        if model.grey:
            out.append(("a", None, None, [[F.one, F.zero], [F.zero, F.one]], 1, 1))
        else:
            G = model.G
            out.append(("a", model.a, "zero", self.su2(G, model.a, F.one), model.epsilon(G, model.a), 1))
        self.items = out
        self.keys = [x[0] for x in out]
        self.by = {x[0]: x for x in out}

    @staticmethod
    def su2(P, c, z):
        F = z.F
        m = [[exact_su2(F, e, z) for e in row] for row in P.component[c]["matrix"]]
        return LF.transpose(m)


def n_matrix(F, N, d, twoj=None):
    """N of a corepresentation entry of the records: diagonal or anti-diagonal entries, or on the kets of D^(J) the
    formulas (-1)^m, (-1)^(J-m), (-1)^(j+m) in the row of m and the column of -m."""
    out = LF.zeros(F, d, d)
    vals = N.get("diag", N.get("antidiag"))
    if isinstance(vals, str):
        tj = twoj
        for i in range(d):
            twom = tj - 2 * i
            if vals.startswith("(-1)^m,"):
                e = twom // 2
            elif vals.startswith("(-1)^(J-m),"):
                e = (tj - twom) // 2
            elif vals.startswith("(-1)^(j+m),"):
                e = (tj + twom) // 2
            else:
                raise AssertionError("an N %r" % vals)
            out[i][d - 1 - i] = F.int((-1) ** (e % 2))
        return out
    table = {"1": F.one, "-1": -F.one, "i": F.i, "-i": -F.i}
    for i, v in enumerate(vals):
        out[i][i if N["form"] == "diagonal" else d - 1 - i] = table[v]
    return out


class CLevel:
    """A level of a continuous record: T(g) on the test elements (T(h) = M(h)^dagger for a unitary h, U_a for the
    representative, e-coordinates), the weights w of its partners (T of the rotation by theta about z is
    diag(e^(-i w theta))), and the information of level_couplings.py's routes."""

    def __init__(self, model, name, T, weights, chi, **info):
        self.G = model                                  # level_couplings.tensor_json reads G.F
        self.model, self.name, self.T, self.weights, self.chi = model, name, T, weights, chi
        self.info = info
        self.dim = len(weights)

    def kramers(self):
        """Whether an antiunitary element squares to -1 on the space: some rotation about z, or E-bar, acts as -1
        and an antiunitary arc squares onto the circle; an atom's antiunitary elements square to E."""
        m = self.model
        if not any(m.G.arc(c) for c in m.anti):
            return False
        ws = self.weights
        # theta with w theta = pi mod 2 pi for every weight: theta = pi / w0 for the least |w| when every w is an odd
        # multiple of it
        if any(w == 0 for w in ws):
            return False
        w0 = min(abs(w) for w in ws)
        return all((w / w0).denominator == 1 and int(w / w0) % 2 == 1 for w in ws)


def member_level(model, E, f, n):
    """The level of the family f at the index n."""
    F = model.F
    H = model.H
    entry = model.entry(f)
    case = entry["case"]
    cons = model.constituents(f)
    spherical = model.spherical
    T = {}
    if spherical:
        twoj = int(2 * Fr(n))
        d = twoj + 1
        par = -1 if f.endswith("u") else 1
        for key, c, x, U, eps, t in E.items:
            if t:
                continue
            W = LC.mono_action(F, U, twoj)
            T[key] = LF.scale(W, par) if eps == -1 else W
        Ua = LF.conj(n_matrix(F, entry["N"], d, twoj))
        T["a"] = Ua
        weights = [Fr(twoj - 2 * i, 2) for i in range(d)]
        chi = model.chi_member(f, n)
        return CLevel(model, f, T, weights, chi, kind="restricted", twoJ=twoj, family=f, index=Fr(n), case=case,
                      member=True)
    mons = {x: H.monomials(x, n) for x in cons}

    def matrix(x, c, at):
        cols = mons[x][c]
        dd = len(cols)
        Mx = LF.zeros(F, dd, dd)
        for col, (row, s, k) in enumerate(cols):
            val = exact_cyc(F, s)
            if at == "circle":
                val = val * zpow(E.z, int(k))
            elif at == "pi":
                val = val * F.int((-1) ** (int(k) % 2))
            Mx[row][col] = val
        return Mx
    for key, c, x, U, eps, t in E.items:
        if t:
            continue
        blocks = [matrix(cons[0], c, x)]
        if case == "c":
            if not (model.grey or model.a == "iCphi"):
                raise AssertionError("%s: a pair whose representative does not commute" % model.stem)
            blocks.append(LF.conj(blocks[0]))
        Mh = blocks[0] if len(blocks) == 1 else LF.block_diag(*blocks)
        T[key] = LF.dagger(Mh)
    d = len(T["circle"])
    if case == "a":
        T["a"] = LF.conj(n_matrix(F, entry["N"], d))
    else:
        # U_a = ((0, D(a^2)^dagger), (1, 0)), a^2 = E-bar (the representative Theta or i~ Theta)
        Da2 = matrix(cons[0], "Cphi", "pi")
        dl = len(Da2)
        Ua = LF.zeros(F, 2 * dl, 2 * dl)
        Dd = LF.dagger(Da2)
        for r in range(dl):
            for cc in range(dl):
                Ua[r][dl + cc] = Dd[r][cc]
            Ua[dl + r][r] = F.one
        T["a"] = Ua
    # the weights from the rotation about z: M = diag(s e^(i k x)) on Cphi, T = M^dagger = diag(e^(-i (k/2) theta)),
    # theta = 2x, so the weight k/2, and -k/2 on the conjugate block of a pair
    weights, coeffs = [], []
    for blk in ([1, -1] if case == "c" else [1]):
        diag = {row: (Fr(int(k), 2), exact_cyc(F, sv)) for row, sv, k in mons[cons[0]]["Cphi"]}
        for row in range(len(diag)):
            w, sv = diag[row]
            weights.append(w * blk)
            coeffs.append(sv if blk == 1 else sv.conjugate())
    for i, w in enumerate(weights):
        row = T["circle"][i]
        if any(not row[j].is_zero() for j in range(d) if j != i) or \
                row[i] * zpow(E.z, int(2 * w)) != coeffs[i].conjugate():
            raise AssertionError("%s: the rotation about z on %s" % (model.stem, f))
    chi = model.chi_member(f, n)
    return CLevel(model, f, T, weights, chi, kind="corep", irrep=(f, Fr(n)), family=f, index=Fr(n), case=case,
                  partner=entry.get("partner"), member=True)


def spin_level(model, E, twoj):
    """The restriction D(j) of the parent's D^(j,+) (an axial group): T(h) = D^(j)(U_h) in e-coordinates, U_a =
    U_Theta conj(D^(j)(U of the representative)) with time reversal on the kets as magnetic/CONVENTIONS.md section
    31.1 or magnetic-double/CONVENTIONS.md section 41.1."""
    F = model.F
    n = twoj
    Th = LF.zeros(F, n + 1, n + 1)
    for col in range(n + 1):
        twom = n - 2 * col
        s = (-1) ** ((n - twom) // 2) if twoj % 2 else (-1) ** (twom // 2)
        Th[n - col][col] = F.int(s)
    T = {}
    for key, c, x, U, eps, t in E.items:
        W = LC.mono_action(F, U, twoj)
        T[key] = W if not t else LF.mat_mul(Th, LF.conj(W))
    weights = [Fr(twoj - 2 * i, 2) for i in range(n + 1)]
    name = "D(%d/2)" % twoj if twoj % 2 else "D(%d)" % (twoj // 2)
    return CLevel(model, name, T, weights, model.chi_spin(twoj), kind="restricted", twoJ=twoj, member=False)


def apply(model, E, lv, kind, l, key, ct):
    """The test element `key` on a sparse coupling tensor {(mu, nu, mi): e} (level_couplings.Action)."""
    F = model.F
    _, c, x, U, eps, t = E.by[key]
    n = 2 * l + 1
    W = lv.T[key]
    Wc = LF.conj(W)
    D = LC.mono_action(F, U, 2 * l)
    par = LC.kind_parity(kind, l) if eps == -1 else 1
    d = lv.dim
    out = {}
    if t == 0:
        for (mu, nu, mi), v in ct.items():
            for a in range(d):
                wa = W[a][mu]
                if wa.is_zero():
                    continue
                va = v * wa
                for b in range(d):
                    wb = Wc[b][nu]
                    if wb.is_zero():
                        continue
                    vab = va * wb
                    for mp in range(n):
                        dm = D[mp][mi]
                        if not dm.is_zero():
                            k = (a, b, mp)
                            out[k] = out.get(k, F.zero) + vab * dm
        if par != 1:
            out = {k: -v for k, v in out.items()}
        return {k: v for k, v in out.items() if not v.is_zero()}
    tp = LC.kind_tau(kind) * par
    for (mu, nu, mi), v in ct.items():
        vc = v.conjugate()
        for a in range(d):
            wa = W[a][mu]
            if wa.is_zero():
                continue
            va = vc * wa
            for b in range(d):
                wb = Wc[b][nu]
                if wb.is_zero():
                    continue
                vab = va * wb
                for mp in range(n):
                    dm = D[n - 1 - mp][mi]
                    if not dm.is_zero():
                        s = (-1) ** ((l - mp) % 2) * tp
                        k = (a, b, mp)
                        w = vab * dm.conjugate()
                        out[k] = out.get(k, F.zero) + (w if s == 1 else -w)
    return {k: v for k, v in out.items() if not v.is_zero()}


def zero_weight_keys(lv, l):
    """The keys (mu, nu, mi) of total weight 0: m = w_nu - w_mu, |m| <= l (mi = l - m)."""
    out = []
    for i in range(lv.dim):
        for j in range(lv.dim):
            m = lv.weights[j] - lv.weights[i]
            if m.denominator == 1 and abs(m) <= l:
                out.append((i, j, l - int(m)))
    return out


# ---------------------------------------------------------------- volume I's blocks of a continuous group
def gid(f, k=None):
    """The id of a member of a vector family in the routes: the family, or the family at its index."""
    return f if k is None else "%s@%s" % (f, frac_text(k))


def delta_of(fam):
    """The z-parity exponent delta of a family of dimension 2 (rotation/CONVENTIONS.md section 9), as a function of
    the index, from its basis: "a = 0", "a = n mod 2", "a = n+1 mod 2"."""
    basis = fam["matrices"]["basis"]
    if "a = 0" in basis:
        return lambda n: 0
    if "a = n mod 2" in basis:
        return lambda n: n % 2
    if "a = n+1 mod 2" in basis:
        return lambda n: (n + 1) % 2
    raise AssertionError("a z-parity %r" % basis)


def axial_blocks(model, J, eta):
    """The blocks of volume I at J and eta (rotation/CONVENTIONS.md section 14.1, rules 1 to 6) of the image G of an
    axial group: dicts (irrep (gid), kappa, E (rows m = J..-J, columns the partners, e-coordinates), tot)."""
    F = model.F
    rot = model.G.rot
    g = rot.stem
    fam = rot.family
    out = []

    def col(m, e):
        v = [F.zero] * (2 * J + 1)
        v[J - m] = e
        return v

    def block(gidv, cols):
        E_ = [[cols[mu][i] for mu in range(len(cols))] for i in range(2 * J + 1)]
        tot = LC.LF_sum(F, [(E_[i][0] * E_[i][0].conjugate()) * LC.F_(2 * J, i) for i in range(2 * J + 1)])
        return dict(irrep=gidv, kappa=1, E=E_, tot=tot, flipped=False, phase=F.one)
    gu = "g" if eta == 1 else "u"
    # m = 0
    if g == "Cinf":
        a0 = "A"
    elif g == "Cinfh":
        a0 = "A" + gu
    elif g == "Cinfv":
        a0 = "A1" if eta * (-1) ** J == 1 else "A2"
    elif g == "Dinf":
        a0 = "A1" if (-1) ** J == 1 else "A2"
    elif g == "Dinfh":
        a0 = ("A1" if (-1) ** J == 1 else "A2") + gu
    else:
        raise AssertionError("an axial group %s" % g)
    out.append(block(gid(a0), [col(0, F.one)]))
    for m in range(1, J + 1):
        if g in ("Cinf", "Cinfh"):
            sfx = "" if g == "Cinf" else gu
            out.append(block(gid("1E" + sfx, m), [col(m, F.one)]))
            out.append(block(gid("2E" + sfx, m), [col(-m, F.int((-1) ** m))]))
            continue
        f = "E" + ("" if g != "Dinfh" else gu)
        mv1 = -m
        if g == "Cinfv":
            c = eta * (-1) ** ((J + mv1) % 2)
        else:
            c = (-1) ** ((J + delta_of(fam[f])(m)) % 2)
        ph = F.i if c == -((-1) ** (mv1 % 2)) else F.one
        out.append(block(gid(f, m), [col(mv1, ph), col(-mv1, ph * c)]))
    return out


def spherical_blocks(model, J, eta):
    F = model.F
    d = 2 * J + 1
    E_ = LF.identity(F, d)
    f = "D" if model.G.rot.stem == "SO3" else ("Dg" if eta == 1 else "Du")
    tot = LC.F_(2 * J, 0)
    return [dict(irrep=gid(f, J), kappa=1, E=E_, tot=F.int(tot), flipped=False, phase=F.one)]


class Routes:
    """The group as level_couplings.py's routes 'copies' and 'multipoles' read it, for one record: the field, the
    blocks of volume I at (J, p), the vector corepresentations of M (a family at an index by gid) with their cases and
    N, the copies of the record's Clebsch-Gordan family laws in the square of a level, and the key of the
    representative Theta in the levels' T."""

    def __init__(self, model):
        self.model = model
        self.F = model.F
        self.stem = model.stem
        self.a = "a"
        self._blocks = {}
        rot = model.G.rot
        self.order = []
        self.case = {}
        self.N = {}
        top = int(2 * (CAP_SPHERICAL[model.catalogue] if model.spherical else CAP_AXIAL)) + LMAX + 2
        for e in model.vcoreps:
            f = e["family"]
            if rot.indexed(f):
                ks = range(rot.least(f), top + 1)
                ids = [gid(f, k) for k in ks]
            else:
                ids = [gid(f)]
            for x in ids:
                self.order.append(x)
                self.case[x] = e["case"]
                self.N[x] = e.get("N")
        self.check_blocks()

    def vector_corep_order(self):
        return self.order

    def vector_case(self, g):
        return self.case.get(g, "a")

    def N_vector(self, g):
        if self.case.get(g) == "c" or g not in self.case:
            return None
        F = self.F
        k = g.partition("@")[2]
        f = g.partition("@")[0]
        d = self.model.G.rot.dim(f, int(k) if k else 0) if not self.model.spherical else 2 * int(k) + 1
        return n_matrix(F, self.N[g], d, 2 * int(k) if self.model.spherical else None)

    def blocks(self, J, p):
        key = (J, p)
        if key not in self._blocks:
            self._blocks[key] = (spherical_blocks if self.model.spherical else axial_blocks)(self.model, J, p)
        return self._blocks[key]

    def check_blocks(self):
        """The blocks at eta = (-1)^J against volume I's enumerated blocks (J <= LMAX), and every block adapted to
        time reversal with the N of its corepresentation (rotation/CONVENTIONS.md section 14)."""
        F = self.F
        rot = self.model.G.rot
        inst = {}
        for f in rot.ids:
            for x in rot.family[f].get("instances", []):
                inst[x["label"]] = gid(f, x["index"]) if rot.indexed(f) else gid(f)
        for J in range(LMAX + 1):
            mine = self.blocks(J, (-1) ** J)
            theirs = [b for b in rot.rec["subduction_basis"]["enumerated"]["blocks"] if b["J"] == J]
            got = {}
            for b in theirs:
                lab = inst.get(b["irrep"])
                if lab is None:
                    raise AssertionError("%s: a block of %s" % (self.stem, b["irrep"]))
                Em = LF.zeros(F, 2 * J + 1, b["dim"])
                for v in b["vectors"]:
                    for c in v["components"]:
                        Em[J - c["m"]][v["mu"] - 1] = F.exact(c["e"])
                got[lab] = Em
            for b in mine:
                if b["irrep"] not in got or not LF.mat_equal(got[b["irrep"]], b["E"]):
                    raise AssertionError("%s: the block of %s at J = %d is not volume I's" % (self.stem, b["irrep"],
                                                                                            J))
            if len(got) != len(mine):
                raise AssertionError("%s: the blocks at J = %d" % (self.stem, J))
        for J in range(LMAX + 1):
            for p in (1, -1):
                for b in self.blocks(J, p):
                    N = self.N_vector(b["irrep"])
                    if N is None:
                        continue
                    d = len(b["E"][0])
                    for mu in range(d):
                        th = LC.theta_col(b["E"], mu, J)
                        rhs = [LC.LF_sum(F, [b["E"][i][nu] * N[nu][mu] for nu in range(d)])
                               for i in range(2 * J + 1)]
                        if th != rhs:
                            raise AssertionError("%s: the block of %s at (%d, %d) is not adapted to time reversal" % (
                                self.stem, b["irrep"], J, p))

    def product_copies(self, lam, d, n=None):
        """The copies of the vector corepresentations in D x D, D the member of the family lam at the index n, from
        the record's family law: dicts (irrep, kappa, separation, E (d^2 rows, Kronecker order), exchange)."""
        F = self.F
        if isinstance(lam, tuple):
            lam, n = lam
        cg = self.model.rec["clebsch_gordan"]
        prods = [p for p in cg["products"] if p["a"]["corepresentation"] == lam and
                 p["b"]["corepresentation"] == lam and holds(p["condition"], n, n)]
        if len(prods) != 1:
            raise AssertionError("%s: the product %s x %s at %s" % (self.stem, lam, lam, n))
        out = []
        for cp in prods[0]["couplings"]:
            c = cp["c"]
            k = index_value(c.get("index"), n)
            g_ = gid(c["corepresentation"], k)
            dg = self.model.G.rot.dim(c["corepresentation"], int(k) if k is not None else 0)
            if self.vector_case(g_) == "c":
                dg = 1
            Emat = LF.zeros(F, d * d, dg)
            for part in cp["partners"]:
                mu = part["mu"] - 1
                if mu >= dg:
                    continue
                for t in part["terms"]:
                    Emat[(t["i"] - 1) * d + (t["k"] - 1)][mu] = F.exact(t["e"])
            sym = all(Emat[i * d + k_][c_] == Emat[k_ * d + i][c_] for c_ in range(dg) for i in range(d)
                      for k_ in range(d))
            anti = all(Emat[i * d + k_][c_] == -Emat[k_ * d + i][c_] for c_ in range(dg) for i in range(d)
                       for k_ in range(d))
            if sym == anti:
                raise AssertionError("%s: a copy neither symmetric nor antisymmetric" % self.stem)
            out.append(dict(irrep=g_, kappa=cp["kappa"], separation=cp["separation"], E=Emat,
                            exchange=1 if sym else -1))
        return out


def holds(cond, m, n):
    """A condition of a family law (section 37.7) at the indices m and n."""
    m, n = Fr(m), Fr(n)
    for part in cond.split(", "):
        part = part.strip()
        ok = {"always": True, "m == n": m == n, "m != n": m != n, "m > n": m > n, "m < n": m < n,
              "m even": m.denominator == 1 and m % 2 == 0, "m odd": m.denominator == 1 and m % 2 == 1,
              "m+n even": (m + n).denominator == 1 and (m + n) % 2 == 0,
              "m+n odd": (m + n).denominator == 1 and (m + n) % 2 == 1}.get(part)
        if ok is None:
            raise AssertionError("a condition %r" % cond)
        if not ok:
            return False
    return True


def index_value(expr, n, m=None):
    """An index expression of a family law at the indices m = n."""
    if expr is None:
        return None
    m = n if m is None else m
    n = Fr(n)
    m = Fr(m)
    table = {"m": m, "n": n, "m+n": m + n, "m-n": m - n, "n-m": n - m, "|m-n|": abs(m - n), "2n": 2 * n}
    if expr not in table:
        raise AssertionError("an index %r" % expr)
    return table[expr]


# ---------------------------------------------------------------- the couplings
def coords_of(keys, l):
    """The real coordinates over the keys of total weight 0, in key order (level_couplings.real_coords): (key, part)
    for each key whose conjugate key is not earlier, part "e" (a self-conjugate key) or "re" and "im"."""
    n = 2 * l + 1
    out = []
    for k in sorted(keys):
        i, j, mi = k
        k2 = (j, i, n - 1 - mi)
        if k2 < k:
            continue
        if k2 == k:
            out.append((k, "e"))
        else:
            out += [(k, "re"), (k, "im")]
    return out


def to_coords(F, ct, coords):
    out = []
    for k, part in coords:
        x = ct.get(k, F.zero)
        out.append(x.imag() if part == "im" else x.real())
    return out


def from_coords_c(F, v, coords, l):
    n = 2 * l + 1
    ct = {}
    pos = 0
    while pos < len(coords):
        k, part = coords[pos]
        i, j, mi = k
        if part == "e":
            if not v[pos].is_zero():
                ct[k] = v[pos]
            pos += 1
            continue
        x = v[pos] + v[pos + 1] * F.i
        pos += 2
        if not x.is_zero():
            s = (-1) ** ((l - mi) % 2)
            ct[k] = x
            ct[(j, i, n - 1 - mi)] = x.conjugate() * s
    return ct


def unit_tensors(F, coords, l):
    n = 2 * l + 1
    out = []
    for k, part in coords:
        i, j, mi = k
        k2 = (j, i, n - 1 - mi)
        s = (-1) ** ((l - mi) % 2)
        if part == "e":
            out.append({k: F.one})
        elif part == "re":
            out.append({k: F.one, k2: F.int(s)})
        else:
            out.append({k: F.i, k2: F.i * (-s)})
    return out


def invariant_basis(model, E, lv, kind, l, keys=None):
    """A basis of the invariant Hermitian tensors on the keys of total weight 0 (the circle's invariants), the null
    space of g - 1 over the other test elements, in the real coordinates (reduced row echelon rows)."""
    F = model.F
    keys = zero_weight_keys(lv, l) if keys is None else keys
    coords = coords_of(keys, l)
    nc = len(coords)
    if nc == 0:
        return coords, []
    units = unit_tensors(F, coords, l)
    keyset = set(keys)
    rows = []
    for key in E.keys:
        if key == "circle":
            continue
        cols = []
        for u in units:
            img = apply(model, E, lv, kind, l, key, u)
            diff = dict(img)
            for k, v in u.items():
                diff[k] = diff.get(k, F.zero) - v
            diff = {k: v for k, v in diff.items() if not v.is_zero()}
            cols.append(diff)
        outside = sorted({k for c in cols for k in c if k not in keyset})
        allc = coords + coords_of(outside, l) if outside else coords
        # every key of an image, and its conjugate key, in the coordinates
        for r, (k, part) in enumerate(allc):
            row = []
            for c in cols:
                x = c.get(k, F.zero)
                row.append(x.imag() if part == "im" else x.real())
            if any(not x.is_zero() for x in row):
                rows.append(row)
    null = LC.nullspace(F, rows, nc) if rows else [[F.one if i == j else F.zero for i in range(nc)]
                                                   for j in range(nc)]
    ech = LF.Echelon(nc)
    for v in null:
        ech.add(v)
    return coords, ech.basis()


def route_echelon(model, E, lv, kind, l, count):
    """Magnetic type III: the reduced row echelon basis of the invariant Hermitian tensors over the real coordinates in
    key order."""
    F = model.F
    if count == 0:
        return []
    if model.spherical:
        return spherical_echelon(model, E, lv, kind, l, count)
    coords, basis = invariant_basis(model, E, lv, kind, l)
    if len(basis) != count:
        raise AssertionError("%s: %s, %s rank %d: %d invariants, count %d" % (model.stem, lv.name, kind, l,
                                                                              len(basis), count))
    return [dict(e=from_coords_c(F, row, coords, l)) for row in basis]


def scalar_coupling(model, lv, l):
    """The coupling of a member of D^(j) to a quantity of rank l <= 2j that SO(3) (SU(2)) fixes, unique up to a factor:
    the 3j symbol (j j l; m_mu -m_nu m) (-1)^(j - m_nu), whose amplitudes are sqrt(F_mu F_nu F_m) times Racah's sum,
    so that its e-coordinates are the signed sums; made Hermitian (xi = 1 or i).  None for l > 2j."""
    F = model.F
    twoj = lv.info["twoJ"]
    if l > twoj:
        return None, None
    d = twoj + 1
    ct = {}
    for a in range(d):
        tma = twoj - 2 * a
        for b in range(d):
            tmb = twoj - 2 * b
            tq = tma - tmb
            if abs(tq) > 2 * l:
                continue
            m = -(tq // 2)
            S = LC.racah_S(twoj, twoj, 2 * l, tma, -tmb)
            if S == 0:
                continue
            e = (twoj - tmb) // 2 + m
            ct[(a, b, l - m)] = F.rational(S) * ((-1) ** (e % 2))
    h = LC.herm_check(ct, l)
    if h == 0:
        raise AssertionError("%s: a scalar coupling not Hermitian up to i" % model.stem)
    return (ct, "1") if h == 1 else ({k: v * F.i for k, v in ct.items()}, "i")


def route_spherical(model, lv, kind, l, count):
    """Magnetic type II, a member of D^(j): the copy of D^(l) (D^(l,+) in O(3)1') among the operators of the member is
    the unit tensor operator of rank l, of time parity (-1)^l, and the copy in the quantity the kets: their scalar."""
    if count == 0:
        return []
    ct, xi = scalar_coupling(model, lv, l)
    if ct is None or count != 1:
        raise AssertionError("%s: %s, %s rank %d: count %d" % (model.stem, lv.name, kind, l, count))
    f = model.vcoreps[0]["family"]
    return [dict(e=ct, via=gid(f, l), kappa_op=1, kappa_q=1, xi=xi, time_parity=(-1) ** l)]


def spherical_echelon(model, E, lv, kind, l, count):
    """O(3)(SO(3)) and its preimage: the invariants of SO(3) in Herm(D^(j)) (x) T^(l) are the multiples of the scalar
    coupling; the representative keeps it or reverses it; the echelon form scales its first real coordinate to 1."""
    F = model.F
    ct, _ = scalar_coupling(model, lv, l)
    if ct is None or count != 1:
        raise AssertionError("%s: %s, %s rank %d: count %d" % (model.stem, lv.name, kind, l, count))
    img = apply(model, E, lv, kind, l, "a", ct)
    if img != ct:
        raise AssertionError("%s: %s, %s rank %d: the representative does not keep the scalar" % (
            model.stem, lv.name, kind, l))
    coords = coords_of(list(ct.keys()), l)
    v = to_coords(F, ct, coords)
    p = next(x for x in v if not x.is_zero())
    inv = p.inverse()
    return [dict(e=from_coords_c(F, [x * inv for x in v], coords, l))]


def assert_couplings(model, E, lv, kind, l, cps, count):
    """Exactly: every coupling on keys of total weight 0 (the circle), fixed by every other test element, Hermitian,
    and the couplings independent and as many as the count."""
    F = model.F
    if len(cps) != count:
        raise AssertionError("%s: %s, %s rank %d: %d couplings, count %d" % (model.stem, lv.name, kind, l,
                                                                            len(cps), count))
    keys = set(zero_weight_keys(lv, l))
    vecs = []
    allkeys = sorted({k for cp in cps for k in cp["e"]})
    coords = coords_of(allkeys, l) if allkeys else []
    for cp in cps:
        ct = cp["e"]
        if any(k not in keys for k in ct):
            raise AssertionError("%s: %s, %s rank %d: a key of nonzero weight" % (model.stem, lv.name, kind, l))
        if LC.herm_check(ct, l) != 1:
            raise AssertionError("%s: %s, %s rank %d: a coupling not Hermitian" % (model.stem, lv.name, kind, l))
        for key in E.keys:
            img = apply(model, E, lv, kind, l, key, ct)
            if img != ct:
                raise AssertionError("%s: %s, %s rank %d: a coupling not invariant under %s" % (
                    model.stem, lv.name, kind, l, key))
        vecs.append(to_coords(F, ct, coords))
    if vecs and LF.rank(vecs) != len(cps):
        raise AssertionError("%s: %s, %s rank %d: dependent couplings" % (model.stem, lv.name, kind, l))


def couplings_of(model, E, lv, kind, l, count):
    """The couplings of a level to a quantity of the kind and rank l, by the copy rule of the record (section 35.2)."""
    R = model.routes
    if not model.grey:
        cps = model.route3.couplings(lv, kind, l)
    elif model.spherical:
        cps = route_spherical(model, lv, kind, l, count)
    elif lv.info["kind"] == "corep":
        cps = LC.route_copies(R, lv, kind, l)
    else:
        cps = LC.route_multipoles(R, lv, kind, l)
    assert_couplings(model, E, lv, kind, l, cps, count)
    return cps


# ---------------------------------------------------------------- series
SERIES_LEN = 48         # the counts that a series is found on (and tested against)
SERIES_MARGIN = 16      # a numerator ends at least this many terms before the end of the counts


def document_form(seq, most):
    """The series sum seq[k] t^k as P(t) / prod (1 - t^a_i), at most `most` factors, a_i in 1, 2, 4: a numerator of
    nonnegative integers, then the least product of the a_i, the fewest factors, the least a_1, a_2, ...; tested
    against every term of seq.  The zero series has no numerator and no factor."""
    import itertools
    if not any(seq):
        return {"numerator": [], "denominator": []}
    best = None
    S = [Fr(x) for x in seq]
    for k in range(most + 1):
        for combo in itertools.combinations_with_replacement((1, 2, 4), k):
            Q = [Fr(1)]
            for a in combo:
                Q = LF.poly_mul(Q, LF.one_minus_t(a))
            N = LF.poly_mul(S, Q)[:len(S)]
            nz = [i for i, c in enumerate(N) if c != 0]
            last = nz[-1] if nz else -1
            if last > len(S) - 1 - SERIES_MARGIN:
                continue
            coeffs = N[:last + 1]
            if any(c < 0 or c.denominator != 1 for c in coeffs):
                continue
            prod = 1
            for a in combo:
                prod *= a
            key = (prod, len(combo), combo)
            if best is None or key < best[0]:
                best = (key, list(combo), [int(c) for c in coeffs])
    if best is None:
        raise AssertionError("a series without a document form")
    _, den, num = best
    Q = [Fr(1)]
    for a in den:
        Q = LF.poly_mul(Q, LF.one_minus_t(a))
    if [int(x) for x in LF.expand([Fr(x) for x in num], Q, len(seq) - 1)] != list(seq):
        raise AssertionError("a document form that the counts contradict")
    return {"numerator": num, "denominator": den}


# ---------------------------------------------------------------- the levels and their fields
def alias_of(model, f, n, weights):
    """The conventional label of a member: volume I's greek_alias (C_infv, D_infh) or spectroscopic_alias (SO(3),
    O(3)) of its family at its index; a spinor member, which volume II's records give none, Omega = n (in an axial
    group; the signed m of its ket for a member of dimension 1) or J = j (a spherical group), with the subscript g or u
    of a family of a parity."""
    fam = model.H.family[f]
    if not model.H.is_spinor(f):
        al = fam.get("greek_alias") or fam.get("spectroscopic_alias")
        if not al:
            return None
        return al.get(frac_text(n) if model.indexed(f) else "0")
    par = ""
    tmpl = fam["label_template"]
    if tmpl.endswith(",g") or tmpl.endswith(",+)") or f.endswith("g"):
        par = "_g"
    elif tmpl.endswith(",u") or tmpl.endswith(",-)") or f.endswith("u"):
        par = "_u"
    if model.spherical:
        return "J%s = %s" % (par, frac_text(n))
    v = weights[0] if len(weights) == 1 else Fr(n)
    return "Omega%s = %s" % (par, frac_text(v))


def operators_of(model, lv):
    """The Hermitian operators on the level as real irreps of G (section 35.2): by time parity as corepresentations of M
    in magnetic type II (a complex pair under its first family), as irreps of G over R in magnetic type III."""
    G = model.G
    herm = model.herm(lv.chi)

    def decompose(x2):
        """[(family, index, multiplicity)] of the class function x2 / 2 of 2G."""
        harm = sorted({abs(h) for p in x2.values() for h in p})
        left = {c: dict(p) for c, p in x2.items()}
        out = []
        seen = set()
        for f in G.vector:
            if f in seen:
                continue
            fs = [f]
            seen.add(f)
            mate = G.family[f].get("conjugate_of")
            if mate:
                fs.append(mate)
                seen.add(mate)
            idx = ([Fr(h, 2) for h in harm if h % 2 == 0 and Fr(h, 2) >= G.least(f)] if G.indexed(f) else [Fr(0)])
            for k in idx:
                y = {c: lp_add(*[lp(G.chi(q, k)[c]) for q in fs]) for c in G.components}
                norm = sum(G.mass[c] * Model._value(G, c, lp_mul(y[c], lp_conj(y[c]))) for c in G.components)
                ip = sum(G.mass[c] * Model._value(G, c, lp_mul(x2[c], lp_conj(y[c])))
                         for c in G.components)
                m = Fr(ip) / (2 * norm)
                if m.denominator != 1 or m < 0:
                    raise AssertionError("%s: a multiplicity %s in the operators of %s" % (model.stem, m, lv.name))
                if m:
                    out.append((f, k if G.indexed(f) else None, int(m)))
                    for c in G.components:
                        left[c] = lp_add(left[c], lp_scale(y[c], -2 * int(m)))
        if any(left[c] for c in G.components):
            raise AssertionError("%s: the operators of %s do not add up" % (model.stem, lv.name))
        return out

    def term(f, k, m, key):
        t = {key: f}
        if k is not None:
            t["index"] = frac_text(k)
        t["multiplicity"] = m
        return t
    if model.grey:
        even = {c: lp_add(herm[(c, 0)], herm[(c, 1)]) for c in G.components}
        odd = {c: lp_add(herm[(c, 0)], lp_scale(herm[(c, 1)], -1)) for c in G.components}
        return {"even": [term(f, k, m, "corepresentation") for f, k, m in decompose(even)],
                "odd": [term(f, k, m, "corepresentation") for f, k, m in decompose(odd)]}
    x = {c: lp_scale(herm[(c, 0)] if c in model.inside else herm[(c, 1)], 2) for c in G.components}
    return {"terms": [term(f, k, m, "irrep") for f, k, m in decompose(x)]}


def level_fields(model, E, lv, ident):
    """(the record's entry, the vector series, the file's level) of a level."""
    F = model.F
    herm = model.herm(lv.chi)
    counts = {k: model.counts(herm, k, SERIES_LEN - 1) for k in KINDS}
    entry = {"level": lv.info["family"] if lv.info.get("member") else lv.name}
    if lv.info.get("member") and model.indexed(lv.info["family"]):
        entry["index"] = frac_text(lv.info["index"])
    if lv.info.get("member"):
        al = alias_of(model, lv.info["family"], lv.info["index"], lv.weights)
        if al:
            entry["alias"] = al
    entry["dimension"] = lv.dim
    entry["kramers"] = lv.kramers()
    if lv.info.get("member"):
        entry["case"] = lv.info["case"]
        if lv.info["case"] == "c":
            entry["blocks"] = [lv.info["family"], lv.info["partner"]]
    entry["operators"] = operators_of(model, lv)
    entry["rows"] = {k: {"count": counts[k][:LMAX + 1]} for k in KINDS}
    entry["series"] = {k: document_form(counts[k], 2) for k in KINDS}
    rows = {}
    cps_by = {}
    for kind in KINDS:
        rows[kind] = {"couplings": []}
        for l in range(LMAX + 1):
            cps = couplings_of(model, E, lv, kind, l, counts[kind][l])
            cps_by[(kind, l)] = cps
            out = []
            for c, cp in enumerate(cps, start=1):
                item = {"copy": c}
                for key in ("via", "kappa_op", "kappa_q", "unit", "xi", "time_parity"):
                    if key in cp:
                        item[key] = via_json(cp[key]) if key == "via" else cp[key]
                item["c"] = LC.tensor_json(lv, l, cp["e"])
                out.append(item)
            rows[kind]["couplings"].append(out)
    span, grank = LC.g_numbers(F, lv, cps_by[("magnetic", 1)])
    props = {"operator_span": span, "g_matrix_rank": grank}
    if lv.dim == 2:
        s1 = LC.traceless_span(F, cps_by[("magnetic", 1)], 2, 1)
        s3 = LC.traceless_span(F, cps_by[("magnetic", 3)], 2, 3)
        r1 = LF.rank(s1)
        props["dipolar"] = r1
        props["octupolar"] = LF.rank(s1 + s3) - r1
    split = {k: [counts[k][l] - ident[k][l] for l in range(FIRST_MAX + 1)] for k in KINDS}
    props["splits_first_order"] = {k: [l for l in range(3) if split[k][l] > 0] for k in KINDS
                                   if any(split[k][l] > 0 for l in range(3))}
    first = {}
    for lab, kinds in (("even", ("electric", "electric-toroidal")), ("odd", ("magnetic-toroidal", "magnetic"))):
        ls = [l for k in kinds for l in range(FIRST_MAX + 1) if split[k][l] > 0]
        if ls:
            first[lab] = min(ls)
    props["first_rank_splitting"] = first
    entry["properties"] = props
    vs = {"level": entry["level"]}
    if "index" in entry:
        vs["index"] = entry["index"]
    vs["series"] = {X: document_form(model.vector_counts(herm, X, SERIES_LEN - 1), 3) for X in VECTORS}
    vs["bivariate"] = [{"vectors": [X, Y], "counts": model.bivariate(herm, X, Y, BIDEG)} for X, Y in PAIRS]
    fl = {"level": entry["level"]}
    if "index" in entry:
        fl["index"] = entry["index"]
    fl["rows"] = rows
    return entry, vs, fl


def via_json(g):
    f, _, k = g.partition("@")
    return {"corepresentation": f, "index": k} if k else {"corepresentation": f}


def members(model):
    """[(family, index)] of the members up to the cap, in the order of the families and of their indices."""
    out = []
    cap = CAP_SPHERICAL[model.catalogue] if model.spherical else CAP_AXIAL
    for e in model.coreps:
        f = e["family"]
        if model.indexed(f):
            out += [(f, n) for n in model.indices(f, cap)]
        else:
            out.append((f, Fr(0)))
    return out


def compute(catalogue, stem, rec):
    """(level_couplings, vector_series, the file's content) of a continuous record."""
    model = Model(catalogue, stem, rec)
    model.routes = Routes(model) if model.grey else None
    E = Elements(model)
    if not model.grey:
        # magnetic type III: the inherited copy rule on the bases adapted to the representative (bw_continuous.py)
        from . import bw_continuous as BC
        model.route3 = BC.CRoute(BC.CBW(catalogue, stem, rec, model, E))
    ident = {k: model.counts(model.identity(), k, FIRST_MAX) for k in KINDS}
    isym, rsym = symbols(model)
    fams = []
    for e in model.coreps:
        f = e["family"]
        x = {"family": f}
        if model.indexed(f):
            x["index"] = model.symbol(f)
            x["from"] = frac_text(model.least(f))
        x["case"] = e["case"]
        x["rules"] = family_rules(model, f)
        fams.append(x)
    levels = [member_level(model, E, f, n) for f, n in members(model)]
    if not model.spherical:
        levels += [spin_level(model, E, tj) for tj in ((1, 3) if model.double else (2, 4))]
    entries, series, files = [], [], []
    kram = {}
    for lv in levels:
        e, v, fl = level_fields(model, E, lv, ident)
        entries.append(e)
        series.append(v)
        files.append(fl)
        if lv.info.get("member"):
            kram.setdefault(lv.info["family"], set()).add(e["kramers"])
    for x in fams:
        k = kram[x["family"]]
        if len(k) != 1:
            raise AssertionError("%s: the Kramers property of %s depends on the index" % (stem, x["family"]))
        x["kramers"] = k.pop()
        x["rules"] = x.pop("rules")
    for x in fams:
        for e in entries:
            if e["level"] == x["family"] and "index" in e:
                for kind in KINDS:
                    for l, v in enumerate(e["rows"][kind]["count"]):
                        if rule_value(model, [(p["condition"], p["count"]) for p in x["rules"][kind]],
                                      Fr(e["index"]), l) != v:
                            raise AssertionError("%s: the rule of %s against a member" % (stem, x["family"]))
    rel = "%s/%s.json.gz" % (DIR, stem)
    field = {"file": rel, "symbols": {"index": isym, "rank": rsym} if isym else {"rank": rsym},
             "condition_grammar": grammar(model), "families": fams, "levels": entries}
    content = {"schema": tag(catalogue), "group": stem, "levels": files}
    LC._read.cache_clear()
    return field, series, content


def add_to_record(catalogue, stem, rec):
    """Add level_couplings and vector_series to a continuous record being built and write its file."""
    field, series, content = compute(catalogue, stem, rec)
    rec["level_couplings"] = field
    rec["vector_series"] = series
    serialize.write_json_gz(names.catalogue_path(catalogue, field["file"]), content)
    return rec
