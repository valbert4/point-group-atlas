"""The couplings of a level of a finite group of magnetic type III by the inherited copy rule (magnetic/CONVENTIONS.md
section 35.2, magnetic-double/CONVENTIONS.md section 45.2): route 'inherited' of level_couplings.py.

Copies in the quantity: the bases of the group adapted to its representative a (bw_bases.py, section 32.4) at the rank
and the parity of the kind, each a block E of kets that carries a corepresentation D' of M.  Copies in the operators:
- on a corepresentation level D, the copies of D' in D (x) D'', D'' the corepresentation whose character on H is the
  conjugate of D's, from the record's Clebsch-Gordan copies (sections 38 and 46) with all their columns, carried onto
  D (x) Dbar by the intertwiner Z: Dbar -> D'' adapted to a (the forms of section 33.1 on its row 1): each column read
  as a matrix and multiplied on the right by (Z^-1)^T;
- on a restriction D(j), the bases at the ranks k = 0, ..., 2j (parity +1) applied to the unit tensor operators.
For copies A (operators) and B (quantity) of D' and a unit r of the commutant of D' (1; diag(i, -i) in case (c); the
quaternion units in case (b)), X = sum_mu A_mu (x) (B r)_mu^dagger is invariant under H and takes the sign s = s_A tau
under a (s_A = +1 on D (x) Dbar, (-1)^k for the unit tensor operators of rank k, tau the time parity of the kind); the
coupling is X + X^dagger (s = +1, xi 1) or i (X - X^dagger) (s = -1, xi i).  The candidates run by D' in the order of
the corepresentations, except that the conjugate of an earlier one does not run, then kappa_op, kappa_q and the unit;
a candidate is kept when it is nonzero and independent of those kept before it."""
from . import level_couplings as LC
from . import lc_field as LF
from . import bw_bases as BWB


def kron(A, B):
    F = A[0][0].F
    out = []
    for i in range(len(A)):
        for k in range(len(B)):
            row = []
            for j in range(len(A[0])):
                a = A[i][j]
                for l in range(len(B[0])):
                    row.append(a * B[k][l] if not a.is_zero() and not B[k][l].is_zero() else F.zero)
            out.append(row)
    return out


def inverse(F, A):
    n = len(A)
    rows = [list(A[r]) + [F.one if c == r else F.zero for c in range(n)] for r in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if not rows[r][c].is_zero())
        rows[c], rows[p] = rows[p], rows[c]
        inv = rows[c][c].inverse()
        rows[c] = [x * inv for x in rows[c]]
        for r in range(n):
            if r != c and not rows[r][c].is_zero():
                f = rows[r][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[c])]
    return [row[n:] for row in rows]


def character_on_H(bw, lv):
    G = bw.G
    return [LF.trace(lv.T[G.idx[(u, 0)]]) for u in G.H]


def conj_partner(bw, lv, levels):
    """The corepresentation of `levels` whose character on H is the conjugate of lv's (Dbar ~ D'')."""
    target = [x.conjugate() for x in character_on_H(bw, lv)]
    for cid, l2 in levels.items():
        if character_on_H(bw, l2) == target:
            return cid
    raise AssertionError("%s: no conjugate corepresentation of %s" % (bw.stem, lv.name))


def second_of_pairs(bw, levels):
    """The corepresentations of `levels` (in their order) that are the conjugate of an earlier one."""
    order = list(levels)
    out = set()
    for i, c in enumerate(order):
        p = conj_partner(bw, levels[c], levels)
        if order.index(p) < i:
            out.add(c)
    return out


class Model:
    """The record's corepresentations as levels: the vector ones of M and, in magnetic-double, the spinor ones."""

    def __init__(self, bw):
        self.bw = bw
        self.coreps, self.spinor_of = {}, {}
        for cr in bw.m_coreps(False):
            self.coreps[cr["irrep"]] = cr
            self.spinor_of[cr["irrep"]] = False
        if bw.double:
            for cr in bw.rec["corepresentations"]:
                self.coreps[cr["irrep"]] = cr
                self.spinor_of[cr["irrep"]] = True
        self._levels = {}

    def level(self, cid):
        if cid not in self._levels:
            self._levels[cid] = self.bw.m_level(self.coreps[cid], self.spinor_of[cid])
        return self._levels[cid]


def cg_full(bw, model, prod):
    """[(c, kappa, C)] of a stored product: C with d1 d2 rows (Kronecker order) and every column of the
    corepresentation c, the columns of a copy named by a pointer or stored on its first irrep completed by the second
    equation of section 38; each copy tested against both equations, where a function moves with the points."""
    F = bw.F
    G = bw.G
    lva, lvb = model.level(prod["a"]), model.level(prod["b"])
    d1, d2 = lva.dim, lvb.dim
    U12 = kron(LF.conj(lva.T[G.a]), LF.conj(lvb.T[G.a]))
    out = []
    for cp in prod["couplings"]:
        crc = model.coreps[cp["c"]]
        lvc = model.level(cp["c"])
        Dc = lvc.dim
        case = crc["case"]
        dL = Dc if case == "a" else Dc // 2
        Cm = LF.zeros(F, d1 * d2, Dc)
        if "pointer" in cp:
            blk = LC.resolve(cp["pointer"], bw.G.own)
            ph = F.one if cp["phase"] == "1" else F.i
            for part in blk["partners"]:
                for t in part["terms"]:
                    Cm[(t["i"] - 1) * d2 + (t["k"] - 1)][part["mu"] - 1] = ph * F.exact(t["e"])
            full = False
        else:
            for part in cp["partners"]:
                for t in part["terms"]:
                    Cm[(t["i"] - 1) * d2 + (t["k"] - 1)][part["mu"] - 1] = F.exact(t["e"])
            full = all(any(not Cm[r][c].is_zero() for r in range(d1 * d2)) for c in range(Dc))
        if not full and case != "a":
            CL = [row[:dL] for row in Cm]
            if case == "b":
                Nc = LF.conj(lvc.T[G.a])                     # ((0, N), (-N, 0))
                N = [row[dL:] for row in Nc[:dL]]
                C2 = LF.scale(LF.conj(LF.mat_mul(LF.mat_mul(U12, CL), LF.dagger(N))), -1)
            else:
                C2 = LF.conj(LF.mat_mul(U12, CL))
            Cm = [list(CL[r]) + list(C2[r]) for r in range(d1 * d2)]
        out.append((cp["c"], cp["kappa"], Cm))
    for c, k, Cm in out:
        lvc = model.level(c)
        for u in bw.Hgens:
            i = G.idx[(u, 0)]
            if not LF.mat_equal(LF.mat_mul(kron(lva.T[i], lvb.T[i]), Cm), LF.mat_mul(Cm, lvc.T[i])):
                raise AssertionError("%s: the copy %s %d of %s x %s fails the partner law" % (
                    bw.stem, c, k, prod["a"], prod["b"]))
        if not LF.mat_equal(LF.mat_mul(kron(lva.T[G.a], lvb.T[G.a]), LF.conj(Cm)), LF.mat_mul(Cm, lvc.T[G.a])):
            raise AssertionError("%s: the copy %s %d of %s x %s is not adapted to a" % (
                bw.stem, c, k, prod["a"], prod["b"]))
    return out


def bar_intertwiner(bw, lv, lv2):
    """Z: Dbar -> D'' with Z conj(T(h)) = T''(h) Z on H and Z conj(U_a) = U''_a conj(Z), fixed by the forms of section
    33.1 read on its row 1."""
    F = bw.F
    G = bw.G
    d = lv.dim
    conds = []
    for u in bw.Hgens:
        i = G.idx[(u, 0)]
        Tb, T2 = LF.conj(lv.T[i]), lv2.T[i]
        conds.append(lambda X, Tb=Tb, T2=T2: [[x - y for x, y in zip(r1, r2)]
                                             for r1, r2 in zip(LF.mat_mul(X, Tb), LF.mat_mul(T2, X))])
    Ub, U2 = LF.conj(lv.T[G.a]), lv2.T[G.a]
    conds.append(lambda X: [[x - y for x, y in zip(r1, r2)]
                            for r1, r2 in zip(LF.mat_mul(X, Ub), LF.mat_mul(U2, LF.conj(X)))])
    sols = BWB.real_solve(F, d, d, conds)
    case = lv2.info["case"]
    dL = d if case == "a" else d // 2
    Zs = BWB.choose(F, [LF.transpose(S) for S in sols], case, dL, 1)
    return LF.transpose(Zs[0])


def op_copies_corep(bw, model, lv, levels):
    """{D': [(kappa_op, [A_mu], s_A)]} of a corepresentation level: the record's copies in D (x) D'' carried onto
    D (x) Dbar by Z^-1 on the second factor; s_A = +1."""
    F = bw.F
    me = lv.info["irrep"]
    other = conj_partner(bw, lv, levels)
    Zi = inverse(F, bar_intertwiner(bw, lv, levels[other]))
    d = lv.dim
    prods = [p for p in bw.rec["clebsch_gordan"]["products"] if {p["a"], p["b"]} == {me, other}]
    if len(prods) != 1:
        raise AssertionError("%s: the product %s x %s" % (bw.stem, me, other))
    prod = prods[0]
    out = {}
    for c, k, Cm in cg_full(bw, model, prod):
        As = []
        for mu in range(len(Cm[0])):
            A = LF.zeros(F, d, d)
            for i in range(d):
                for kk in range(d):
                    x = Cm[i * d + kk][mu] if prod["a"] == me else Cm[kk * d + i][mu]
                    if x.is_zero():
                        continue
                    for j in range(d):
                        z = Zi[j][kk]
                        if not z.is_zero():
                            A[i][j] = A[i][j] + z * x
            As.append(A)
        out.setdefault(c, []).append((k, As, 1))
    return out


def unit_tensor_ops(F, twoj, k, E):
    """The operators sum_q E[q][mu] T^(k)_q(j) in the level's e-coordinates (level_couplings.route_multipoles)."""
    d = twoj + 1
    out = []
    for mu in range(len(E[0])):
        A = LF.zeros(F, d, d)
        for a in range(d):
            tma = twoj - 2 * a
            for b in range(d):
                tmb = twoj - 2 * b
                tq = tma - tmb
                if abs(tq) > 2 * k:
                    continue
                S = LC.racah_S(twoj, twoj, 2 * k, tma, -tmb)
                if S == 0:
                    continue
                sign = (-1) ** (((twoj - tmb) // 2) % 2)
                row_q = k - tq // 2
                x = E[row_q][mu]
                if not x.is_zero():
                    A[a][b] = x * (sign * LC.F_(2 * k, row_q) * S)
        out.append(A)
    return out


def op_copies_restricted(bw, lv, VB):
    """{D': [(kappa_op, [A_mu], s_A)]} of a restriction D(j): the bases at the ranks k = 0..2j (parity +1) applied to
    the unit tensor operators, numbered by kappa_op in the order of k, then of the copies; s_A = (-1)^k."""
    twoj = lv.info["twoJ"]
    out = {}
    for k in range(0, twoj + 1):
        for x in VB.make(2 * k, 1):
            lst = out.setdefault(x["corep"], [])
            lst.append((len(lst) + 1, unit_tensor_ops(bw.F, twoj, k, x["E"]), (-1) ** k))
    return out


def commutant_basis(F, case, D):
    """[(label, r)]: the units of the commutant of a corepresentation of dimension D: 1 (case (a)); 1 and
    diag(i, -i) (case (c)); the quaternion units 1, i, j, k (case (b))."""
    I = LF.identity(F, D)
    if case == "a":
        return [("1", I)]
    h = D // 2
    J1 = LF.zeros(F, D, D)
    for r in range(h):
        J1[r][r] = F.i
        J1[h + r][h + r] = -F.i
    if case == "c":
        return [("1", I), ("i", J1)]
    J2 = LF.zeros(F, D, D)
    J3 = LF.zeros(F, D, D)
    for r in range(h):
        J2[r][h + r] = F.one
        J2[h + r][r] = -F.one
        J3[r][h + r] = F.i
        J3[h + r][r] = F.i
    return [("1", I), ("i", J1), ("j", J2), ("k", J3)]


def tensor_from(F, As, Bth, l):
    """X = sum_mu A_mu (x) B_mu^dagger as {(i, j, mi): e}, Bth[mu] the coefficients of B_mu^dagger (theta_e)."""
    ct = {}
    n = 2 * l + 1
    d = len(As[0])
    for mu, A in enumerate(As):
        th = Bth[mu]
        for i in range(d):
            for j in range(d):
                a = A[i][j]
                if a.is_zero():
                    continue
                for mi in range(n):
                    t = th[mi]
                    if t.is_zero():
                        continue
                    key = (i, j, mi)
                    ct[key] = ct.get(key, F.zero) + a * t
    return {k: v for k, v in ct.items() if not v.is_zero()}


def herm_part(F, X, l, s):
    """X + X^dagger (s = +1) or i (X - X^dagger) (s = -1), its nonzero entries in key order."""
    Xd = LC.dagger_t(X, l)
    out = {}
    for k in sorted(set(X) | set(Xd)):
        a, b = X.get(k, F.zero), Xd.get(k, F.zero)
        v = (a + b) if s == 1 else (a - b) * F.i
        if not v.is_zero():
            out[k] = v
    return out


class Route:
    """The inherited copy rule of one record: its group (bw_bases.BW), the vector bases (the quantity side and the
    operators of the restrictions), and the copies in the operators of each level."""

    def __init__(self, bw):
        self.bw = bw
        self.VB = BWB.Bases(bw, False)
        self.model = Model(bw)
        self.order = [cr["irrep"] for cr in bw.m_coreps(False)]
        self.cases = {cr["irrep"]: cr["case"] for cr in bw.m_coreps(False)}
        self.skip = second_of_pairs(bw, self.VB.sp.levels)
        self._ops = {}

    def op_copies(self, lv, corep_levels):
        if lv.name not in self._ops:
            if lv.info["kind"] == "corep":
                self._ops[lv.name] = op_copies_corep(self.bw, self.model, lv, corep_levels)
            else:
                self._ops[lv.name] = op_copies_restricted(self.bw, lv, self.VB)
        return self._ops[lv.name]

    def couplings(self, lv, kind, l, corep_levels):
        """The kept couplings [dict(e, via, kappa_op, kappa_q, unit, xi)] of the level to a quantity of the kind and
        rank l, in the order of the candidates."""
        bw = self.bw
        F = bw.F
        opc = self.op_copies(lv, corep_levels)
        p, tau = LC.kind_parity(kind, l), LC.kind_tau(kind)
        q = self.VB.make(2 * l, p)
        d = lv.dim
        ech = LF.Echelon(d * d * (2 * l + 1))
        kept = []
        for via in self.order:
            if via in self.skip:
                continue
            qs = [x for x in q if x["corep"] == via]
            ops = opc.get(via, [])
            if not qs or not ops:
                continue
            D = len(qs[0]["E"][0])
            units = commutant_basis(F, self.cases[via], D)
            for kop, As, sA in ops:
                s = sA * tau
                for x in qs:
                    for lab, r in units:
                        Br = LF.mat_mul(x["E"], r)
                        Bth = [LC.theta_e([Br[i][mu] for i in range(2 * l + 1)], 2 * l) for mu in range(D)]
                        Hx = herm_part(F, tensor_from(F, As, Bth, l), l, s)
                        if not Hx or not ech.add(LC.real_coords(F, Hx, d, l)):
                            continue
                        kept.append(dict(e=Hx, via=via, kappa_op=kop, kappa_q=x["kappa"], unit=lab,
                                         xi="1" if s == 1 else "i"))
        return kept
