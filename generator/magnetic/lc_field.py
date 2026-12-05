"""Exact arithmetic for the couplings of a level (level_couplings.py): one cyclotomic field Q(zeta_L) per record, its
elements as integer coordinates over a common denominator, exact linear algebra over it, and power series over Q.

An element of Q(zeta_L) is stored, as in exact.cyclo, by its coordinates in the power basis 1, zeta, ...,
zeta^(phi(L) - 1) reduced modulo the cyclotomic polynomial, here as integers n_k over one positive denominator d with
gcd(n_0, ..., d) = 1, so that two elements are equal exactly when their stored forms are.  Every element of one
computation lies in one field, chosen per record (the least common multiple of the conductors of its data and 4), so
no operation changes the field; the results leave through exact.cyclo.Cyc, which writes them at their least
conductor (rotation/CONVENTIONS.md section 8)."""
from fractions import Fraction as Fr
from math import gcd

from ..exact.cyclo import Cyc, cyclotomic_poly, totient


class Field:
    """Q(zeta_L): the reduction of the powers of zeta, the complex conjugation and the Galois maps as integer rows."""

    def __init__(self, L):
        L = int(L)
        self.L = L
        phi = totient(L)
        self.phi = phi
        poly = cyclotomic_poly(L)            # monic, lowest degree first, phi + 1 integers
        top = max(2 * phi - 1, L)
        rows = []
        for k in range(top):
            if k < phi:
                v = [0] * phi
                v[k] = 1
            else:
                prev = rows[k - 1]
                v = [0] + list(prev[:-1])
                c = prev[-1]
                if c:
                    for t in range(phi):
                        v[t] -= c * poly[t]
            rows.append(tuple(v))
        self.rows = rows
        # sparse rows of the reduction of x^k, k >= phi
        self.red = [tuple((t, c) for t, c in enumerate(rows[k]) if c) for k in range(top)]
        self.conj_rows = [tuple((t, c) for t, c in enumerate(rows[(-k) % L]) if c) for k in range(phi)]
        self.zero = E(self, (0,) * phi, 1)
        self.one = self.int(1)
        self.i = self.zeta(4)
        self._galois = {}

    # -- constructors
    def int(self, n):
        return E(self, (int(n),) + (0,) * (self.phi - 1), 1)

    def rational(self, q):
        q = Fr(q)
        return E(self, (q.numerator,) + (0,) * (self.phi - 1), q.denominator)

    def zeta(self, M, k=1):
        """zeta_M^k, M | L."""
        if self.L % M:
            raise ValueError("zeta_%d is not in Q(zeta_%d)" % (M, self.L))
        return E(self, self.rows[(k * (self.L // M)) % self.L], 1)

    def from_cyc(self, x):
        """An element of exact.cyclo.Cyc, lifted to this field."""
        y = x._lift(self.L) if x.M != self.L else x
        den = 1
        for c in y.c:
            den = den * c.denominator // gcd(den, c.denominator)
        return E(self, tuple(int(c * den) for c in y.c), den)

    def exact(self, v):
        """A value of the records: an exact value {"f": "q" | "cyc", ...}, or an int."""
        if isinstance(v, int):
            return self.int(v)
        return self.from_cyc(Cyc.from_json(v))

    def galois(self, j):
        g = self._galois.get(j)
        if g is None:
            g = [tuple((t, c) for t, c in enumerate(self.rows[(j * k) % self.L]) if c) for k in range(self.phi)]
            self._galois[j] = g
        return g


class E:
    """An element of a Field: integer coordinates n over the denominator d, reduced."""
    __slots__ = ("F", "n", "d")

    def __init__(self, F, n, d):
        g = gcd(*n, d) if any(n) else d
        if g != 1:
            n = tuple(x // g for x in n)
            d //= g
        if d < 0:
            n, d = tuple(-x for x in n), -d
        self.F, self.n, self.d = F, n, d

    @staticmethod
    def _raw(F, n, d):
        x = object.__new__(E)
        x.F, x.n, x.d = F, n, d
        return x

    def __add__(self, o):
        if not isinstance(o, E):
            o = self.F.rational(o)
        if self.d == o.d:
            return E(self.F, tuple(a + b for a, b in zip(self.n, o.n)), self.d)
        return E(self.F, tuple(a * o.d + b * self.d for a, b in zip(self.n, o.n)), self.d * o.d)

    __radd__ = __add__

    def __neg__(self):
        return E._raw(self.F, tuple(-a for a in self.n), self.d)

    def __sub__(self, o):
        if not isinstance(o, E):
            o = self.F.rational(o)
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        F = self.F
        if not isinstance(o, E):
            q = Fr(o)
            return E(F, tuple(a * q.numerator for a in self.n), self.d * q.denominator)
        phi = F.phi
        sn, on = self.n, o.n
        nz_o = [(j, b) for j, b in enumerate(on) if b]
        if not nz_o:
            return F.zero
        if len(nz_o) == 1 and nz_o[0][0] == 0:
            b = nz_o[0][1]
            return E(F, tuple(a * b for a in sn), self.d * o.d)
        prod = [0] * (2 * phi - 1)
        for i, a in enumerate(sn):
            if a:
                for j, b in nz_o:
                    prod[i + j] += a * b
        out = prod[:phi]
        red = F.red
        for k in range(phi, 2 * phi - 1):
            c = prod[k]
            if c:
                for t, r in red[k]:
                    out[t] += c * r
        return E(F, tuple(out), self.d * o.d)

    __rmul__ = __mul__

    def conjugate(self):
        out = [0] * self.F.phi
        for k, a in enumerate(self.n):
            if a:
                for t, r in self.F.conj_rows[k]:
                    out[t] += a * r
        return E._raw(self.F, tuple(out), self.d)

    def galois(self, j):
        out = [0] * self.F.phi
        rows = self.F.galois(j)
        for k, a in enumerate(self.n):
            if a:
                for t, r in rows[k]:
                    out[t] += a * r
        return E(self.F, tuple(out), self.d)

    def inverse(self):
        """1/x: the product of the other Galois conjugates over the norm."""
        if self.is_zero():
            raise ZeroDivisionError("the inverse of 0")
        if self.is_rational():
            return E(self.F, (self.d,) + (0,) * (self.F.phi - 1), self.n[0])
        L = self.F.L
        prod = self.F.one
        for j in range(2, L):
            if gcd(j, L) == 1:
                prod = prod * self.galois(j)
        norm = self * prod
        if not norm.is_rational():
            raise ArithmeticError("the norm is not rational")
        return prod * Fr(norm.d, norm.n[0])

    def __truediv__(self, o):
        if not isinstance(o, E):
            return self * (1 / Fr(o))
        return self * o.inverse()

    def __eq__(self, o):
        if not isinstance(o, E):
            o = self.F.rational(o)
        return self.n == o.n and self.d == o.d

    def __ne__(self, o):
        return not self == o

    def __hash__(self):
        return hash((self.n, self.d))

    def is_zero(self):
        return not any(self.n)

    def is_rational(self):
        return not any(self.n[1:])

    def as_fraction(self):
        if not self.is_rational():
            raise ValueError("not a rational number")
        return Fr(self.n[0], self.d)

    def real(self):
        """The real part, an element of the field (4 | L)."""
        return (self + self.conjugate()) * Fr(1, 2)

    def imag(self):
        """The imaginary part, an element of the field (4 | L)."""
        return (self - self.conjugate()) * (-self.F.i) * Fr(1, 2)

    def to_cyc(self):
        return Cyc(self.F.L, [Fr(a, self.d) for a in self.n], _raw=False)

    def to_json(self):
        """The exact value at its least conductor (rotation/CONVENTIONS.md section 8)."""
        if self.is_rational():
            return {"f": "q", "v": [self.n[0], self.d]}
        return self.to_cyc().to_json()

    def to_complex(self):
        import cmath
        z = cmath.exp(2j * cmath.pi / self.F.L)
        return sum(a * z ** k for k, a in enumerate(self.n) if a) / self.d

    def positive(self):
        """For a real element: x > 0 (decided in floating point, with a margin that the build tests)."""
        v = self.to_complex()
        if abs(v.imag) > 1e-9 * max(1.0, abs(v)):
            raise ValueError("not a real number")
        if abs(v.real) < 1e-12:
            raise ValueError("too close to 0 to decide the sign")
        return v.real > 0

    def __repr__(self):
        return "E(%s/%d)" % (list(self.n), self.d)


# ---------------------------------------------------------------- matrices (lists of rows of E)
def zeros(F, n, m):
    return [[F.zero] * m for _ in range(n)]


def identity(F, n):
    return [[F.one if i == j else F.zero for j in range(n)] for i in range(n)]


def mat_mul(A, B):
    F = A[0][0].F if A and A[0] else B[0][0].F
    m = len(B[0]) if B else 0
    out = []
    for row in A:
        acc = [F.zero] * m
        for k, a in enumerate(row):
            if a.is_zero():
                continue
            for j, b in enumerate(B[k]):
                if not b.is_zero():
                    acc[j] = acc[j] + a * b
        out.append(acc)
    return out


def conj(A):
    return [[x.conjugate() for x in row] for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def dagger(A):
    return transpose(conj(A))


def scale(A, s):
    return [[x * s for x in row] for row in A]


def mat_equal(A, B):
    return all(x == y for ra, rb in zip(A, B) for x, y in zip(ra, rb))


def block_diag(A, B):
    F = A[0][0].F
    n, m = len(A), len(B)
    out = [list(row) + [F.zero] * m for row in A]
    out += [[F.zero] * n + list(row) for row in B]
    return out


def trace(A):
    F = A[0][0].F
    t = F.zero
    for i in range(len(A)):
        t = t + A[i][i]
    return t


class Echelon:
    """The reduced row echelon form of the span of vectors over the field, built one vector at a time: rows by
    pivot, each with pivot 1, each row zero at the other rows' pivots."""

    def __init__(self, n):
        self.n = n
        self.rows = {}              # pivot -> row (list of E)

    def rank(self):
        return len(self.rows)

    def reduce(self, v):
        v = list(v)
        for p in sorted(self.rows):
            c = v[p]
            if not c.is_zero():
                r = self.rows[p]
                for k in range(p, self.n):
                    if not r[k].is_zero():
                        v[k] = v[k] - c * r[k]
        return v

    def add(self, v):
        """Add v to the span; True when it was not in it."""
        v = self.reduce(v)
        p = next((k for k in range(self.n) if not v[k].is_zero()), None)
        if p is None:
            return False
        inv = v[p].inverse()
        v = [x * inv if not x.is_zero() else x for x in v]
        for q, r in self.rows.items():
            c = r[p]
            if not c.is_zero():
                for k in range(p, self.n):
                    if not v[k].is_zero():
                        r[k] = r[k] - c * v[k]
        self.rows[p] = v
        return True

    def basis(self):
        """The rows in the order of their pivots."""
        return [self.rows[p] for p in sorted(self.rows)]


def rank(vectors):
    if not vectors:
        return 0
    ech = Echelon(len(vectors[0]))
    for v in vectors:
        ech.add(v)
    return ech.rank()


# ---------------------------------------------------------------- power series and rational functions over Q
def poly_mul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return out


def poly_trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def one_minus_t(a):
    """The polynomial 1 - t^a."""
    out = [Fr(0)] * (a + 1)
    out[0], out[a] = Fr(1), Fr(-1)
    return out


def poly_divmod(num, den):
    """Quotient and remainder of polynomials over Q (lowest degree first), den nonzero."""
    num, den = [Fr(x) for x in num], poly_trim([Fr(x) for x in den])
    dn = len(den) - 1
    lead = den[-1]
    if len(num) - 1 < dn:
        return [Fr(0)], poly_trim(num)
    q = [Fr(0)] * (len(num) - dn)
    r = list(num)
    for i in range(len(num) - 1, dn - 1, -1):
        c = r[i] / lead
        q[i - dn] = c
        if c:
            for j, d in enumerate(den):
                r[i - dn + j] -= c * d
    return poly_trim(q), poly_trim(r[:dn] or [Fr(0)])


def expand(num, den, n):
    """The coefficients t^0 ... t^n of num/den, den[0] != 0."""
    d0 = Fr(den[0])
    out = []
    for k in range(n + 1):
        s = Fr(num[k]) if k < len(num) else Fr(0)
        for j in range(1, min(k, len(den) - 1) + 1):
            if den[j]:
                s -= den[j] * out[k - j]
        out.append(s / d0)
    return out
