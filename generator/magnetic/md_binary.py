"""The binary forms of a magnetic double group 2M (magnetic-double/CONVENTIONS.md section 45.4): the real form that its
antiunitary half fixes in the ring of its unitary half 2H (volume II, double/CONVENTIONS.md section 26.4).

A binary form f = sum c_i u^i v^(n-i) is a ket of D^(n/2) (the e-coordinates of section 26.3).  An element of 2H with
SU(2) part U acts on it as in volume II, by the substitution with U^dagger (u -> conj(U_11) u + conj(U_12) v,
v -> U_21 u + U_22 v ... the partner law of the kets u, v); time reversal by f(u, v) -> conj(f)(v, -u), the rule of
section 41.1 on u and v extended to their products; the antiunitary element (x, 1) as Theta after x.  On the invariant
forms of 2H the antiunitary elements act as one antilinear involution sigma (a^2 lies in 2H), whatever the element of
the coset, and sigma fixes a real form of volume II's ring, of the same Hilbert series (Galois descent).

The forms of volume II are in the frame of the record of 2H.  In magnetic type III the element (U, e) of that record is
the element (V U V^-1, e) of 2G (section 40.4), V a lift of the frame F; the label x of the representative acts on the
forms of 2H's record as V^-1 U_x V.  Where 2H acts irreducibly on u, v, V is fixed up to a scalar by that intertwining,
which is all that V^-1 U_x V needs; otherwise (2H cyclic) V is the lift of F, computed exactly from its angle and axis."""
import cmath
import math
from fractions import Fraction as Fr

from ..exact.cyclo import Cyc
from . import lc_field as LF
from . import level_couplings as LC
from . import polyinv as PI

# u, v: the variables 0, 1; a binary key i is the monomial u^i v^(n-i)
THETA = [[0, -1], [1, 0]]


def key_of(i, n):
    return (int(i), n - int(i))


def binary_poly(F, poly, n):
    return {key_of(i, n): F.exact(v) for i, v in poly.items()}


def binary_json(p):
    return {str(k[0]): v.to_json() for k, v in sorted(p.items(), key=lambda kv: -kv[0][0])}


def su2_of(F, rec, k):
    """The SU(2) part U of the element k of a record of volume II: the transpose of its `matrix`."""
    return LF.transpose(LC.mat(F, rec["elements"]["items"][k]["matrix"]))


def ket_operator(F, U):
    """The substitution of volume II's action on forms: the matrix U^dagger in the partner law."""
    return PI.Operator(F, LF.dagger(U))


def theta_operator(F):
    return PI.Operator(F, [[F.int(x) for x in row] for row in THETA], anti=True)


def field_of(*objs, extra=()):
    acc = {4, 8}
    for o in objs:
        LC.conductors(o, acc)
    acc.update(extra)
    return math.lcm(*acc)


# ---------------------------------------------------------------- the frame
def _rotation_float(U):
    P = [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]

    def mm(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    Ud = [[U[j][i].conjugate() for j in range(2)] for i in range(2)]
    return [[(0.5 * sum(mm(mm(mm(P[i], U), P[j]), Ud)[k][k] for k in range(2))).real for j in range(3)]
            for i in range(3)]


def exact_lift(F, frame):
    """An exact SU(2) matrix V with R(V) = F (either sign), the rotation F of angle theta < pi: w = cos(theta/2) from the
    angle, then the axis by the antisymmetric part of F (dcoreps._lift, in exact arithmetic)."""
    R = [[F.exact(x) for x in row] for row in frame]
    Rf = [[x.to_complex().real for x in row] for row in R]
    tr = Rf[0][0] + Rf[1][1] + Rf[2][2]
    c = max(-1.0, min(1.0, (tr - 1) / 2))
    theta = math.acos(c) / math.pi                  # theta / pi
    q = Fr(theta).limit_denominator(96)
    if abs(float(q) - theta) > 1e-9 or q == 1:
        raise NotImplementedError("the frame's angle %r" % theta)
    # w = cos(pi q / 2) = (zeta_4n^k + zeta_4n^-k) / 2 with q = k/n
    n, k = q.denominator, q.numerator
    w = (F.zeta(4 * n, k) + F.zeta(4 * n, -k)) * Fr(1, 2)
    if not (w * w * 4 - (R[0][0] + R[1][1] + R[2][2] + F.one)).is_zero():
        raise AssertionError("the half-angle of the frame")
    inv4w = (w * 4).inverse()
    x = (R[2][1] - R[1][2]) * inv4w
    y = (R[0][2] - R[2][0]) * inv4w
    z = (R[1][0] - R[0][1]) * inv4w
    i = F.i
    for s in (1, -1):
        V = [[w - i * z * s, -(i * x * s) - y * s], [-(i * x * s) + y * s, w + i * z * s]]
        Vf = [[e.to_complex() for e in row] for row in V]
        Rv = _rotation_float(Vf)
        if all(abs(Rv[a][b] - Rf[a][b]) < 1e-9 for a in range(3) for b in range(3)):
            return V
    raise AssertionError("no lift of the frame")


def frame_transport(F, H2, G2, phi, frame):
    """W with U_G(phi(k)) = W U_H(k) W^-1 for every element k of the record of 2H (exact; up to a scalar where 2H acts
    irreducibly on u, v): the intertwiner of 2H's elements and their images, or the exact lift of the frame."""
    UH = [su2_of(F, H2, k) for k in range(len(phi))]
    UG = [su2_of(F, G2, phi[k]) for k in range(len(phi))]
    rows = []
    for A, B in zip(UG, UH):
        # A W - W B = 0, W = [[w0, w1], [w2, w3]]
        for r in range(2):
            for c in range(2):
                row = [F.zero] * 4
                for t in range(2):
                    row[2 * t + c] = row[2 * t + c] + A[r][t]          # A[r][t] W[t][c]
                    row[2 * r + t] = row[2 * r + t] - B[t][c]          # W[r][t] B[t][c]
                rows.append(row)
    sols = PI.nullspace(F, rows, 4)
    if len(sols) == 1:
        s = sols[0]
        W = [[s[0], s[1]], [s[2], s[3]]]
    else:
        W = exact_lift(F, frame)
    Wi = inv2(W)
    for A, B in zip(UG, UH):
        if not LF.mat_equal(A, LF.mat_mul(LF.mat_mul(W, B), Wi)):
            raise AssertionError("the frame does not carry 2H onto its image in 2G")
    return W


def inv2(W):
    det = W[0][0] * W[1][1] - W[0][1] * W[1][0]
    di = det.inverse()
    return [[W[1][1] * di, -W[0][1] * di], [-W[1][0] * di, W[0][0] * di]]


# ---------------------------------------------------------------- the group on the forms of 2H
class Binary:
    """2M acting on the binary forms of the record of 2H: the unitary operators of 2H's elements and the antiunitary
    sigma of the representative, all in one field."""

    def __init__(self, rec, extra_conductors=()):
        g = rec["group"]
        self.rec = rec
        self.grey = g["magnetic_type"] == "II"
        self.G2 = LC.record_of(g["G"])
        self.H2 = self.G2 if self.grey else LC.record_of(g["H"])
        self.Gstem = LC.split(g["G"])[1]
        self.Hstem = self.Gstem if self.grey else LC.split(g["H"])[1]
        self.M3 = LC.record_of(g["cover_of"])
        frame = None if self.grey else self.M3["frame"]["matrix"]
        L = field_of(self.H2["elements"]["items"], self.G2["elements"]["items"], frame or [],
                     self.H2.get("invariants", {}), extra=extra_conductors)
        self.F = F = LF.Field(L)
        n = len(self.H2["elements"]["items"])
        self.n = n
        self.UH = [su2_of(F, self.H2, k) for k in range(n)]
        if self.grey:
            self.Ux = [[F.one, F.zero], [F.zero, F.one]]
            self.x = self.G2["elements"]["identity_index"]
        else:
            self.x = rec["representative"]
            Ux = su2_of(F, self.G2, self.x)
            W = frame_transport(F, self.H2, self.G2, rec["monomorphism"]["map"], frame)
            self.Ux = LF.mat_mul(LF.mat_mul(inv2(W), Ux), W)
        # the operators of a generating set of 2H; x must normalize 2H
        self.ops = [ket_operator(F, U) for U in self.UH]
        keys = {self._key(U) for U in self.UH}
        Xi = inv2(self.Ux)
        for U in self.UH:
            if self._key(LF.mat_mul(LF.mat_mul(self.Ux, U), Xi)) not in keys:
                raise AssertionError("%s: the representative does not normalize 2H" % g["symbol"])
        self.X = ket_operator(F, self.Ux)
        self.Theta = theta_operator(F)
        self.gens = self._generators()

    @staticmethod
    def _key(U):
        return tuple(x for row in U for x in row)

    def _generators(self):
        """A generating set of 2H's image on u, v (greedy, diagonal elements first)."""
        F = self.F
        one = (F.one, F.zero, F.zero, F.one)
        order = sorted(range(self.n), key=lambda k: (0 if self.ops[k].diagonal else 1, k))
        reached = {one}
        gens = []
        total = len({self._key(U) for U in self.UH})
        for k in order:
            if self._key(self.UH[k]) in reached:
                continue
            gens.append(k)
            frontier = [U for U in [[[F.one, F.zero], [F.zero, F.one]]]]
            seen = {one: frontier[0]}
            while frontier:
                new = []
                for A in frontier:
                    for j in gens:
                        B = LF.mat_mul(A, self.UH[j])
                        kb = self._key(B)
                        if kb not in seen:
                            seen[kb] = B
                            new.append(B)
                frontier = new
            reached = set(seen)
            if len(reached) == total:
                break
        return gens

    def sigma(self, p):
        """a f = Theta(x f)."""
        return self.Theta(self.X(p))

    def is_invariant(self, p):
        return all(self.ops[k](p) == p for k in self.gens)
