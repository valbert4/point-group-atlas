"""The records of the continuous groups of magnetic-double (magnetic-double/CONVENTIONS.md section 49): the preimages
2<M> in Pin^-(3)1' of the 14 continuous groups M of magnetic types II and III (magnetic/CONVENTIONS.md section 37), from
the continuous records of volume II (2H and 2G, double/CONVENTIONS.md section 29) and of volume III (M).

A group of families.  The irreps of 2H are its vector families (Rotation's families of H, on which E-bar acts as +1) and
its spinor families (volume II's).  Their characters are trigonometric polynomials on the components of the class space
of 2H.  Here every one is a Laurent polynomial in e^(i x), x the variable of volume II's class space: psi = pi t on an arc
(the element R~_z(2 psi), so a vector family's harmonic in its angle phi = 2 psi is doubled) and the azimuth on an atom
(the same in both volumes).  An index is a Fraction: an integer for a vector family, a half-odd integer for a spinor one.

The law of section 40.2: an antiunitary element (x, 1) has the square (E-bar x^2, 0).  On an arc whose elements square
into the arc Cphi at twice the angle, x(psi)^2 = R~_z(4 psi), so a character at the square is its value at 2 psi + pi on
Cphi (E-bar is the element at psi = pi); an element x of an atom has x^2 = E-bar, so (x, 1)^2 = E.  With the
representative a (time reversal in magnetic type II; in magnetic type III the antiunitary element over the element at
turn 0 of the first component of 2G outside 2H, as volume III's representative), each spinor family of 2H has:
- its indicator, the Haar integral of chi(b^2) over the antiunitary elements b, of mass 1, the same for every index;
- its partner, the family of the character chi(a h a^-1)^*;
- in the cases (a) and (b) its matrix N, the solution of D(h)^T N = N D(a h a^-1)^dagger (section 42.2), found on
  numerical samples and confirmed exactly on its monomial entries, the same for every index; on the kets of D^(j) and
  D^(j,p) it is the matrix U_Theta of section 41.1.
The other fields follow as in volume III's continuous records (continuous.py): what a record states for every index is
computed at one large index and confirmed for every index up to INDEX_LAST.  The products with a spinor factor and their
Clebsch-Gordan coefficients are volume III's rule on families (continuous_clebsch_gordan.py) for the axial groups, and
volume II's SU(2) blocks times 1 or i for 2SO3-1p, 2O3-1p and 2O3-SO3."""
import cmath
import math
import random
import re
from fractions import Fraction as F

from .. import names, serialize
from ..exact.cyclo import Cyc, csum
from . import pointer
from . import clebsch_gordan as CGM
from . import continuous as CO
from . import continuous_clebsch_gordan as CC
from . import point as PT

TWOJ_MAX = 13
INDEX, OTHER, INDEX_LAST = CO.INDEX, CO.INDEX + 37, CO.INDEX_LAST
# the large half-odd indices of the spinor families
INDEXH, OTHERH = F(2 * CO.INDEX - 1, 2), F(2 * (CO.INDEX + 37) - 1, 2)
CONTINUOUS_GROUP = "continuous-group"
HALF = Cyc.rational(F(1, 2))
I4 = Cyc.zeta(4, 1)
SU2_FILES = 20
# the abstract types of the 14 (section 49): a direct product where a central element squares to E-bar, the central
# product "o Z_4" over E-bar otherwise; a value equal to 2G's is the pointer to it
ABSTRACT = {"2Cinf-1p": "SO(2) x Z_2", "2Cinfh-1p": "SO(2) x Z_2 x Z_2", "2Cinfh-Cinf": "SO(2) x Z_2",
            "2Cinfv-1p": "Pin^-(2) o Z_4", "2Cinfv-Cinf": "O(2)", "2Dinf-1p": "Pin^-(2) o Z_4", "2Dinf-Cinf": "O(2)",
            "2Dinfh-1p": "Pin^-(2) o Z_4 x Z_2", "2Dinfh-Dinf": "Pin^-(2) o Z_4", "2Dinfh-Cinfh": "O(2) x Z_2",
            "2Dinfh-Cinfv": "Pin^-(2) o Z_4", "2SO3-1p": "SU(2) o Z_4", "2O3-1p": "SU(2) o Z_4 x Z_2",
            "2O3-SO3": "SU(2) o Z_4"}
# N on the kets of D^(j) and D^(j,p): U_Theta of section 41.1, the entry in the row of m and the column of -m
SPINOR_KETS_N = "(-1)^(j+m), m = j, ..., -j"


def _null(reason):
    return {"reason": reason, "value": None}


def frac(v):
    """A Fraction from an index of the records: an int, or the exact number {"f": "q", "v": [p, q]}."""
    if isinstance(v, dict):
        return F(*v["v"])
    return F(v)


def index_json(n):
    """An index as the records write it: an int, or the exact number of a half-odd integer."""
    n = F(n)
    return int(n) if n.denominator == 1 else {"f": "q", "v": [n.numerator, n.denominator]}


def as_int(h):
    h = F(h)
    if h.denominator != 1:
        raise AssertionError("a harmonic %s" % h)
    return int(h)


# ---------------------------------------------------------------- Laurent polynomials in e^(i x)
def laurent(t, n, scale=1):
    """{h: coefficient of e^(i h x)} of a trigonometric polynomial of the records at the index n, its sums written out,
    each harmonic times `scale` (2 for a vector family on an arc)."""
    out = {}

    def add(h, c, s):
        h = as_int(h * scale)
        for k, v in ((h, (c - I4 * s) * HALF), (-h, (c + I4 * s) * HALF)):
            out[k] = out.get(k, Cyc.zero()) + v
    for u in t["terms"]:
        h, c, s = u["harmonic"], CO.exact(u["cos"]), CO.exact(u["sin"])
        if "sum" in h:
            lo, hi = [a["coefficient"] * n + a["constant"] for a in (h["sum"]["from"], h["sum"]["to"])]
            k = F(lo)
            while k <= hi:
                add(h["coefficient"] * k + h["constant"], c, s)
                k += 1
        else:
            add(h["coefficient"] * F(n) + h["constant"], c, s)
    return {h: v.minimal() for h, v in out.items() if not v.is_zero()}


def at_pi(p):
    """The value at x = pi of a Laurent polynomial in e^(i x)."""
    return csum([v if h % 2 == 0 else -v for h, v in p.items()] or [Cyc.zero()]).minimal()


def shifted(p):
    """p(x + pi)."""
    return {h: (v if h % 2 == 0 else -v) for h, v in p.items()}


# ---------------------------------------------------------------- 2H and 2G: volume II's record with Rotation's families
class DPoint:
    """A continuous record of volume II with the vector families of Rotation's record of its image: its components (their
    Haar masses, their squares, their matrices), its families and their characters."""

    def __init__(self, stem2):
        self.stem = stem2
        self.rec = serialize.read_json(names.catalogue_path("double", "data/json/%s.json" % stem2))
        self.image = self.rec["group"]["cover_of"].split("#")[0].split("/")[1]
        self.rot = CO.point(self.image)
        cs = self.rec["character_functions"]["class_space"]
        self.components = [c["id"] for c in cs["components"]]
        self.component = {c["id"]: c for c in cs["components"]}
        self.mass = {c["id"]: F(*c["haar_mass"]) for c in cs["components"]}
        if sum(self.mass.values()) != 1:
            raise AssertionError("%s: the masses" % stem2)
        self.spherical = self.image in names.SPHERICAL
        self.spinor = [f["id"] for f in self.rec["character_functions"]["irrep_families"]]
        self.vector = list(self.rot.ids)
        self.ids = self.vector + self.spinor
        self.family = dict(self.rot.family)
        for f in self.rec["character_functions"]["irrep_families"]:
            self.family[f["id"]] = f
        self.group = self.rec["group"]

    def is_spinor(self, f):
        return f in self.spinor

    def indexed(self, f):
        return self.family[f]["index"]["kind"] == "family"

    def symbol(self, f):
        return self.family[f]["index"]["symbol"]

    def least(self, f):
        return frac(self.family[f]["index"]["min"]) if self.indexed(f) else F(0)

    def dim(self, f, n):
        d = self.family[f]["dim"]
        return d if isinstance(d, int) else as_int(d["coefficient"] * F(n) + d["constant"])

    def arc(self, c):
        return self.component[c]["kind"] == "arc"

    def chi(self, f, n):
        """{component: Laurent polynomial in e^(i x)} of the family f at the index n."""
        out = {}
        for c in self.components:
            t = self.family[f]["chi"][c]
            out[c] = laurent(t, n, 2 if (f in self.vector and self.arc(c)) else 1)
        return out

    def indices(self, f, top):
        """The indices of the family f up to `top` (0 for a family of one irrep)."""
        if not self.indexed(f):
            return [F(0)]
        out, k = [], self.least(f)
        while k <= top:
            out.append(k)
            k += 1
        return out

    def label(self, f, n):
        """The label of the irrep of the family f at the index n: E_1/2, D^(3/2,-), A_2."""
        fam = self.family[f]
        if not self.indexed(f):
            return fam["label_template"]
        for inst in fam["instances"]:
            if frac(inst["index"]) == F(n):
                return inst["label"]
        raise AssertionError("%s: no instance %s of %s" % (self.stem, n, f))

    def instance(self, irrep_id):
        """(family, index) of a spinor irrep of volume II by its id: E3h -> (Eh, 3/2)."""
        for f in self.spinor:
            for inst in self.family[f]["instances"]:
                if inst["id"] == irrep_id:
                    return f, frac(inst["index"])
        raise AssertionError("%s: no irrep %s" % (self.stem, irrep_id))

    def average(self, p):
        """The Haar integral over an arc of mass 1 of a class function, a Laurent polynomial in e^(i x): its constant term,
        and with the density 1 - cos 2x of SU(2) on the spherical groups."""
        zero = p.get(0, Cyc.zero())
        if not self.spherical:
            return zero
        return (zero - HALF * (p.get(2, Cyc.zero()) + p.get(-2, Cyc.zero()))).minimal()

    def value(self, c, p):
        return self.average(p) if self.arc(c) else CO.at_zero(p)

    def integral(self, x):
        """The Haar integral over the group of a class function {component: Laurent polynomial}."""
        return csum([Cyc.rational(self.mass[c]) * self.value(c, p) for c, p in x.items()]).minimal()

    def of_power(self, x, k):
        """The class function h -> x(h^k), k = 2 or 3: on an arc the angle times k, in Cphi for an even k; on an atom
        h^2 = E-bar (x on Cphi at pi) and h^3 = E-bar h, of the same atom."""
        out = {}
        for c in self.components:
            if self.arc(c):
                out[c] = CO.power_map(x["Cphi"] if k % 2 == 0 else x[c], k)
            else:
                out[c] = {0: at_pi(x["Cphi"])} if k % 2 == 0 else x[c]
        return out

    def monomials(self, f, n):
        """{component: [(row, s, k) for each column]}: the stored matrix of the irrep of the family f at the index n on
        each component, the entry s e^(i k x) of each column at its row (a vector family's arc harmonic doubled)."""
        fam = self.family[f]
        out = {}
        for c in self.components:
            scale = 2 if (f in self.vector and self.arc(c)) else 1
            if fam["dim"] == 1:
                p = laurent(fam["chi"][c], n, scale)
                if len(p) != 1:
                    raise AssertionError("%s: the character of %s on %s is not a monomial" % (self.stem, f, c))
                (k, s), = p.items()
                out[c] = [(0, s, k)]
                continue
            x = fam["matrices"]["entries"][c]
            x = x.get("complex", x)
            vals = [entry_value(text, n, f, scale) for text in x["diag" if x["form"] == "diagonal" else "antidiag"]]
            out[c] = ([(0,) + vals[0], (1,) + vals[1]] if x["form"] == "diagonal" else
                      [(1,) + vals[1], (0,) + vals[0]])
        return out

    def element(self, c, x):
        """(SU(2) matrix, epsilon) of the element of the component c at the variable x (the class space's matrix)."""
        comp = self.component[c]
        M = [[su2_entry(e, x) for e in row] for row in comp["matrix"]]
        return M, (1 if comp["coset"] == "proper" else -1)

    def locate(self, U, eps):
        """(component, x) of the element (U, eps) of this group, or None."""
        for c in self.components:
            comp = self.component[c]
            if (1 if comp["coset"] == "proper" else -1) != eps:
                continue
            pattern = comp["matrix"]
            nz = [(r, s) for r in range(2) for s in range(2) if pattern[r][s].strip() != "0"]
            if any(abs(U[r][s]) > 1e-9 for r in range(2) for s in range(2) if (r, s) not in nz):
                continue
            r, s = nz[0]
            pre, k = su2_parts(pattern[r][s])
            z = U[r][s] / pre
            x = cmath.phase(z) / k
            M, _ = self.element(c, x)
            if all(abs(M[i][j] - U[i][j]) < 1e-9 for i in range(2) for j in range(2)):
                return c, x
        return None


SU2_ENTRY = re.compile(r"\A(?P<pre>[-+]?(?:i)?)\s*exp\((?P<sign>[-+])i x\)\Z")


def su2_parts(text):
    """(prefactor, k) of an entry pre exp(k i x) of a class space's SU(2) matrix."""
    m = SU2_ENTRY.match(text.strip())
    if not m:
        raise ValueError("an SU(2) entry %r" % text)
    pre = {"": 1, "+": 1, "-": -1, "i": 1j, "+i": 1j, "-i": -1j}[m.group("pre")]
    return pre, (1 if m.group("sign") == "+" else -1)


def su2_entry(text, x):
    if text.strip() == "0":
        return 0j
    pre, k = su2_parts(text)
    return pre * cmath.exp(1j * k * x)


ENTRY = re.compile(r"\A(?P<pre>.*?)\s*exp\((?P<sign>[-+]?)(?P<a>\d*)i(?P<b>\d*)nx\)\Z")


def entry_value(text, n, f, scale):
    """(s, k) of an entry s e^(i k x) of a stored matrix of a family at the index n: "exp(-2i n x)", "-p exp(+2i n x)",
    "i^(2n) exp(+2i n x)", "(-1)^n exp(+i 2n x)"; p the parity of the family (+1 for g, -1 for u)."""
    m = ENTRY.match(text.replace(" ", ""))
    if not m:
        raise ValueError("an entry %r" % text)
    k = (-1 if m.group("sign") == "-" else 1) * int(m.group("a") or 1) * int(m.group("b") or 1) * F(n) * scale
    pre = m.group("pre")
    neg = pre.startswith("-")
    pre = pre[1:] if neg else pre
    n = F(n)
    if pre == "":
        s = Cyc.one()
    elif pre == "p":
        s = Cyc.rational(-1 if f.endswith("u") else 1)
    elif pre == "i^(2n)":
        s = Cyc.zeta(4, as_int(2 * n) % 4)
    elif pre == "(-1)^n":
        s = Cyc.rational((-1) ** as_int(n))
    else:
        raise ValueError("an entry %r" % text)
    return (-s if neg else s), as_int(k)


def numeric(cols, x, d):
    """The complex matrix of monomial columns at the variable x."""
    M = [[0j] * d for _ in range(d)]
    for col, (r, s, k) in enumerate(cols):
        M[r][col] = complex(s.to_float()) * cmath.exp(1j * k * x)
    return M


# ---------------------------------------------------------------- the magnetic double group
_POINTS = {}


def dpoint(stem2):
    if stem2 not in _POINTS:
        _POINTS[stem2] = DPoint(stem2)
    return _POINTS[stem2]


class DMagnetic:
    """2G1' or 2G(H) of continuous groups: 2G, 2H, volume III's record M, the antiunitary components and the
    representative a."""

    def __init__(self, stem):
        self.stem = stem
        self.m = stem[1:]
        g, h = self.m.split("-", 1)
        self.grey = h == "1p"
        self.g, self.h = g, (g if self.grey else h)
        self.G = dpoint(names.preimage_stem(g))
        self.H = self.G if self.grey else dpoint(names.preimage_stem(self.h))
        self.M3 = serialize.read_json(names.catalogue_path("magnetic", "data/json/%s.json" % self.m))
        self.inside = list(self.H.components)
        self.outside = [c for c in self.G.components if c not in self.inside]
        if not self.grey:
            if sum(self.G.mass[c] for c in self.inside) != F(1, 2):
                raise AssertionError("%s: not of index 2" % stem)
            for c in self.inside:
                if self.G.component[c]["matrix"] != self.H.component[c]["matrix"]:
                    raise AssertionError("%s: another frame on %s" % (stem, c))
        # the antiunitary components: those of 2G outside 2H, every component of 2G in a grey group
        self.anti = list(self.G.components) if self.grey else self.outside
        self.a = None if self.grey else self.outside[0]
        if not self.grey and self.M3["representative"]["component"] != self.a:
            raise AssertionError("%s: the representative is not volume III's" % stem)
        self.reverses = self.a in ("sv", "c2p")
        self.a_element = None if self.grey else self.G.element(self.a, 0.0)

    def sign(self, c):
        return 1 if c in self.inside else -1

    # ---------------------------------------------------------------- the law
    def square_character(self, f, n, c):
        """chi_f((x, 1)^2) = chi_f(E-bar x^2) for x in the component c of 2G, a Laurent polynomial in the variable of
        an arc (whose square lies in Cphi at twice the angle) or a constant on an atom (x^2 = E-bar)."""
        p = self.H.chi(f, n)["Cphi"]
        sq = self.G.component[c]["square"]
        if self.G.arc(c):
            if sq != {"component": "Cphi", "t_multiplier": 2}:
                raise AssertionError("%s: the square of %s" % (self.stem, c))
            # chi at E-bar y, y at the angle 2x: p(theta + pi) at theta = 2x
            return CO.power_map(shifted(p), 2)
        if sq != {"component": "Cphi", "turn": [1, 1]}:
            raise AssertionError("%s: the square of %s" % (self.stem, c))
        return {0: CO.at_zero(p)}

    def weights(self):
        total = sum(self.G.mass[c] for c in self.anti)
        return {c: self.G.mass[c] / total for c in self.anti}

    def indicator(self, f, n):
        w = self.weights()
        v = csum([Cyc.rational(w[c]) * self.G.value(c, self.square_character(f, n, c)) for c in self.anti]).minimal()
        if not v.is_rational() or v.as_fraction() not in (-1, 0, 1):
            raise AssertionError("%s: the indicator of %s at %s is %r" % (self.stem, f, n, v))
        return int(v.as_fraction())

    def conjugate(self, f, n):
        """The family of the character chi_f(a h a^-1)^*, of the same index."""
        H = self.H
        target = {}
        for c, p in H.chi(f, n).items():
            q = {-h: v for h, v in p.items()} if (self.reverses and H.arc(c)) else p
            target[c] = CO.conjugate(q)
        found = [k for k in H.ids if H.is_spinor(k) == H.is_spinor(f) and H.indexed(k) == H.indexed(f)
                 and H.chi(k, n) == target]
        if len(found) != 1:
            raise AssertionError("%s: the conjugate of %s: %s" % (self.stem, f, found))
        return found[0]

    def corepresentations(self):
        """[(family, case, indicator, partner)] of the spinor families of 2H, a pair under its first family; the case of
        a family is that of each of its indices up to INDEX_LAST."""
        out, seen = [], set()
        H = self.H
        for f in H.spinor:
            if f in seen:
                continue
            values = {(self.indicator(f, n), self.conjugate(f, n)) for n in H.indices(f, INDEX_LAST)}
            if len(values) != 1:
                raise AssertionError("%s: the case of %s depends on its index" % (self.stem, f))
            (iota, partner), = values
            seen |= {f, partner}
            if (iota == 0) != (partner != f):
                raise AssertionError("%s: the case of %s" % (self.stem, f))
            out.append((f, {1: "a", -1: "b", 0: "c"}[iota], iota, partner if iota == 0 else None))
        return out

    def vector_corepresentations(self):
        """[(family, case, None, partner)] of volume III's corepresentations of M, with their N."""
        out = []
        for e in self.M3["corepresentations"]:
            out.append((e["family"], e["case"], None, e.get("partner")))
        return out

    def vector_n(self, f):
        return next(e["N"] for e in self.M3["corepresentations"] if e["family"] == f)

    @staticmethod
    def constituents(entry):
        f, case, _, partner = entry
        return [f, f] if case == "b" else [f, partner] if case == "c" else [f]

    def character(self, entry, n):
        H = self.H
        parts = [H.chi(x, n) for x in self.constituents(entry)]
        return {c: CO.plus(*[(1, p[c]) for p in parts]) for c in H.components}

    # ---------------------------------------------------------------- N
    def conjugated(self, c, x):
        """(component, x') of a h a^-1 for h at x in the component c of 2H."""
        if self.grey:
            return c, x
        U, e = self.H.element(c, x)
        A, _ = self.a_element
        Ai = [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
        V = mm(mm(A, U), Ai)
        out = self.H.locate(V, e)
        if out is None:
            raise AssertionError("%s: a h a^-1 outside 2H" % self.stem)
        return out

    def a_squared(self, f, n):
        """D_f(a^2), a^2 = E-bar x_a^2 by the law: the matrix of a spinor family at E-bar times x_a^2."""
        d = self.H.dim(f, n)
        sign = -1 if self.H.is_spinor(f) else 1
        if self.grey:
            return [[sign * (1 if i == j else 0) for j in range(d)] for i in range(d)]
        A, e = self.a_element
        A2 = mm(A, A)
        loc = self.H.locate(A2, 1)
        if loc is None:
            raise AssertionError("%s: a^2" % self.stem)
        D = numeric(self.H.monomials(f, n)[loc[0]], loc[1], d)
        return [[sign * D[i][j] for j in range(d)] for i in range(d)]

    def solve_n(self, f, n, iota, samples=6, seed=7):
        """N of the family f at the index n, the solution of D(h)^T N = N D(a h a^-1)^dagger on sampled elements of
        every component of 2H, scaled so that its first nonzero entry is 1."""
        import numpy as np
        H = self.H
        d = H.dim(f, n)
        mon = H.monomials(f, n)
        rnd = random.Random(seed)
        rows = []
        for c in H.components:
            for _ in range(samples):
                x = rnd.uniform(0, 2 * math.pi)
                D = np.array(numeric(mon[c], x, d))
                c2, x2 = self.conjugated(c, x)
                D2 = np.array(numeric(mon[c2], x2, d))
                # vec(A N B) = (B^T kron A) vec(N), column-major vec
                left = np.kron(np.eye(d), D.T)
                right = np.kron(D2.conj(), np.eye(d))
                rows.append(left - right)
        A = np.vstack(rows)
        _, s, vh = np.linalg.svd(A)
        null = [vh[k].conj() for k in range(len(s)) if s[k] < 1e-8] + [vh[k].conj() for k in range(len(s), d * d)]
        if len(null) != 1:
            raise AssertionError("%s: N of %s at %s is not unique (%d)" % (self.stem, f, n, len(null)))
        N = null[0].reshape((d, d), order="F")
        k = next(i for i in range(d * d) if abs(N.reshape(-1)[i]) > 1e-6)
        N = N / N.reshape(-1)[k]
        N = N / abs(N.reshape(-1)[k])
        # N N^* = iota D(a^2)^T
        lhs = N @ N.conj()
        rhs = iota * np.array(self.a_squared(f, n)).T
        if not np.allclose(lhs, rhs, atol=1e-8):
            raise AssertionError("%s: N N^* of %s at %s" % (self.stem, f, n))
        return N

    def matrix_n(self, f):
        """N of a spinor family of case (a) in the form of volume III's records: on the kets of D^(j) the formula of
        U_Theta, else "diagonal" or "anti-diagonal" with exact entries, the same for every index up to INDEX_LAST."""
        H = self.H
        if H.spherical:
            for tj in range(1, 2 * INDEX_LAST, 2):
                check_kets_n(tj, f.endswith("u"))
            return {"form": "anti-diagonal", "antidiag": SPINOR_KETS_N}
        found = set()
        iota = 1
        for n in H.indices(f, INDEX_LAST):
            N = self.solve_n(f, n, iota)
            found.add(n_form(N))
        if len(found) != 1:
            raise AssertionError("%s: N of %s depends on the index: %s" % (self.stem, f, found))
        form, entries = found.pop()
        return {"form": form, ("diag" if form == "diagonal" else "antidiag"): list(entries)}


def wigner(tj, U):
    """D^j(U) of volume II's SU2 record (the polynomial formula), 2j = tj, rows and columns m = j, ..., -j."""
    (a, b), (c, d) = U
    j = F(tj, 2)
    ms = [j - i for i in range(tj + 1)]
    f = math.factorial
    out = []
    for mp in ms:
        row = []
        for m in ms:
            pre = math.sqrt(f(int(j + mp)) * f(int(j - mp)) * f(int(j + m)) * f(int(j - m)))
            tot = 0j
            for k in range(0, tj + 1):
                e1, e2, e3 = int(j + mp - k), int(j + m - k), int(k - m - mp)
                if min(e1, e2, e3) < 0:
                    continue
                tot += a ** k * b ** e1 * c ** e2 * d ** e3 / (f(k) * f(e1) * f(e2) * f(e3))
            row.append(pre * tot)
        out.append(row)
    return out


def check_kets_n(tj, odd):
    """N = U_Theta on the kets of D^(j) (D^(j,p)), (-1)^(j+m) in the row of m and the column of -m: D(h)^T N =
    N D(h)^dagger for the stored matrices hat D(U, eps) = p^[eps = -1] conj(D^j(U))^T of volume II (a h a^-1 = h, the
    representative Theta or i~ Theta being central), and N N^* = -1 = D(E-bar)^T; on sampled elements."""
    import numpy as np
    d = tj + 1
    N = np.zeros((d, d))
    for i in range(d):
        m = F(tj, 2) - i
        N[i][d - 1 - i] = (-1) ** int(F(tj, 2) + m)
    rnd = random.Random(tj)
    for _ in range(4):
        al, be, ga = (rnd.uniform(0, 2 * math.pi) for _ in range(3))
        U = [[cmath.exp(-0.5j * (al + ga)) * math.cos(be / 2), -cmath.exp(-0.5j * (al - ga)) * math.sin(be / 2)],
             [cmath.exp(0.5j * (al - ga)) * math.sin(be / 2), cmath.exp(0.5j * (al + ga)) * math.cos(be / 2)]]
        for eps in (1, -1):
            D = np.array(wigner(tj, U)).conj().T * ((-1 if odd else 1) if eps == -1 else 1)
            if not np.allclose(D.T @ N, N @ D.conj().T, atol=1e-9):
                raise AssertionError("U_Theta at 2j = %d" % tj)
    if not np.allclose(N @ N.conj(), -np.eye(d)):
        raise AssertionError("U_Theta U_Theta^* at 2j = %d" % tj)


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def exact_entry(z):
    for text, v in (("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)):
        if abs(z - v) < 1e-8:
            return text
    raise AssertionError("an entry of N %r" % z)


def n_form(N):
    """("diagonal" or "anti-diagonal", entries from the first row to the last) of a monomial unitary matrix."""
    d = N.shape[0]
    if all(abs(N[i][j]) < 1e-8 for i in range(d) for j in range(d) if i != j):
        return "diagonal", tuple(exact_entry(N[i][i]) for i in range(d))
    if all(abs(N[i][j]) < 1e-8 for i in range(d) for j in range(d) if i + j != d - 1):
        return "anti-diagonal", tuple(exact_entry(N[i][d - 1 - i]) for i in range(d))
    raise AssertionError("an N that is not monomial")


# ---------------------------------------------------------------- the fields
def index_expression(v, symbol, at):
    """The value of an index at the large index `at` as a function of the index symbol: 2 at -> "2n"."""
    k = F(v) / F(at)
    if k.denominator != 1 or k < 1:
        raise AssertionError("an index %s at %s" % (v, at))
    return symbol if k == 1 else "%d%s" % (int(k), symbol)


def value_of(expression, n):
    k = expression[:-1]
    return (int(k) if k else 1) * F(n)


def large(H, f):
    return INDEXH if H.is_spinor(f) else F(INDEX)


def term(H, f, index, m):
    out = {"corepresentation": f, "multiplicity": m}
    if H.indexed(f):
        out["index"] = index
    return out


def decompose(M, x, coreps, top=None):
    """[(corepresentation, index, multiplicity)] of a representation of 2M of the character x on 2H: over the
    corepresentations of index up to `top`, or, without `top`, of an index among the harmonics of x."""
    H = M.H
    harmonics = sorted({abs(h) for p in x.values() for h in p})
    left, out = dict(x), []
    for entry in coreps:
        f = entry[0]
        if not H.indexed(f):
            indices = (F(0),)
        elif top is None:
            indices = sorted({F(h, 2) for h in harmonics if F(h, 2) >= H.least(f)
                              and (F(h, 2).denominator == 2) == H.is_spinor(f)})
        else:
            indices = H.indices(f, top)
        for n in indices:
            y = M.character(entry, n)
            norm = H.integral({c: CO.times(y[c], CO.conjugate(y[c])) for c in H.components})
            mult = H.integral({c: CO.times(x[c], CO.conjugate(y[c])) for c in H.components})
            if not (mult.is_rational() and norm.is_rational()):
                raise AssertionError("a multiplicity %r" % mult)
            mult = mult.as_fraction() / norm.as_fraction()
            if mult.denominator != 1 or mult < 0:
                raise AssertionError("%s: a multiplicity %s" % (M.stem, mult))
            if mult:
                out.append((f, n if H.indexed(f) else None, int(mult)))
                left = {c: CO.plus((1, left[c]), (-mult, y[c])) for c in H.components}
    if any(left[c] for c in H.components):
        raise AssertionError("%s: a decomposition does not add up" % M.stem)
    return out


def powers(M, entry, n):
    """{key: character} of the symmetrized square, the antisymmetrized square and the symmetrized cube."""
    H = M.H
    x = M.character(entry, n)
    x2, x3 = H.of_power(x, 2), H.of_power(x, 3)
    out = {"symmetrized_square": {}, "antisymmetrized_square": {}, "symmetrized_cube": {}}
    for c in H.components:
        sq = CO.times(x[c], x[c])
        out["symmetrized_square"][c] = CO.plus((F(1, 2), sq), (F(1, 2), x2[c]))
        out["antisymmetrized_square"][c] = CO.plus((F(1, 2), sq), (F(-1, 2), x2[c]))
        out["symmetrized_cube"][c] = CO.plus((F(1, 6), CO.times(sq, x[c])), (F(1, 2), CO.times(x[c], x2[c])),
                                             (F(1, 3), x3[c]))
    return out


def power_entries(M, coreps, vector):
    """symmetrized_powers of an axial group: for each spinor family the decompositions as functions of its index,
    which hold for every index up to INDEX_LAST."""
    H = M.H
    every = vector + coreps
    out = []
    for entry in coreps:
        f = entry[0]
        row = {"corepresentation": f, "index": H.symbol(f)}
        for key, x in powers(M, entry, INDEXH).items():
            terms = decompose(M, x, every)
            row[key] = [term(H, g, index_expression(k, H.symbol(f), INDEXH) if k is not None else None, mult)
                        for g, k, mult in terms]
            for n in H.indices(f, INDEX_LAST):
                got = decompose(M, powers(M, entry, n)[key], every)
                want = [(t["corepresentation"], value_of(t["index"], n) if "index" in t else None, t["multiplicity"])
                        for t in row[key]]
                if sorted(got, key=str) != sorted(want, key=str):
                    raise AssertionError("%s: %s of %s at %s" % (M.stem, key, f, n))
        out.append(row)
    return out


def cube_multiplicities(tj):
    """{2K: multiplicity of D^(K) in the symmetrized cube of D^(j)}, 2j = tj odd: the coefficient of t^(3j-K) in
    (1 - t^(2j+1)) (1 - t^(2j+2)) (1 - t^(2j+3)) / ((1 - t^2) (1 - t^3)), whose degrees 3j - K are whole numbers."""
    top = (3 * tj - 1) // 2
    p = [0] * (top + 1)
    p[0] = 1
    for k in (2, 3):
        for i in range(k, top + 1):
            p[i] += p[i - k]
    for k in (tj + 1, tj + 2, tj + 3):
        for i in range(top, k - 1, -1):
            p[i] -= p[i - k]
    return {3 * tj - 2 * d: p[d] for d in range(top + 1) if p[d]}


def spherical_powers(M, coreps, vector):
    """symmetrized_powers of 2SO3-1p, 2O3-1p and 2O3-SO3: the powers of D^(j), which must be the decompositions for
    every j up to 7/2."""
    H = M.H
    every = vector + coreps
    out = []
    even = {e[0]: e[0] for e in vector}
    for entry in coreps:
        f = entry[0]
        # the squares are of parity +: the vector family of parity + (Dg in O(3)1', D otherwise)
        target = "Dg" if "Dg" in even else "D"

        def span(g, lo, hi, step, m=1):
            return {"corepresentation": g, "index_range": {"from": lo, "step": step, "symbol": "K", "to": hi},
                    "multiplicity": m}
        row = {"corepresentation": f, "index": "j",
               "symmetrized_square": [span(target, "1", "2j", 2)],
               "antisymmetrized_square": [span(target, "0", "2j-1", 2)],
               "symmetrized_cube": [span(f, "1/2", "3j", 1, CO.CUBE.replace("J", "j"))], "cubes": []}
        for tj in range(1, 8, 2):
            j = F(tj, 2)
            x = powers(M, entry, j)
            for key, want in (
                    ("symmetrized_square", {(target, F(K)): 1 for K in range(1, tj + 1, 2)}),
                    ("antisymmetrized_square", {(target, F(K)): 1 for K in range(0, tj, 2)}),
                    ("symmetrized_cube", {(f, F(tk, 2)): m for tk, m in cube_multiplicities(tj).items()})):
                got = {(g, k): mult for g, k, mult in decompose(M, x[key], every, 3 * j)}
                if got != want:
                    raise AssertionError("%s: %s of %s at j = %s: %s, %s" % (M.stem, key, f, j, got, want))
            row["cubes"].append({"j": index_json(j), "terms": [
                {"corepresentation": f, "index": index_json(F(tk, 2)), "multiplicity": m}
                for tk, m in sorted(cube_multiplicities(tj).items())]})
        out.append(row)
    return out


def subduction_rule(M, coreps):
    """The rule of the record of 2H for D^(J,p) at half-integer J, with its complex pairs joined where the
    corepresentations join them."""
    joined = any(e[1] == "c" for e in coreps)
    rule = M.H.rec["subduction_parent"]["rule"]
    left, _, right = rule.partition(" = ")
    if not left.startswith("D^(J,p) | "):
        raise AssertionError("a rule %s" % rule)
    if joined:
        for x in ("", ",x"):
            right = right.replace("(1E_n%s + 2E_n%s)" % (x, x), "1E_n%s 2E_n%s" % (x, x))
        if "+ 2E" in right:
            raise AssertionError("a rule %s" % rule)
    return "D^(J,p) | %s = %s" % (symbol_of(M), right.strip())


def symbol_of(M):
    """The symbol of 2M (section 40.3, names.magnetic_double_symbol): SU(2)1', Pin^-(3)1' and Pin^-(3)(SU(2)) for the
    preimages of SO(3)1', O(3)1' and O(3)(SO(3)), the prefix 2 and M's symbol otherwise."""
    return names.magnetic_double_symbol(M.M3["group"]["symbol"])


def subduction(M, coreps):
    """subduction_corepresentations: the rule for every half-integer J, and the multiplicities of the spinor
    corepresentations in D^(J,p) for 2J <= TWOJ_MAX at both parities, from volume II's subduction of 2H."""
    H = M.H
    out = {"twoJ_max": TWOJ_MAX, "rule": subduction_rule(M, coreps)}
    for p, par in ((1, "g"), (-1, "u")):
        rows = []
        for tj in range(1, TWOJ_MAX + 1, 2):
            inst = next(x for x in H.rec["subduction_parent"]["instances"] if x["twoJ"] == tj and x["parity"] == p)
            mult = {}
            for t in inst["terms"]:
                key = H.instance(t["irrep_id"])
                mult[key] = mult.get(key, 0) + t["multiplicity"]
            found = []
            for k, (f, case, _, partner) in enumerate(coreps):
                for n in H.indices(f, F(tj, 2)):
                    m = mult.pop((f, n), 0)
                    if case == "c" and mult.pop((partner, n), 0) != m:
                        raise AssertionError("%s: a multiplicity of a pair" % M.stem)
                    if case == "b":
                        if m % 2:
                            raise AssertionError("%s: an odd multiplicity in case (b)" % M.stem)
                        m //= 2
                    if m:
                        found.append((n, k, term(H, f, index_json(n), m)))
            if mult:
                raise AssertionError("%s: a multiplicity left: %s" % (M.stem, mult))
            rows.append([t for _, _, t in sorted(found, key=lambda y: y[:2])])
        out[par] = rows
    return out


def splitting(M, coreps):
    """The restriction to 2M of each spinor corepresentation of 2G1', a family of spinor irreps of 2G (a complex pair
    under its first family), into the spinor corepresentations of 2M (section 44.1)."""
    G, H = M.G, M.H
    rows, seen = [], set()
    for f in G.spinor:
        if f in seen:
            continue
        seen.add(f)
        fs = [f]
        conj = G.family[f]["conjugate_of"]
        if conj:
            fs.append(conj)
            seen.add(conj)
        elif G.family[f]["frobenius_schur"] == 1:
            fs.append(f)
        row = {"irrep": f, "index": G.symbol(f)}

        def restricted(n):
            parts = [G.chi(x, n) for x in fs]
            x = {c: CO.plus(*[(1, p[c]) for p in parts]) for c in H.components}
            return decompose(M, x, coreps, n if H.spherical else None)
        if G.spherical:
            row["terms"] = [term(H, g, G.symbol(f), mult) for g, k, mult in restricted(F(7, 2))]
            for tj in range(1, 9, 2):
                j = F(tj, 2)
                if restricted(j) != [(t["corepresentation"], j, t["multiplicity"]) for t in row["terms"]]:
                    raise AssertionError("%s: the restriction of %s at %s" % (M.stem, f, j))
        else:
            row["terms"] = [term(H, g, index_expression(k, G.symbol(f), INDEXH) if k is not None else None, mult)
                            for g, k, mult in restricted(INDEXH)]
            for n in G.indices(f, INDEX_LAST):
                want = [(t["corepresentation"], value_of(t["index"], n) if "index" in t else None, t["multiplicity"])
                        for t in row["terms"]]
                if sorted(restricted(n), key=str) != sorted(want, key=str):
                    raise AssertionError("%s: the restriction of %s at %s" % (M.stem, f, n))
        rows.append(row)
    return rows


def operators_character(M, entry, n):
    """{component of 2G: Laurent polynomial in e^(i x)} of the real representation of 2M on the Hermitian operators of
    the spinor corepresentation of the family at the index n (section 45.1), on which E-bar acts as +1: |chi(h)|^2 on
    the components of 2H, and on an antiunitary component chi(b^2), b^2 = E-bar x^2 by the law (square_character)."""
    G = M.G
    x = M.character(entry, n)
    out = {}
    for c in G.components:
        if c in M.inside:
            out[c] = CO.times(x[c], CO.conjugate(x[c]))
        else:
            out[c] = CO.plus(*[(1, M.square_character(q, n, c)) for q in M.constituents(entry)])
    return out


def decompose_levels(M, x, top=None):
    """[(first family, index, multiplicity)] of a representation of 2M on which E-bar acts as +1, of the character x on
    the components of 2G, in the irreps of G over R (the vector families of 2G, a complex pair under its first family):
    over the instances of index up to `top`, or, without `top`, of an index among the harmonics of x."""
    G = M.G
    P = G.rot
    harmonics = sorted({abs(h) for p in x.values() for h in p})
    left, out = dict(x), []
    for fs in CO.real_levels(P):
        f = fs[0]
        if not P.indexed(f):
            indices = (F(0),)
        elif top is None:
            indices = sorted({F(h, 2) for h in harmonics if F(h, 2).denominator == 1 and F(h, 2) >= P.least(f)})
        else:
            indices = [F(k) for k in range(P.least(f), int(top) + 1)]
        for n in indices:
            parts = [G.chi(q, n) for q in fs]
            y = {c: CO.plus(*[(1, p[c]) for p in parts]) for c in G.components}
            norm = G.integral({c: CO.times(y[c], CO.conjugate(y[c])) for c in G.components})
            mult = G.integral({c: CO.times(x[c], CO.conjugate(y[c])) for c in G.components})
            if not (mult.is_rational() and norm.is_rational()):
                raise AssertionError("%s: a count %r" % (M.stem, mult))
            mult = mult.as_fraction() / norm.as_fraction()
            if mult.denominator != 1 or mult < 0:
                raise AssertionError("%s: a count %s" % (M.stem, mult))
            if mult:
                out.append((f, n if P.indexed(f) else None, int(mult)))
                left = {c: CO.plus((1, left[c]), (-mult, y[c])) for c in G.components}
    if any(left[c] for c in G.components):
        raise AssertionError("%s: the operators of a level do not add up" % M.stem)
    return out


def level_operators(M, coreps):
    """level_operators of a group of magnetic type III (sections 45.1 and 49.4): for each family of spinor
    corepresentations with an instance of dimension 2 or more, the irreps of G over R of the Hermitian operators on its
    space, as functions of its index, decomposed at the large index and confirmed for every index up to INDEX_LAST;
    in Pin^-(3)(SU(2)) the instances D^(K,(-1)^K), K = 0, 1, ..., 2j, two ranges of K of step 2, confirmed for j up
    to 7/2.  Each instance must hold the trivial irrep once."""
    G, H = M.G, M.H
    P = G.rot
    trivial = CO.unit_family(P.trivial())[0]
    rows = []
    for entry in coreps:
        f, case = entry[0], entry[1]
        width = 2 if case in ("b", "c") else 1
        if not any(width * H.dim(f, n) >= 2 for n in H.indices(f, INDEX_LAST)):
            continue
        row = {"corepresentation": f, "index": H.symbol(f)}
        if H.spherical:
            if "Dg" not in P.ids:
                raise AssertionError("%s: the families of a spherical G" % M.stem)
            row["terms"] = [
                {"irrep": "Dg", "index_range": {"from": "0", "step": 2, "symbol": "K", "to": "2j-1"}, "multiplicity": 1},
                {"irrep": "Du", "index_range": {"from": "1", "step": 2, "symbol": "K", "to": "2j"}, "multiplicity": 1}]
            for tj in range(1, 9, 2):
                j = F(tj, 2)
                got = {(g, k): mult for g, k, mult in decompose_levels(M, operators_character(M, entry, j), tj)}
                want = {("Dg" if K % 2 == 0 else "Du", F(K)): 1 for K in range(tj + 1)}
                if got != want:
                    raise AssertionError("%s: the operators of %s at j = %s: %s" % (M.stem, f, j, got))
        else:
            row["terms"] = [{"irrep": g, "index": index_expression(k, H.symbol(f), INDEXH), "multiplicity": mult}
                            if k is not None else {"irrep": g, "multiplicity": mult}
                            for g, k, mult in decompose_levels(M, operators_character(M, entry, INDEXH))]
            for n in H.indices(f, INDEX_LAST):
                got = sorted(decompose_levels(M, operators_character(M, entry, n)), key=str)
                want = sorted([(t["irrep"], value_of(t["index"], n) if "index" in t else None, t["multiplicity"])
                               for t in row["terms"]], key=str)
                if got != want:
                    raise AssertionError("%s: the operators of %s at %s: %s, the rule gives %s" % (M.stem, f, n, got,
                                                                                                want))
            if [t["multiplicity"] for t in row["terms"] if t["irrep"] == trivial and "index" not in t] != [1]:
                raise AssertionError("%s: the trivial irrep among the operators of %s" % (M.stem, f))
        rows.append(row)
    return rows


def corepresentation_table(M, coreps):
    """The merged classes of 2H as ranges of its components, the rows and the characters of each spinor family of
    corepresentations (section 43): h and a h^-1 a^-1 merge; on an arc of classes of one element (t up to 2) the angle
    psi and -psi merge unless a reverses the sense of rotation."""
    H = M.H
    classes = []
    for c in H.components:
        comp = H.component[c]
        if comp["kind"] != "arc":
            classes.append({"component": c})
            continue
        t0, t1 = comp["coordinate"]["t0"], comp["coordinate"]["t1"]
        if t1 == [2, 1] and not M.reverses:
            t1 = [1, 1]
        classes.append({"component": c, "t0": t0, "t1": t1})
    rows = [M.constituents(e) for e in coreps]
    chars = [{c: CO.add_trig(*[H.family[x]["chi"][c] for x in row]) for c in H.components} for row in rows]
    return {"classes": classes, "rows": rows, "characters": chars}


def antiunitary_components(M):
    """For each antiunitary component (Theta times each component of 2G in a grey group, those of 2G outside 2H in
    magnetic type III): the square and the inverse of its element (x, 1) under the law of section 40.2, (E-bar x^2, 0)
    and (E-bar x^-1, 1), in the form of volume II's class space: on an arc the element at the coordinate t_multiplier t +
    t_offset of a component, on an atom the element at a turn of Cphi or the same atom."""
    out = []
    for c in M.anti:
        comp = M.G.component[c]
        if M.G.arc(c):
            sq = {"component": "Cphi", "t_multiplier": 2, "t_offset": [1, 1]}
            # x(t)^-1 = x(-t) on an arc of commuting elements (C~(omega)^-1 = C~(-omega), (i~ C~(omega))^-1 = i~ C~(-omega))
            inv = {"component": c, "t_multiplier": -1, "t_offset": [1, 1]}
        else:
            # x^2 = E-bar, so (x, 1)^2 = E; x^-1 = E-bar x, so (x, 1)^-1 = (x, 1)
            sq = {"component": "Cphi", "turn": [0, 1]}
            inv = {"component": c, "same": True}
        if comp["square"] not in ({"component": "Cphi", "t_multiplier": 2}, {"component": "Cphi", "turn": [1, 1]}):
            raise AssertionError("%s: the square of %s" % (M.stem, c))
        out.append({"component": c, "square": sq, "inverse": inv})
    return out


def indicator_integral(M, f):
    """The terms of the Haar integral of the indicator of a spinor family: for each antiunitary component its mass in
    the antiunitary elements and chi at the squares, a trigonometric polynomial in psi (chi on Cphi at 2 psi + pi, minus
    chi at 2 psi for a spinor family) or the constant chi(E) on an atom."""
    out = []
    w = M.weights()
    t = M.H.family[f]["chi"]["Cphi"]
    for c in M.anti:
        mass = w[c]
        if M.G.arc(c):
            d = CO.doubled_angle(t)
            chi = dict(d, terms=[dict(u, cos=(-CO.exact(u["cos"])).to_json(), sin=(-CO.exact(u["sin"])).to_json())
                                 for u in d["terms"]])
        else:
            dim = M.H.family[f]["dim"]
            if not isinstance(dim, int):
                raise AssertionError("%s: an atom in a spherical group" % M.stem)
            chi = CO.constant(dim)
            chi["var"] = "psi"
        out.append({"component": c, "mass": [mass.numerator, mass.denominator], "chi": chi})
    return out


# ---------------------------------------------------------------- the group block
def entry_of_h(M):
    """The pointer to the entry of 2H among the continuous closed subgroups of the record of 2G."""
    rec = M.G.rec
    if "subduction_subgroups" in rec:
        for k, e in enumerate(rec["subduction_subgroups"]["continuous"]):
            if set(e["class_ids"]) == set(M.H.components):
                return pointer("double", M.G.stem, "/subduction_subgroups/continuous/%d" % k)
    else:
        for k, e in enumerate(rec["subgroup_classes"]["continuous"]):
            if e["subgroup"]["double_class"] == M.H.stem:
                return pointer("double", M.G.stem, "/subgroup_classes/continuous/%d" % k)
    raise AssertionError("%s: no entry of %s in %s" % (M.stem, M.H.stem, M.G.stem))


def normalizer_centralizer(M):
    """The normalizer of 2M in Pin^-(3)1', the preimage of M's, of the same index; its centralizer C(2G)1', both named
    as for the finite groups (drecords.normalizer_centralizer)."""
    n3, c3 = M.M3["group"]["normalizer"], M.M3["group"]["centralizer"]
    c2, c1 = M.G.group["centralizer"], M.G.rot.group["centralizer"]
    idx = [c3["normalizer_index"], c2["normalizer_index"], c1["normalizer_index"]]
    if all(isinstance(x, int) for x in idx):
        q = idx[0] * idx[1]
        if q % idx[2]:
            raise AssertionError("%s: the index of the centralizer" % M.stem)
        ni = q // idx[2]
    else:
        ni = _null(CONTINUOUS_GROUP)
    return ({"index": n3["index"], "symbol": names.magnetic_double_symbol(n3["symbol"])},
            {"normalizer_index": ni, "symbol": c2["symbol"] + "1'"})


def abstract_type(M):
    """The abstract type of section 49.1; a value equal to 2G's is the pointer to it, and one equal to M's the pointer to
    M's, or the pointer that M's record holds (to G's value in volume I)."""
    t = ABSTRACT[M.stem]
    if t == M.G.group["abstract_type"]:
        return pointer("double", M.G.stem, "/group/abstract_type")
    m3 = M.M3["group"]["abstract_type"]
    if isinstance(m3, str) and "#" in m3:
        cat, rest = m3.split("/", 1)
        stem, path = rest.split("#", 1)
        node = serialize.read_json(names.catalogue_path(cat, "data/json/%s.json" % stem))
        for tok in [x for x in path.split("/") if x]:
            node = node[tok]
        if node == t:
            return m3
    elif m3 == t:
        return pointer("magnetic", M.m, "/group/abstract_type")
    return t


# ---------------------------------------------------------------- the closed subgroups
def preimage_of(record):
    """The preimage in volume II or in this catalogue of a closed subgroup of M named by its record in volume I or III."""
    cat, stem = record.split("#")[0].split("/")
    if cat == "rotation":
        return pointer("double", names.preimage_stem(stem))
    return pointer("magnetic-double", "2" + stem)


def sections_of(record):
    """The section records over a closed subgroup of M, by record name (section 47): volume II's over a group of
    magnetic type I, this catalogue's over one of magnetic type III, none over one of magnetic type II or a continuous
    group."""
    cat, stem = record.split("#")[0].split("/")
    if cat == "rotation":
        return [pointer("double", s) for s in names.section_stems(stem)]
    return [pointer("magnetic-double", s) for s in names.magnetic_double_sections(stem)]


def subgroup_classes(M):
    sc = M.M3["subgroup_classes"]
    out = {"classes": pointer("magnetic", M.m, "/subgroup_classes")}
    for key in ("continuous", "finite"):
        out[key] = [{"preimage": preimage_of(e["record"]), "sections": sections_of(e["record"])} for e in sc[key]]
        if key == "continuous" and any(x["sections"] for x in out[key]):
            raise AssertionError("%s: a section over a continuous group" % M.stem)
    return out


# ---------------------------------------------------------------- the record
def record(stem):
    """The record of a continuous group of magnetic-double."""
    from . import dcontinuous_clebsch_gordan as DCC
    from .drecords import two_vector_pointers
    M = DMagnetic(stem)
    g3 = M.M3["group"]
    grp = {"symbol": symbol_of(M), "hermann_mauguin": "^d" + g3["hermann_mauguin"],
           "magnetic_type": g3["magnetic_type"], "cover_of": pointer("magnetic", M.m),
           "G": pointer("double", M.G.stem),
           # the symmetry number of G, by pointer to its value in the record of G (section 40.5)
           "symmetry_number": g3["symmetry_number"]}
    if grp["symbol"] != "2" + g3["symbol"]:
        # a spherical preimage, named as volume II names SU(2) and Pin^-(3): the prefix 2 and M's symbol is its other
        # name, listed as volume II lists the other names of its records (section 49.1)
        grp["alternative_names"] = [{"source": None, "symbol": "2" + g3["symbol"]}]
    if not M.grey:
        grp.update({"H": pointer("double", M.H.stem), "subgroup": entry_of_h(M)})
    grp["abstract_type"] = abstract_type(M)
    # the null continuous-group of 2G's record, by pointer (a value equal to 2G's is the pointer to it, section 40.5)
    if M.G.group["gap_smallgroup_id"] != _null(CONTINUOUS_GROUP):
        raise AssertionError("%s: 2G's identifier" % stem)
    grp["gap_smallgroup_id"] = pointer("double", M.G.stem, "/group/gap_smallgroup_id")
    grp["normalizer"], grp["centralizer"] = normalizer_centralizer(M)
    doc = {"schema": names.MAGNETIC_DOUBLE_CONTINUOUS_TAG, "domain": "continuous", "group": grp,
           "unitary_irreps": pointer("double", M.H.stem, "/character_functions/irrep_families"),
           "class_space": pointer("double", M.H.stem, "/character_functions/class_space"),
           "vector_corepresentations": pointer("magnetic", M.m, "/corepresentations"),
           "vector_products": pointer("magnetic", M.m, "/fusion"),
           # the invariants in two vectors, those of M (section 40.5)
           "invariants": two_vector_pointers(M.m)}
    coreps = M.corepresentations()
    vector = M.vector_corepresentations()
    entries = []
    for f, case, iota, partner in coreps:
        x = {"family": f, "index": M.H.symbol(f), "case": case}
        if case == "c":
            x["partner"] = partner
        else:
            x["N"] = M.matrix_n(f)
        if not M.grey:
            x["indicator"] = {"value": iota, "integral": indicator_integral(M, f)}
        entries.append(x)
    doc["corepresentations"] = entries
    doc["corepresentation_table"] = corepresentation_table(M, coreps)
    doc["antiunitary_components"] = antiunitary_components(M)
    doc["symmetrized_powers"] = (spherical_powers if M.H.spherical else power_entries)(M, coreps, vector)
    doc["fusion"], doc["clebsch_gordan"] = DCC.tables(M, coreps, vector, grp["symbol"])
    doc["subduction_corepresentations"] = subduction(M, coreps)
    if not M.grey:
        doc["representative"] = {"component": M.a, "turn": [0, 1]}
        doc["frame"] = pointer("magnetic", M.m, "/frame")
        doc["signs"] = [{"component": c, "sign": M.sign(c)} for c in M.G.components]
        doc["splitting"] = splitting(M, coreps)
        doc["level_operators"] = level_operators(M, coreps)
    doc["subgroup_classes"] = subgroup_classes(M)
    if not M.grey:
        # the bases at half-integer J adapted to the representative (sections 42.4 and 49.4): splitting[].blocks and
        # subduction_basis
        from . import bw_continuous as BC
        BC.add_to_record("magnetic-double", stem, doc)
    # the couplings of the spinor levels (section 49.7): level_couplings and vector_series, and the record's file of
    # tensors
    from . import lc_continuous as LCC
    LCC.add_to_record("magnetic-double", stem, doc)
    # volume II's part Spinors and tensors (sections 45.3 and 45.4): the spin-orbitals of 2G by pointer, and the invariant
    # polynomials beside the pointers to the invariants in two vectors
    from . import md_invariants as MI
    doc["spin_orbitals"] = pointer("double", M.G.stem, "/spin_orbitals")
    doc["invariants"].update(MI.continuous_invariants(doc, stem))
    return doc
