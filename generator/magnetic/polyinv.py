"""Polynomials in the partners of a level, their invariants under a group of unitary operators, and the real forms that
an antiunitary operator picks among them (magnetic/CONVENTIONS.md section 35.3, magnetic-double/CONVENTIONS.md section
45.4): exact, in one cyclotomic field (lc_field.Field) per computation.

A polynomial in d variables x_1, ..., x_d is a dict {exponent tuple: element of the field}.  It is a ket of the symmetric
power: an operator with matrix M acts on it by the substitution x_mu -> sum_nu x_nu M[nu][mu] (the partner law), an
antiunitary one, U K, by conjugating the coefficients and then substituting with U.  The Fischer product of two
polynomials is sum conj(p_a) q_a a! prod_mu w_mu^(a_mu), the weights w_mu those of the variables (1 for orthonormal
partners; i! (2J - i)! for the kets X_i = u^i v^(2J-i) of the binary forms).

The real forms.  An antiunitary operator sigma that maps an invariant ring onto itself with sigma^2 = 1 on it fixes a
real form: the invariants f with sigma f = f, whose real dimension in each degree is the complex dimension of the
invariants (Galois descent).  Its generators are chosen in each degree as the reduced row echelon basis over R of the
fixed vectors of a sigma-stable space, by the real and imaginary parts of their coordinates in a given order: the
first nonzero coordinate of each is then 1 or i times a positive number (the phase form)."""
import functools
from fractions import Fraction as Fr
from math import factorial

from . import lc_field as LF


# ---------------------------------------------------------------- monomials and polynomials
@functools.lru_cache(maxsize=None)
def monomials(d, n):
    """The exponent tuples of degree n in d variables, in descending lexicographic order."""
    if d == 1:
        return ((n,),)
    out = []
    for a in range(n, -1, -1):
        for rest in monomials(d - 1, n - a):
            out.append((a,) + rest)
    return tuple(out)


def padd(F, p, q, c=None):
    """p + c q (c a field element, default 1), a new dict."""
    out = dict(p)
    for k, v in q.items():
        w = v if c is None else c * v
        if w.is_zero():
            continue
        s = out.get(k)
        s = w if s is None else s + w
        if s.is_zero():
            out.pop(k, None)
        else:
            out[k] = s
    return out


def pscale(p, c):
    if c.is_zero():
        return {}
    return {k: v * c for k, v in p.items()}


def pmul(F, p, q):
    out = {}
    for ka, va in p.items():
        for kb, vb in q.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            w = va * vb
            s = out.get(k)
            out[k] = w if s is None else s + w
    return {k: v for k, v in out.items() if not v.is_zero()}


def pconj(p):
    return {k: v.conjugate() for k, v in p.items()}


def pdegree(p):
    return sum(next(iter(p))) if p else None


def weight(a, w=None):
    """The Fischer weight a! prod w_mu^(a_mu) of the monomial a."""
    out = 1
    for mu, e in enumerate(a):
        out *= factorial(e) * (1 if w is None else w[mu] ** e)
    return out


def fischer(F, p, q, w=None):
    s = F.zero
    small, big = (p, q) if len(p) <= len(q) else (q, p)
    for k, v in small.items():
        u = big.get(k)
        if u is not None:
            if small is p:
                s = s + v.conjugate() * u * weight(k, w)
            else:
                s = s + u.conjugate() * v * weight(k, w)
    return s


# ---------------------------------------------------------------- operators
class Operator:
    """The substitution x_mu -> sum_nu x_nu M[nu][mu] on polynomials, after conjugating the coefficients when
    `anti`; the images of the monomials cached."""

    def __init__(self, F, M, anti=False):
        self.F, self.M, self.anti = F, M, anti
        d = len(M)
        self.d = d
        self.lin = [{tuple(1 if t == nu else 0 for t in range(d)): M[nu][mu] for nu in range(d)
                     if not M[nu][mu].is_zero()} for mu in range(d)]
        self.monomial = all(len(L) == 1 for L in self.lin)
        self.diagonal = self.monomial and all(next(iter(self.lin[mu])) == tuple(1 if t == mu else 0 for t in range(d))
                                              for mu in range(d))
        self._pow = {}
        self._img = {}

    def power(self, mu, k):
        key = (mu, k)
        r = self._pow.get(key)
        if r is None:
            if k == 0:
                r = {(0,) * self.d: self.F.one}
            else:
                r = pmul(self.F, self.power(mu, k - 1), self.lin[mu])
            self._pow[key] = r
        return r

    def image(self, a):
        """The image of the monomial x^a (coefficient 1)."""
        r = self._img.get(a)
        if r is None:
            if self.monomial:
                c = self.F.one
                k = [0] * self.d
                for mu, e in enumerate(a):
                    if e:
                        (key, v), = self.lin[mu].items()
                        nu = key.index(1)
                        k[nu] += e
                        for _ in range(e):
                            c = c * v
                r = {tuple(k): c}
            else:
                r = {(0,) * self.d: self.F.one}
                for mu, e in enumerate(a):
                    if e:
                        r = pmul(self.F, r, self.power(mu, e))
            self._img[a] = r
        return r

    def __call__(self, p):
        out = {}
        for k, v in p.items():
            if self.anti:
                v = v.conjugate()
            for kk, vv in self.image(k).items():
                w = v * vv
                s = out.get(kk)
                out[kk] = w if s is None else s + w
        return {k: v for k, v in out.items() if not v.is_zero()}


# ---------------------------------------------------------------- linear algebra on polynomial spaces
def to_vector(F, p, index):
    v = [F.zero] * len(index)
    for k, c in p.items():
        v[index[k]] = c
    return v


def from_vector(v, mons):
    return {m: c for m, c in zip(mons, v) if not c.is_zero()}


def nullspace(F, rows, n):
    ech = LF.Echelon(n)
    for r in rows:
        ech.add(r)
    piv = sorted(ech.rows)
    free = [k for k in range(n) if k not in ech.rows]
    out = []
    for f in free:
        v = [F.zero] * n
        v[f] = F.one
        for p in piv:
            c = ech.rows[p][f]
            if not c.is_zero():
                v[p] = -c
        out.append(v)
    return out


def invariants(F, d, n, ops, chi=None):
    """A basis over C of the polynomials of degree n with g f = chi(g) f (chi None: f) for the unitary operators `ops`
    (Operator, not anti), each value chi[i] for ops[i]: the reduced echelon basis in descending lexicographic order of
    the monomials."""
    mons = list(monomials(d, n))
    allowed = mons
    rest = []
    for i, g in enumerate(ops):
        c = F.one if chi is None else chi[i]
        if g.diagonal:
            keep = []
            for a in allowed:
                (_, v), = g.image(a).items()
                if v == c:
                    keep.append(a)
            allowed = keep
        else:
            rest.append((g, c))
    if not allowed:
        return []
    col = {a: j for j, a in enumerate(allowed)}
    rows = {}
    for g, c in rest:
        acc = {}
        for j, a in enumerate(allowed):
            for k, v in g.image(a).items():
                acc.setdefault(k, {})
                acc[k][j] = acc[k].get(j, F.zero) + v
            acc.setdefault(a, {})
            acc[a][j] = acc[a].get(j, F.zero) - c
        for k, ent in acc.items():
            r = [F.zero] * len(allowed)
            for j, v in ent.items():
                r[j] = v
            if any(not x.is_zero() for x in r):
                rows.setdefault(len(rows), r)
    basis = nullspace(F, list(rows.values()), len(allowed))
    # reduced echelon in the order of the monomials (descending lexicographic): the rows of the span's echelon form
    ech = LF.Echelon(len(allowed))
    for v in basis:
        ech.add(v)
    return [from_vector(v, allowed) for v in ech.basis()]


# ---------------------------------------------------------------- real structure
def re_im(x):
    return x.real(), x.imag()


def coordinates(F, vectors, basis_pivots):
    """The coordinates of polynomials in a basis given by its pivots (each basis vector 1 at its own pivot and 0 at the
    others'): the values at the pivots."""
    return [[v.get(p, F.zero) for p in basis_pivots] for v in vectors]


def solve_in_basis(F, vec, basis, w=None):
    """The coordinates c with vec = sum c_j basis_j, by the Fischer Gram matrix (the basis independent); the function
    raises unless the combination gives vec back."""
    m = len(basis)
    G = [[fischer(F, basis[i], basis[j], w) for j in range(m)] for i in range(m)]
    rhs = [fischer(F, basis[i], vec, w) for i in range(m)]
    # Gaussian elimination
    A = [G[i] + [rhs[i]] for i in range(m)]
    for c in range(m):
        p = next(r for r in range(c, m) if not A[r][c].is_zero())
        A[c], A[p] = A[p], A[c]
        inv = A[c][c].inverse()
        A[c] = [x * inv for x in A[c]]
        for r in range(m):
            if r != c and not A[r][c].is_zero():
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    x = [A[i][m] for i in range(m)]
    back = {}
    for c, b in zip(x, basis):
        back = padd(F, back, b, c)
    if back != {k: v for k, v in vec.items() if not v.is_zero()}:
        raise AssertionError("a polynomial outside the span")
    return x


def fixed_real(F, S):
    """The real solutions c of S conj(c) = c, S an m x m matrix (sigma(b_j) = sum_k S[k][j] b_k): a basis over R, each
    c a list of field elements."""
    m = len(S)
    A = [[S[k][j].real() for j in range(m)] for k in range(m)]
    B = [[S[k][j].imag() for j in range(m)] for k in range(m)]
    rows = []
    for k in range(m):
        # A p + B q - p = 0 ; B p - A q - q = 0
        rows.append([A[k][j] - (F.one if j == k else F.zero) for j in range(m)] + [B[k][j] for j in range(m)])
        rows.append([B[k][j] for j in range(m)] + [-A[k][j] - (F.one if j == k else F.zero) for j in range(m)])
    out = []
    for v in nullspace(F, rows, 2 * m):
        out.append([v[j] + v[m + j] * F.i for j in range(m)])
    return out


def real_echelon(F, coords):
    """The reduced row echelon basis over R of the real span of complex coordinate vectors, by the real and imaginary
    parts of each coordinate in order: each result's first nonzero coordinate is 1, or i times a positive number when
    its real part is 0."""
    if not coords:
        return []
    n = len(coords[0])
    ech = LF.Echelon(2 * n)
    for c in coords:
        ech.add([t for x in c for t in re_im(x)])
    out = []
    for r in ech.basis():
        out.append([r[2 * j] + r[2 * j + 1] * F.i for j in range(n)])
    return out


def sigma_matrix(F, basis, sigma, w=None):
    """S with sigma(basis_j) = sum_k S[k][j] basis_k (sigma antilinear, mapping the span onto itself)."""
    m = len(basis)
    cols = [solve_in_basis(F, sigma(b), basis, w) for b in basis]
    return [[cols[j][k] for j in range(m)] for k in range(m)]


def fixed_combinations(F, basis, sigma, w=None):
    """The real fixed vectors of sigma on the span of `basis` (sigma maps it onto itself, an involution), as
    combinations of the basis: the reduced row echelon basis over R of their coordinates in the basis (real_echelon)."""
    if not basis:
        return []
    S = sigma_matrix(F, basis, sigma, w)
    sols = fixed_real(F, S)
    if len(sols) != len(basis):
        raise AssertionError("sigma fixes a real space of dimension %d in a span of dimension %d (no real form)"
                             % (len(sols), len(basis)))
    return real_echelon(F, sols)


def combine(F, coeffs, basis):
    out = {}
    for c, b in zip(coeffs, basis):
        if not c.is_zero():
            out = padd(F, out, b, c)
    return out


def quaternionic_pairs(F, basis, sigma, w=None):
    """A basis of pairs (f, sigma f) of the span of `basis`, on which sigma^2 = -1: the first member of each pair is the
    next basis vector outside the span of the pairs before it.  Returns the coordinates of the first members in the
    basis."""
    m = len(basis)
    if m % 2:
        raise AssertionError("sigma^2 = -1 on a span of odd dimension %d" % m)
    S = sigma_matrix(F, basis, sigma, w)
    ech = LF.Echelon(m)
    firsts = []
    for j in range(m):
        e = [F.one if k == j else F.zero for k in range(m)]
        if ech.add(list(e)):
            s = [S[k][j] for k in range(m)]
            if not ech.add(s):
                raise AssertionError("sigma f is a multiple of f where sigma^2 = -1")
            firsts.append(e)
        if ech.rank() == m:
            break
    return firsts
