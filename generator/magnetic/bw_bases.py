"""The symmetry-adapted bases of a finite group of magnetic type III, adapted to its representative a = Theta g
(magnetic/CONVENTIONS.md section 32.4, magnetic-double/CONVENTIONS.md section 42.4): the fields `subduction_basis` and
`splitting[].blocks` of its record.

A copy of a corepresentation D of M = G(H) in D^(J,p) is a block of kets on which, where a function moves with the
points, every element acts by the matrices of level_couplings.corep_level (T(h) = D(h)^dagger, T(a) = U_a K): the
partner law on H and Theta g^-1 v = v U^*, D(a) = U K.  The copies are those of the bases of G (volume I, or volume II
at half-integer J), adapted to Theta, times one splitting matrix S for each corepresentation of G1' (route G):

    T^(h) S = S T_D(h) for h in H,        U^_a conj(S) = S U_D(a),

T^ and U^_a the matrices of G1' on the copy (BW.hat_T, BW.hat_Ua), T_D and U_D those of the terms of its restriction
to M.  S is fixed by the forms of magnetic/CONVENTIONS.md section 38.1 on its column 1, and each copy E S is then
multiplied by the sign that puts the first nonzero coefficient of its partner 1, in the order of the components of
the record of G (ascending m in an exceptional group, |m| and then +m before -m in an axial one), in the phase form of
section 14.  Every value is exact, in one cyclotomic field per record (lc_field).

The record of M is the one being built (a dict); the records of G, H, G1' (and in magnetic-double of M in volume III)
are read through its pointers and names."""
import functools
from fractions import Fraction as Fr
from math import factorial, lcm

from .. import names
from ..exact.cyclo import Cyc
from . import level_couplings as LC
from . import lc_field as LF
from . import bw_scale as BSC
from . import pointer

# the J of the copies that a record holds: J <= 10 at the parity (-1)^J (magnetic), 2J <= 21 at p = +1
# (magnetic-double)
J_ENUMERATED = 10
TWOJ_ENUMERATED = 21


def F_(twoJ, i):
    return factorial(twoJ - i) * factorial(i)


def col(E, mu):
    return [row[mu] for row in E]


def hstack(*Ms):
    return [sum((list(M[r]) for M in Ms), []) for r in range(len(Ms[0]))]


def block_diag_list(Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = LF.block_diag(out, M)
    return out


def fip(F, twoJ, a, b):
    """<a|b> = sum conj(a_i) b_i F_i on e-coordinates (rows m = J..-J)."""
    s = F.zero
    for i, (x, y) in enumerate(zip(a, b)):
        if not x.is_zero() and not y.is_zero():
            s = s + x.conjugate() * y * F_(twoJ, i)
    return s


def gram(F, twoJ, E):
    d = len(E[0])
    return [[fip(F, twoJ, col(E, i), col(E, j)) for j in range(d)] for i in range(d)]


def is_scalar(M):
    n = len(M)
    return all((M[i][j].is_zero() if i != j else M[i][i] == M[0][0]) for i in range(n) for j in range(n))


def phase_sign(x):
    """+1 when x has a positive real part, or is i times a positive number; -1 otherwise (x nonzero)."""
    re = x.real()
    if not re.is_zero():
        return 1 if re.positive() else -1
    return 1 if x.imag().positive() else -1


def component_rows(twoJ, axial):
    """The rows i (m = J - i) of the kets in the order of the components of the record of G (rotation/CONVENTIONS.md
    sections 14.1 and 14.4): ascending m in an exceptional group, |m| ascending and +m before -m in an axial one."""
    if not axial:
        return list(reversed(range(twoJ + 1)))
    out = []
    for twoabs in range(twoJ % 2, twoJ + 1, 2):
        for twom in ((twoabs, -twoabs) if twoabs else (0,)):
            out.append((twoJ - twom) // 2)
    return out


def closure_gens(mul, elems, e):
    """A greedy generating set of the subgroup elems (indices), with the product mul."""
    span, gens = {e}, []
    for i in elems:
        if i in span:
            continue
        gens.append(i)
        frontier = list(span)
        while frontier:
            new = []
            for s in frontier:
                for g in gens:
                    p = mul(s, g)
                    if p not in span:
                        span.add(p)
                        new.append(p)
            frontier = new
        if len(span) == len(elems):
            break
    return gens


def force_field(G, L):
    """Put a level_couplings.Group in Q(zeta_L), L a multiple of its own conductor."""
    if G.F.L == L:
        return
    if L % G.L:
        raise AssertionError("%s: the field %d does not hold Q(zeta_%d)" % (G.stem, L, G.L))
    G.L = L
    G.F = F = LF.Field(L)
    items = G.Grec["elements"]["items"]
    if G.double:
        G._su2 = [LF.transpose(LC.mat(F, it["matrix"])) for it in items]
    else:
        ditems = G.dbl["elements"]["items"]
        G._su2 = [LF.transpose(LC.mat(F, ditems[2 * x]["matrix"])) for x in range(G.n)]
    G.__dict__.pop("rot_irreps", None)
    G.blocks.cache_clear()


def field_lcm(*objs):
    acc = {4}
    for o in objs:
        LC.conductors(o, acc)
    return lcm(*acc)


# ---------------------------------------------------------------- the group and its gray partner
class BW:
    """A finite record of magnetic type III, M = G(H) (or 2G(2H)), with the gray record over the same G (G1', 2G1'),
    in one field.  `rec` is the record of M being built."""

    def __init__(self, catalogue, stem, rec):
        self.cat, self.stem, self.rec = catalogue, stem, rec
        self.double = catalogue == "magnetic-double"
        g = rec["group"]
        if g["magnetic_type"] != "III":
            raise AssertionError("%s: not of magnetic type III" % stem)
        self.Gstem = LC.split(g["G"])[1]
        self.gray_stem = "%s-1p" % self.Gstem
        self.gray_rec = LC._read(catalogue, self.gray_stem)
        self.G = LC.Group(catalogue, stem, rec)
        self.Gg = LC.Group(catalogue, self.gray_stem, self.gray_rec)
        extra = [rec, self.gray_rec, self.G.rot, self.G.dbl.get("subduction_basis", {}),
                 self.G.dbl["character_table"], self.G.Hrec["character_table"]]
        for cr in self.gray_rec["corepresentations"]:
            if isinstance(cr.get("N"), str):
                extra.append(LC.resolve(cr["N"]))
        if self.double:
            for cr in LC.resolve(rec["vector_corepresentations"]):
                if isinstance(cr.get("N"), str):
                    extra.append(LC.resolve(cr["N"]))
            self.v3 = LC._read("magnetic", LC.split(g["cover_of"])[1])
            extra.append(self.v3["corepresentations"])
            v3g = LC._read("magnetic", "%s-1p" % LC.split(self.G.dbl["group"]["cover_of"])[1])
            for cr in v3g["corepresentations"]:
                if isinstance(cr.get("N"), str):
                    extra.append(LC.resolve(cr["N"]))
        self.L = lcm(self.G.L, self.Gg.L, field_lcm(*extra))
        force_field(self.G, self.L)
        force_field(self.Gg, self.L)
        self.F = self.G.F
        self.ga = self.G.elems[self.G.a][0]          # the label of the representative in G (or 2G)
        self.Hgens = closure_gens(lambda u, v: self.G.table[u][v], list(self.G.H), self.G.e)
        self.n = self.G.n
        # the order of the components of the record of G (volume I) and of 2G (volume II): axial or exceptional
        self.axial = self.G.rot["subduction_basis"]["status"] == "closed-form"
        self.axial_spinor = self.double and self.G.dbl["subduction_basis"]["status"] == "closed-form"

    # -- kets
    def theta_matrix(self, twoJ):
        F = self.F
        n = twoJ
        Th = LF.zeros(F, n + 1, n + 1)
        for c in range(n + 1):
            twom = n - 2 * c
            s = (-1) ** ((n - twom) // 2) if twoJ % 2 else (-1) ** (twom // 2)
            Th[n - c][c] = F.int(s)
        return Th

    @functools.lru_cache(maxsize=None)
    def ket_unitary(self, u, twoJ, p):
        D = LC.mono_action(self.F, self.G.su2(u), twoJ)
        if self.G.det[u] == -1 and p == -1:
            D = LF.scale(D, -1)
        return D

    def ket_anti(self, u, twoJ, p):
        """U of the antiunitary element over u: U K."""
        return LF.mat_mul(self.theta_matrix(twoJ), LF.conj(self.ket_unitary(u, twoJ, p)))

    # -- irreps of G (vector: the record of G in volume I; spinor: that of 2G in volume II)
    @functools.lru_cache(maxsize=None)
    def g_irrep(self, gid, spinor=False):
        rec = self.G.dbl if spinor else self.G.rot
        x = LC.irrep_entry(rec, gid)
        return [LC.mat(self.F, m) for m in x["matrices"]["by_element"]]

    def g_index(self, u, spinor):
        """The index in the record of the irreps for the element u of G.elems' unitary table."""
        if self.double and not spinor:
            return self.G.base[u]
        return u

    # -- the corepresentations of G1' on a copy of volumes I and II
    def gray_coreps(self, spinor):
        """[(first id, case, ids, d_hat, entry, spinor)] of G1' (vector: the gray record of magnetic, read through the
        pointer of a magnetic-double record; spinor: the gray record of magnetic-double)."""
        if spinor:
            crs = self.gray_rec["corepresentations"]
        elif self.double:
            crs = LC.resolve(self.gray_rec["vector_corepresentations"])
        else:
            crs = self.gray_rec["corepresentations"]
        out = []
        for cr in crs:
            gid = cr["irrep"]
            rec = self.G.dbl if spinor else self.G.rot
            d = LC.irrep_entry(rec, gid)["dim"]
            if cr["case"] == "a":
                out.append((gid, "a", (gid,), d, cr, spinor))
            elif cr["case"] == "b":
                out.append((gid, "b", (gid, gid), 2 * d, cr, spinor))
            else:
                out.append((gid, "c", (gid, cr["partner"]), 2 * d, cr, spinor))
        return out

    def gray_N(self, cr, d):
        Nf = cr["N"]
        if isinstance(Nf, str):
            return self.G.N_from_block(Nf, d)
        return LF.scale(LC.mat(self.F, Nf["matrix"]), 1 / LC.rational_sqrt(self.F.exact(Nf["N"]).as_fraction()))

    def hat_T(self, gc, u):
        """T of G1' on a copy at the unitary element u: D(u)^dagger, block-diagonal over the irreps of the copy."""
        gid, case, ids, dh, cr, spinor = gc
        return block_diag_list([LF.dagger(self.g_irrep(i, spinor)[self.g_index(u, spinor)]) for i in ids])

    def hat_UTheta(self, gc, twoJ):
        """U of Theta on a copy of G1' (Theta conj(E) = E U)."""
        gid, case, ids, dh, cr, spinor = gc
        F = self.F
        if case == "a":
            return self.gray_N(cr, dh)
        d = dh // 2
        U = LF.zeros(F, dh, dh)
        if case == "b":
            N = self.gray_N(cr, d)
            for r in range(d):
                for c in range(d):
                    U[r][d + c] = N[r][c]
                    U[d + r][c] = -N[r][c]
            return U
        s = F.int((-1) ** (twoJ % 2))
        for r in range(d):
            U[d + r][r] = F.one
            U[r][d + r] = s
        return U

    def hat_Ua(self, gc, twoJ):
        """U of the representative a = Theta g_a on a copy of G1': U_Theta conj(T(g_a))."""
        return LF.mat_mul(self.hat_UTheta(gc, twoJ), LF.conj(self.hat_T(gc, self.ga)))

    # -- the corepresentations of M (the record's), as levels
    def m_coreps(self, spinor):
        if spinor or not self.double:
            return self.rec["corepresentations"]
        return self.v3["corepresentations"]

    def m_splitting(self, spinor):
        if spinor or not self.double:
            return self.rec["splitting"]
        return self.v3["splitting"]

    def m_level(self, cr, spinor):
        """level_couplings.Level of a corepresentation of M; the vector corepresentations of a magnetic-double record
        on the elements of 2M, E-bar acting as 1."""
        if spinor or not self.double:
            return LC.corep_level(self.G, cr)
        return self._vector_level(cr)

    def _vector_level(self, cr):
        """The vector corepresentation of M on the elements of 2M: the matrices of volume III's record of M at the
        base element."""
        G = self.G
        F = self.F
        Hrec3 = LC._read("rotation", LC.split(self.v3["group"]["H"])[1])
        D = [LC.mat(F, m) for m in LC.irrep_entry(Hrec3, cr["irrep"])["matrices"]["by_element"]]
        emb = [e for e in self.G.rot["subduction_embeddings"]["embeddings"] if e["id"] == self.v3["group"]["node"]]
        hmap3 = list(emb[0]["monomorphism"]["map"])
        hinv3 = {x: h for h, x in enumerate(hmap3)}
        case = cr["case"]
        d = len(D[0])
        ua = G.elems[G.a][0]
        base = G.base
        a2 = base[G.table[ua][ua]]
        rot_mt = self.G.rot["elements"]["multiplication_table"]
        rinv = [next(j for j in range(len(rot_mt)) if rot_mt[i][j] == 0) for i in range(len(rot_mt))]
        Mh = {}
        for u in G.H:
            b = base[u]
            Dh = D[hinv3[b]]
            if case == "a":
                Mh[u] = Dh
            elif case == "b":
                Mh[u] = LF.block_diag(Dh, Dh)
            else:
                c = rot_mt[rot_mt[base[ua]][b]][rinv[base[ua]]]
                Mh[u] = LF.block_diag(Dh, LF.conj(D[hinv3[c]]))
        if case in ("a", "b"):
            Nf = cr["N"]
            Nm = LF.scale(LC.mat(F, Nf["matrix"]), 1 / LC.rational_sqrt(F.exact(Nf["N"]).as_fraction()))
        if case == "a":
            Ua = LF.conj(Nm)
        elif case == "b":
            Ua = LF.zeros(F, 2 * d, 2 * d)
            Nc = LF.conj(Nm)
            for r in range(d):
                for c in range(d):
                    Ua[r][d + c] = Nc[r][c]
                    Ua[d + r][c] = -Nc[r][c]
        else:
            Ua = LF.zeros(F, 2 * d, 2 * d)
            Dd = LF.dagger(D[hinv3[a2]])
            for r in range(d):
                for c in range(d):
                    Ua[r][d + c] = Dd[r][c]
                Ua[d + r][r] = F.one
        return LC.Level(G, cr["irrep"], Mh, Ua, kind="corep", case=case, irrep=cr["irrep"],
                        partner=cr.get("partner"))


# ---------------------------------------------------------------- the splitting matrices
def real_solve(F, nrow, ncol, conds):
    """A basis of the solutions X (nrow x ncol) over R of R-linear conditions: conds is a list of functions X -> the
    residual matrix."""
    nunk = 2 * nrow * ncol
    basis_in = []
    for j in range(nunk):
        X = LF.zeros(F, nrow, ncol)
        r, c = divmod(j // 2, ncol)
        X[r][c] = F.one if j % 2 == 0 else F.i
        basis_in.append(X)
    outs = []
    for X in basis_in:
        res = []
        for f in conds:
            for row in f(X):
                res.extend(row)
        outs.append(res)
    rows = []
    for k in range(len(outs[0])):
        rre = [outs[j][k].real() for j in range(nunk)]
        rim = [outs[j][k].imag() for j in range(nunk)]
        if any(not x.is_zero() for x in rre):
            rows.append(rre)
        if any(not x.is_zero() for x in rim):
            rows.append(rim)
    sols = []
    for v in LC.nullspace(F, rows, nunk):
        X = LF.zeros(F, nrow, ncol)
        for j in range(nunk):
            if v[j].is_zero():
                continue
            r, c = divmod(j // 2, ncol)
            X[r][c] = X[r][c] + (v[j] if j % 2 == 0 else v[j] * F.i)
        sols.append(X)
    return sols


def lin_comb(F, coeffs, mats):
    out = LF.zeros(F, len(mats[0]), len(mats[0][0]))
    for c, M in zip(coeffs, mats):
        if c.is_zero():
            continue
        for r in range(len(M)):
            for k in range(len(M[0])):
                if not M[r][k].is_zero():
                    out[r][k] = out[r][k] + c * M[r][k]
    return out


def first_row(Xs, colidx):
    """The first row in which some solution has a nonzero entry in column colidx."""
    for r in range(len(Xs[0])):
        if any(not X[r][colidx].is_zero() for X in Xs):
            return r
    raise AssertionError("a zero column")


def choose(F, sols, case, dL, mult):
    """The splitting block of one corepresentation (all its copies) by the forms of magnetic/CONVENTIONS.md section
    38.1 on column 1: case (a) the first nonzero entry in the phase form; case (b) real and positive in the first
    nonzero row, column dL + 1 zero there; case (c) the first nonzero entry real and positive; case (a) twice (volume
    IV), column 1 from the reduced row echelon basis over R of the allowed columns 1 by rows in their real and
    imaginary parts, made orthogonal, each in the phase form."""
    if case == "a" and mult == 1:
        if len(sols) != 1:
            raise AssertionError("case (a): %d real solutions" % len(sols))
        X = sols[0]
        r = first_row(sols, 0)
        if phase_sign(X[r][0]) < 0:
            X = LF.scale(X, -1)
        return [X]
    if case == "c":
        if mult != 1 or len(sols) != 2:
            raise AssertionError("case (c): multiplicity %d, %d real solutions" % (mult, len(sols)))
        r = first_row(sols, 0)
        x1, x2 = sols[0][r][0], sols[1][r][0]
        i1, i2 = x1.imag(), x2.imag()
        if i2.is_zero():
            a, b = (F.one, F.zero) if i1.is_zero() else (F.zero, F.one)
        else:
            a, b = F.one, -(i1 / i2)
        X = lin_comb(F, [a, b], sols)
        if X[r][0].is_zero():
            X = sols[1]
        if not X[r][0].real().positive():
            X = LF.scale(X, -1)
        if not X[r][0].imag().is_zero() or X[r][0].is_zero():
            raise AssertionError("case (c): no real positive entry")
        return [X]
    if case == "b":
        if mult != 1 or len(sols) != 4:
            raise AssertionError("case (b): multiplicity %d, %d real solutions" % (mult, len(sols)))
        r = first_row(sols, 0)
        rows = [[S[r][0].imag() for S in sols], [S[r][dL].real() for S in sols], [S[r][dL].imag() for S in sols]]
        ns = LC.nullspace(F, rows, 4)
        if len(ns) != 1:
            raise AssertionError("case (b): %d solutions of the form" % len(ns))
        X = lin_comb(F, ns[0], sols)
        if X[r][0].is_zero():
            raise AssertionError("case (b): a zero entry")
        if not X[r][0].real().positive():
            X = LF.scale(X, -1)
        return [X]
    if case == "a" and mult == 2:
        if len(sols) != 2:
            raise AssertionError("case (a) twice: %d real solutions" % len(sols))
        n = len(sols[0])
        coords = []
        for S in sols:
            v = []
            for rr in range(n):
                v += [S[rr][0].real(), S[rr][0].imag()]
            coords.append(v)
        ech = LF.Echelon(2 * n)
        for v in coords:
            ech.add(v)
        M = [[coords[0][k], coords[1][k]] for k in range(2 * n)]
        out = []
        for row in ech.basis():
            eqs = [[M[k][0], M[k][1], -row[k]] for k in range(2 * n)]
            v = next(x for x in LC.nullspace(F, eqs, 3) if not x[2].is_zero())
            inv = v[2].inverse()
            out.append(lin_comb(F, [v[0] * inv, v[1] * inv], sols))
        W = []
        for X in out:
            Y = X
            for U in W:
                num = sum((U[r][0].conjugate() * Y[r][0] for r in range(n)), F.zero)
                den = sum((U[r][0].conjugate() * U[r][0] for r in range(n)), F.zero)
                f = num / den
                Y = [[Y[r][c] - f * U[r][c] for c in range(len(Y[0]))] for r in range(n)]
            W.append(Y)
        res = []
        for Y in W:
            r = first_row([Y], 0)
            if phase_sign(Y[r][0]) < 0:
                Y = LF.scale(Y, -1)
            res.append(Y)
        return res
    raise AssertionError("no rule for case %s with multiplicity %d" % (case, mult))


class Splitting:
    """The splitting matrices of one record, for the vector (spinor = False) or the spinor corepresentations: S[id] of
    each corepresentation of G1' (its first irrep's id) and blocks[id], [(corepresentation, copy, dim, case)] of its
    columns."""

    def __init__(self, bw, spinor):
        self.bw, self.spinor = bw, spinor
        F = bw.F
        G = bw.G
        self.levels = {cr["irrep"]: bw.m_level(cr, spinor) for cr in bw.m_coreps(spinor)}
        self.cases = {cr["irrep"]: cr["case"] for cr in bw.m_coreps(spinor)}
        self.terms = {e["irrep"]: [(t["corepresentation"], t["multiplicity"]) for t in e["terms"]]
                      for e in bw.m_splitting(spinor)}
        self.S = {}
        self.blocks = {}
        twoJ = 1 if spinor else 0
        for gc in bw.gray_coreps(spinor):
            gid, dh = gc[0], gc[3]
            Uah = bw.hat_Ua(gc, twoJ)
            parts, meta = [], []
            for cid, mult in self.terms[gid]:
                lv = self.levels[cid]
                D = lv.dim
                Ta = lv.T[G.a]
                conds = []
                for u in bw.Hgens:
                    Th_ = bw.hat_T(gc, u)
                    Td = lv.T[G.idx[(u, 0)]]
                    conds.append(lambda X, Th_=Th_, Td=Td: [[x - y for x, y in zip(r1, r2)] for r1, r2 in
                                                            zip(LF.mat_mul(Th_, X), LF.mat_mul(X, Td))])
                conds.append(lambda X, Ta=Ta: [[x - y for x, y in zip(r1, r2)] for r1, r2 in
                                               zip(LF.mat_mul(Uah, LF.conj(X)), LF.mat_mul(X, Ta))])
                sols = real_solve(F, dh, D, conds)
                case = self.cases[cid]
                dL = D if case == "a" else D // 2
                for k, X in enumerate(choose(F, sols, case, dL, mult)):
                    parts.append(X)
                    meta.append((cid, k + 1, D, case))
            S = hstack(*parts)
            self.S[gid] = S
            self.blocks[gid] = meta
            self.confirm(gc, S, meta)

    def confirm(self, gc, S, meta):
        bw = self.bw
        F = bw.F
        G = bw.G
        twoJ = 1 if self.spinor else 0
        Td = {u: block_diag_list([self.levels[c].T[G.idx[(u, 0)]] for c, _, _, _ in meta]) for u in G.H}
        Ua = block_diag_list([self.levels[c].T[G.a] for c, _, _, _ in meta])
        for u in G.H:
            if not LF.mat_equal(LF.mat_mul(bw.hat_T(gc, u), S), LF.mat_mul(S, Td[u])):
                raise AssertionError("%s: S of %s does not intertwine at %d" % (bw.stem, gc[0], u))
        if not LF.mat_equal(LF.mat_mul(bw.hat_Ua(gc, twoJ), LF.conj(S)), LF.mat_mul(S, Ua)):
            raise AssertionError("%s: S of %s is not adapted to a" % (bw.stem, gc[0]))
        SS = LF.mat_mul(LF.dagger(S), S)
        off = 0
        for c, k, D, case in meta:
            blk = [row[off:off + D] for row in SS[off:off + D]]
            if not is_scalar(blk):
                raise AssertionError("%s: S of %s: the copy %s is not orthonormal" % (bw.stem, gc[0], c))
            for r in range(len(SS)):
                for cc in range(off, off + D):
                    if (r < off or r >= off + D) and not SS[r][cc].is_zero():
                        raise AssertionError("%s: S of %s: copies not orthogonal" % (bw.stem, gc[0]))
            off += D
        if off != len(S):
            raise AssertionError("%s: S of %s is not square (%d of %d)" % (bw.stem, gc[0], off, len(S)))


# ---------------------------------------------------------------- the copies
def double_blocks(bw, twoJ):
    """The copies of the spinor irreps of 2G in D^(J,+) (volume II's record, 2J <= 21): dicts (irrep, kappa, E), each
    partner rescaled to the tot of partner 1."""
    F = bw.F
    out = []
    for b in bw.G.dbl["subduction_basis"]["enumerated"]["blocks"]:
        if b["twoJ"] != twoJ:
            continue
        d = b["dim"]
        E = LF.zeros(F, twoJ + 1, d)
        for v in b["vectors"]:
            mu = v["mu"] - 1
            fac = F.exact(v["factor"]) if "factor" in v else F.one
            for c in v["components"]:
                val = F.exact(c["e"]) if "e" in c else fac * Fr(c["q"][0], c["q"][1])
                E[(twoJ - c["twoM"]) // 2][mu] = val
        tots = [fip(F, twoJ, col(E, mu), col(E, mu)) for mu in range(d)]
        for mu in range(1, d):
            s = LC.rational_sqrt((tots[0] / tots[mu]).as_fraction())
            for i in range(twoJ + 1):
                E[i][mu] = E[i][mu] * s
        out.append(dict(irrep=b["irrep_id"], kappa=b["kappa"], E=E))
    return out


def gray_copies(bw, twoJ, p, spinor, blocks=None):
    """The copies of the corepresentations of G1' at (J, p): (gc, kappa, E), E the block of the copy (a copy of a real
    irrep; the copy of a complex pair with its partner's copy of the same kappa; the copies kappa, kappa + 1 of a real
    spinor irrep)."""
    if blocks is None:
        blocks = double_blocks(bw, twoJ) if spinor else bw.Gg.blocks(twoJ // 2, p)
    by = {}
    for b in blocks:
        by.setdefault(b["irrep"], []).append(b)
    for v in by.values():
        v.sort(key=lambda b: b["kappa"])
    out = []
    for gc in bw.gray_coreps(spinor):
        gid, case, ids = gc[0], gc[1], gc[2]
        if case == "a":
            for b in by.get(gid, []):
                out.append((gc, b["kappa"], b["E"]))
        elif case == "c":
            first, second = by.get(ids[0], []), by.get(ids[1], [])
            if len(first) != len(second):
                raise AssertionError("%s: the copies of the pair %s at 2J = %d" % (bw.stem, gid, twoJ))
            for b1, b2 in zip(first, second):
                if b1["kappa"] != b2["kappa"]:
                    raise AssertionError("%s: the copies of the pair %s at 2J = %d" % (bw.stem, gid, twoJ))
                out.append((gc, b1["kappa"], hstack(b1["E"], b2["E"])))
        else:
            bl = by.get(gid, [])
            if len(bl) % 2:
                raise AssertionError("%s: an odd number of copies of %s at 2J = %d" % (bw.stem, gid, twoJ))
            for k in range(0, len(bl), 2):
                out.append((gc, bl[k]["kappa"], hstack(bl[k]["E"], bl[k + 1]["E"])))
    return out


def theta_rel(bw, twoJ, E, Es):
    """Theta conj(E) written in the columns of Es (orthogonal), or None."""
    F = bw.F
    th = LF.mat_mul(bw.theta_matrix(twoJ), LF.conj(E))
    d2 = len(Es[0])
    X = LF.zeros(F, d2, len(E[0]))
    norms = [fip(F, twoJ, col(Es, k), col(Es, k)) for k in range(d2)]
    for c in range(len(E[0])):
        v = col(th, c)
        for k in range(d2):
            X[k][c] = fip(F, twoJ, col(Es, k), v) / norms[k]
    if not LF.mat_equal(LF.mat_mul(Es, X), th):
        return None
    return X


class Bases:
    """The copies of the corepresentations of M at (J, p): those of G1' times the splitting matrices, each in the
    phase form."""

    def __init__(self, bw, spinor):
        self.bw, self.spinor = bw, spinor
        self.sp = Splitting(bw, spinor)
        self._made = {}

    def rows(self, twoJ):
        axial = self.bw.axial_spinor if self.spinor else self.bw.axial
        return component_rows(twoJ, axial)

    def make(self, twoJ, p, blocks=None, laws=True):
        """[dict(corep, kappa, E, src = (G1' id, kappa of G's block, the copy), sign, case, gc)] at (J, p), in the
        record's corepresentation order, then kappa: in the order of G1', then of G's kappa, then of the copies of one
        block."""
        key = (twoJ, p, laws)
        if blocks is None and key in self._made:
            return self._made[key]
        bw, sp = self.bw, self.sp
        rows = self.rows(twoJ)
        made = []
        for gc, kap, E in gray_copies(bw, twoJ, p, self.spinor, blocks):
            if gc[0] not in sp.S:
                raise AssertionError("%s: no splitting for %s" % (bw.stem, gc[0]))
            ES = LF.mat_mul(E, sp.S[gc[0]])
            off = 0
            for cid, k, D, case in sp.blocks[gc[0]]:
                blk = [row[off:off + D] for row in ES]
                off += D
                v1 = col(blk, 0)
                first = next(v1[i] for i in rows if not v1[i].is_zero())
                sg = phase_sign(first)
                if sg < 0:
                    blk = LF.scale(blk, -1)
                made.append(dict(corep=cid, E=blk, src=(gc[0], kap, k), sign=sg, case=case, gc=gc))
        order = [cr["irrep"] for cr in bw.m_coreps(self.spinor)]
        gorder = [gc[0] for gc in bw.gray_coreps(self.spinor)]
        out = []
        for cid in order:
            mine = [x for x in made if x["corep"] == cid]
            mine.sort(key=lambda x: (gorder.index(x["src"][0]), x["src"][1], x["src"][2]))
            for k, x in enumerate(mine, start=1):
                x["kappa"] = k
                out.append(x)
        if laws:
            self.assert_laws(twoJ, p, out)
        if blocks is None:
            self._made[key] = out
        return out

    def assert_laws(self, twoJ, p, out):
        """The partner law on H and a acting by the record's matrices, the copies orthonormal, and their counts those
        of subduction_corepresentations where it reaches."""
        bw, sp = self.bw, self.sp
        F = bw.F
        G = bw.G
        Ua = bw.ket_anti(bw.ga, twoJ, p)
        for x in out:
            lv = sp.levels[x["corep"]]
            E = x["E"]
            for u in bw.Hgens:
                if not LF.mat_equal(LF.mat_mul(bw.ket_unitary(u, twoJ, p), E), LF.mat_mul(E, lv.T[G.idx[(u, 0)]])):
                    raise AssertionError("%s 2J=%d: the partner law of %s" % (bw.stem, twoJ, x["corep"]))
            if not LF.mat_equal(LF.mat_mul(Ua, LF.conj(E)), LF.mat_mul(E, lv.T[G.a])):
                raise AssertionError("%s 2J=%d: a does not act by U on %s" % (bw.stem, twoJ, x["corep"]))
            if not is_scalar(gram(F, twoJ, E)):
                raise AssertionError("%s 2J=%d: a copy of %s not orthonormal" % (bw.stem, twoJ, x["corep"]))
        by = {}
        for x in out:
            by.setdefault(x["corep"], []).append(x)
        for cid, xs in by.items():
            for i in range(len(xs)):
                for j in range(i + 1, len(xs)):
                    for mu in range(len(xs[i]["E"][0])):
                        for nu in range(len(xs[j]["E"][0])):
                            if not fip(F, twoJ, col(xs[i]["E"], mu), col(xs[j]["E"], nu)).is_zero():
                                raise AssertionError("%s: copies of %s not orthogonal" % (bw.stem, cid))
        if self.spinor:
            sc = bw.rec["subduction_corepresentations"]
            idx = (twoJ - 1) // 2
        else:
            sc = (bw.v3 if bw.double else bw.rec)["subduction_corepresentations"]
            idx = twoJ // 2
        tab = sc["g" if p == 1 else "u"]
        if idx < len(tab):
            want = {k: v for k, v in tab[idx].items() if v}
            got = {cid: len(xs) for cid, xs in by.items()}
            if want != got:
                raise AssertionError("%s 2J=%d p=%d: counts %s, record %s" % (bw.stem, twoJ, p, got, want))


# ---------------------------------------------------------------- the record's fields
def splitting_blocks(bw, sp):
    """{G1' id: [block]} of the field splitting[].blocks: for each copy of each term, the d_hat x d matrix S as
    E / sqrt(N) (rotation/CONVENTIONS.md section 12.2), E at the scale of bw_scale.scaled_matrix (a positive real
    multiple of S whose power-basis coordinates are coprime integers), N = (E^dagger E)_11, so that S keeps the phase
    of section 38.1; the partners are the columns, a term's `i` its row."""
    out = {}
    for gid, S in sp.S.items():
        blocks = []
        off = 0
        for cid, k, D, case in sp.blocks[gid]:
            B = [[Cyc.from_json(x.to_json()) for x in row[off:off + D]] for row in S]
            off += D
            E, N = BSC.scaled_matrix(B)
            partners = []
            for mu in range(D):
                terms = [{"i": r + 1, "e": E[r][mu].to_json()} for r in range(len(E)) if not E[r][mu].is_zero()]
                partners.append({"mu": mu + 1, "terms": terms})
            blocks.append({"corepresentation": cid, "copy": k, "N": N.to_json(), "partners": partners})
        out[gid] = blocks
    return out


def record_vector(twoJ, spinor, rows, E, mu):
    """One partner as the records' vectors (rotation/CONVENTIONS.md section 14.4): the nonzero components in the order
    `rows`, each value in its minimal field, at the scale of bw_scale (magnetic/CONVENTIONS.md section 32.4): a single
    ket keeps the phase of its coefficient, and a vector of two or more kets is divided by the positive real factor
    that writes it shortest, or else by its positive rational content, a common factor written once when every
    coefficient is a rational multiple of one irrational value."""
    keys, values = [], []
    for i in rows:
        e = E[i][mu]
        if e.is_zero():
            continue
        twom = twoJ - 2 * i
        keys.append({"twoM": twom} if spinor else {"m": twom // 2})
        values.append(Cyc.from_json(e.to_json()))
    return BSC.scaled_vector(keys, values, mu + 1)


def record_blocks(B, twoJ, out):
    """The blocks of one J for the field enumerated (rotation/CONVENTIONS.md section 14.4)."""
    spinor = B.spinor
    rows = B.rows(twoJ)
    blocks = []
    for x in out:
        E = x["E"]
        blk = {"twoJ": twoJ} if spinor else {"J": twoJ // 2}
        blk.update({"corepresentation": x["corep"], "kappa": x["kappa"], "dim": len(E[0]),
                    "from": {"irrep": x["src"][0], "kappa": x["src"][1]},
                    "vectors": [record_vector(twoJ, spinor, rows, E, mu) for mu in range(len(E[0]))]})
        blocks.append(blk)
    return blocks


def subduction_basis(bw, B):
    """The field subduction_basis of the record (magnetic/CONVENTIONS.md section 32.4, magnetic-double section 42.4)."""
    spinor = B.spinor
    if spinor:
        src = ("double", bw.G.dbl)
        js = list(range(1, TWOJ_ENUMERATED + 1, 2))
    else:
        src = ("rotation", bw.G.rot)
        js = list(range(0, 2 * J_ENUMERATED + 1, 2))
    gname = LC.split(bw.rec["group"]["G"])[1] if (spinor or not bw.double) else None
    catalogue, grec = src
    blocks = []
    for twoJ in js:
        p = 1 if spinor else (-1) ** (twoJ // 2)
        blocks += record_blocks(B, twoJ, B.make(twoJ, p))
    en = {}
    if spinor:
        en.update({"twoJ_min": 1, "twoJ_max": TWOJ_ENUMERATED})
    else:
        en.update({"J_min": 0, "J_max": J_ENUMERATED})
    en.update({"block_count": len(blocks), "vector_count": sum(len(b["vectors"]) for b in blocks),
               "blocks": blocks})
    out = {"status": "split", "from": pointer(catalogue, gname, "/subduction_basis"), "enumerated": en}
    if "full_set" in grec["subduction_basis"]:
        out["full_set"] = pointer(catalogue, gname, "/subduction_basis/full_set")
    return out


def add_to_record(catalogue, stem, rec):
    """Add splitting[].blocks and subduction_basis to the record of a finite group of magnetic type III being built:
    the vector corepresentations in magnetic (J <= 10), the spinor ones in magnetic-double (2J <= 21)."""
    bw = BW(catalogue, stem, rec)
    spinor = catalogue == "magnetic-double"
    B = Bases(bw, spinor)
    blocks = splitting_blocks(bw, B.sp)
    for entry in rec["splitting"]:
        entry["blocks"] = blocks[entry["irrep"]]
    rec["subduction_basis"] = subduction_basis(bw, B)
    return rec
