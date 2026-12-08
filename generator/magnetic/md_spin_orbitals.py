"""The spin-orbitals of a finite preimage of magnetic type III (magnetic-double/CONVENTIONS.md section 45.3): the field
`spin_orbitals`.  A preimage of magnetic type II names volume II's (double/CONVENTIONS.md section 25.4) by a pointer,
whose copies are adapted to Theta with this catalogue's matrices N.

The states of an electron of orbital angular momentum l <= 3 and spin 1/2, written in the real solid harmonics f of
section 13 times the spin kets u, v, as volume II writes them.  The copies of the spinor corepresentations of 2G1' are
volume II's copies of the spinor irreps of 2G, grouped as section 25.4 adapts them to time reversal: within the level of
a real irrep Gamma of G, a block (case a), the blocks kappa and kappa + 1 (case b), a block with its image under Theta
(case c); across the two levels of a complex pair Gamma, Gamma' of G, where the copies of the second level are the images
of the first's, v1 + v2 and i (v1 - v2) (case a), the pair (v1, v2) (case b), a block with its image (case c).  Each
copy times the splitting matrix S of its corepresentation (section 44.1) gives the copies of the spinor
corepresentations of 2M, in the order of the terms, each with the sign of the phase form on the first nonzero
coefficient of its partner 1 (in the order of the functions, u before v) and each vector at the scale of bw_scale.

Every copy must satisfy exactly the partner law on 2H with the record's matrices, the representative acting by them, and
orthonormality, in the convention in which a function moves with the points (the elements of 2G act on f s by
f(r P(g)^T) times the matrix of the spin, level_couplings.mono_action), as the bases of bw_bases do."""
import functools
from fractions import Fraction as Fr
from math import factorial

from ..exact.cyclo import Cyc
from . import pointer
from . import bw_bases as BWB
from . import bw_scale as BSC
from . import lc_field as LF
from . import level_couplings as LC


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def poly_mul(F, a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            out[k] = out.get(k, F.zero) + va * vb
    return {k: v for k, v in out.items() if not v.is_zero()}


def poly_sub(F, poly, P):
    """f(r P) for the polynomial f and the 3 x 3 matrix P (r a row vector)."""
    lin = []
    for j in range(3):
        lin.append({tuple(1 if t == i else 0 for t in range(3)): P[i][j] for i in range(3) if not P[i][j].is_zero()})
    out = {}
    for k, v in poly.items():
        term = {(0, 0, 0): v}
        for j in range(3):
            for _ in range(k[j]):
                term = poly_mul(F, term, lin[j])
        for kk, vv in term.items():
            out[kk] = out.get(kk, F.zero) + vv
    return {k: v for k, v in out.items() if not v.is_zero()}


def fischer(F, a, b):
    s = F.zero
    for k, v in a.items():
        if k in b:
            s = s + v.conjugate() * b[k] * (factorial(k[0]) * factorial(k[1]) * factorial(k[2]))
    return s


class Shell:
    """The functions of one shell, their Fischer weights and the moves-with-points matrices of 2G on f s."""

    def __init__(self, bw, shell):
        F = bw.F
        self.bw, self.F = bw, F
        rot = bw.G.rot
        funcs = {x["name"]: {tuple(int(t) for t in k.split(",")): F.exact(v) for k, v in x["poly"].items()}
                 for x in rot["cartesian_tensors"]["functions"]}
        self.names = list(shell["functions"])
        self.basis = [funcs[n] for n in self.names]
        self.nf = len(self.names)
        self.w = [fischer(F, b, b) for b in self.basis]
        for i in range(self.nf):
            for j in range(i + 1, self.nf):
                if not fischer(F, self.basis[i], self.basis[j]).is_zero():
                    raise AssertionError("the functions of a shell are not orthogonal")
        self._T = {}
        Th = bw.theta_matrix(1)
        self.Theta = kron(LF.identity(F, self.nf), Th)

    def Tf(self, u):
        F = self.F
        P = LC.mat(F, self.bw.G.rot["elements"]["items"][self.bw.G.base[u]]["matrix"])
        Pt = LF.transpose(P)
        M = LF.zeros(F, self.nf, self.nf)
        for j, f in enumerate(self.basis):
            img = poly_sub(F, f, Pt)
            for i, b in enumerate(self.basis):
                M[i][j] = fischer(F, b, img) / self.w[i]
        back = None
        return M

    def T(self, u):
        if u not in self._T:
            self._T[u] = kron(self.Tf(u), LC.mono_action(self.F, self.bw.G.su2(u), 1))
        return self._T[u]

    def theta(self, E):
        """Theta applied to the columns of E: Theta conj(E)."""
        return LF.mat_mul(self.Theta, LF.conj(E))

    def column_of(self, vec):
        """A stored vector of volume II as a column (rows 2 i + s, s = 0 for u, 1 for v)."""
        col = [self.F.zero] * (2 * self.nf)
        for c in vec["components"]:
            col[2 * self.names.index(c["function"]) + (0 if c["twoMs"] == 1 else 1)] = self.F.exact(c["c"])
        return col

    def inner(self, a, b):
        s = self.F.zero
        for r in range(2 * self.nf):
            if not a[r].is_zero() and not b[r].is_zero():
                s = s + a[r].conjugate() * b[r] * self.w[r // 2]
        return s


def projected(sh, bw, gid, v1):
    """The partners of the copy of the spinor irrep gid of 2G whose partner 1 is v1: v_mu = (d/|2G|) sum_u
    conj(hat_T(u)_(mu,1)) T(u) v1, hat_T(u) = D(u)^dagger (moves-with-points), as columns."""
    F = bw.F
    D = bw.g_irrep(gid, True)
    d = len(D[0])
    n = bw.n
    cols = []
    for mu in range(d):
        acc = [F.zero] * len(v1)
        for u in range(n):
            c = D[u][0][mu]                         # hat_T(u)_(mu,1) = conj(D(u)_(1,mu)); its conjugate D(u)_(1,mu)
            if c.is_zero():
                continue
            Tv = LF.mat_mul(sh.T(u), [[x] for x in v1])
            for r in range(len(v1)):
                if not Tv[r][0].is_zero():
                    acc[r] = acc[r] + c * Tv[r][0]
        cols.append([x * Fr(d, n) for x in acc])
    if any(not (a - b).is_zero() for a, b in zip(cols[0], v1)):
        raise AssertionError("the partner 1 of a stored spin-orbital is not its own projection")
    return [[cols[mu][r] for mu in range(d)] for r in range(len(v1))]


def positive_multiple(a, b):
    """Whether the column b is a positive real multiple of the column a."""
    ratio = None
    for x, y in zip(a, b):
        if x.is_zero() != y.is_zero():
            return False
        if x.is_zero():
            continue
        q = y / x
        if not (q - q.conjugate()).is_zero() or not q.positive():
            return False
        if ratio is not None and q != ratio:
            return False
        ratio = q
    return True


def col(E, mu):
    return [row[mu] for row in E]


def gray_copies(bw, sh, shell, vector_coreps):
    """[(orbital ids, gc, kappa, E)] of the spinor corepresentations of 2G1' in the shell (module docstring); each E
    equal to volume II's stored vectors up to positive factors."""
    F = bw.F
    gcs = {gc[0]: gc for gc in bw.gray_coreps(True)}
    second = {gc[2][1]: gc for gc in gcs.values() if gc[1] == "c"}
    levels = {lv["orbital_id"]: lv for lv in shell["levels"]}
    stored = {}
    for lv in shell["levels"]:
        for b in lv["blocks"]:
            stored[(lv["orbital_id"], b["irrep_id"], b["kappa"])] = [sh.column_of(v) for v in b["vectors"]]
    vcase = {c["irrep"]: c for c in vector_coreps}
    out = []
    done = set()
    for lv in shell["levels"]:
        gam = lv["orbital_id"]
        if gam in done:
            continue
        vc = vcase.get(gam)
        if vc is None:
            raise AssertionError("%s: the orbital level %s is the second of a complex pair first" % (bw.stem, gam))
        pair = vc["case"] == "c"
        orbital = (gam, vc["partner"]) if pair else (gam,)
        done.update(orbital)
        lv2 = levels.get(vc["partner"]) if pair else None
        for gid, gc in gcs.items():
            case = gc[1]
            blocks = sorted((k[2], E) for k, E in stored.items() if k[0] == gam and k[1] == gid)
            for kappa, Es in blocks:
                v1 = projected(sh, bw, gid, Es[0])
                N = bw.gray_N(gc[4], len(v1[0])) if case in ("a", "b") else None
                if not pair:
                    if case == "a":
                        E = v1
                    elif case == "b":
                        if kappa % 2 == 0:
                            continue
                        v2 = LF.scale(LF.mat_mul(sh.theta(v1), LF.dagger(N)), -1)     # Theta v1 = -v2 N
                        other = stored[(gam, gid, kappa + 1)]
                        if not positive_multiple(other[0], col(v2, 0)):
                            raise AssertionError("%s: the pair of %s at kappa %d" % (bw.stem, gid, kappa))
                        E = BWB.hstack(v1, v2)
                    else:
                        v2 = sh.theta(v1)
                        other = stored[(gam, gc[2][1], kappa)]
                        if not positive_multiple(other[0], col(v2, 0)):
                            raise AssertionError("%s: the partner of %s at kappa %d" % (bw.stem, gid, kappa))
                        E = BWB.hstack(v1, v2)
                    out.append((orbital, gc, kappa, E))
                    continue
                # a complex pair of levels: the second level holds the images of the first's
                if case == "a":
                    v2 = LF.mat_mul(sh.theta(v1), LF.dagger(N))                     # Theta v1 = v2 N
                    other = stored[(vc["partner"], gid, kappa)]
                    if not positive_multiple(other[0], col(v2, 0)):
                        raise AssertionError("%s: the image of %s at kappa %d" % (bw.stem, gid, kappa))
                    w1 = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(v1, v2)]
                    w2 = [[(x - y) * F.i for x, y in zip(r1, r2)] for r1, r2 in zip(v1, v2)]
                    out.append((orbital, gc, kappa, w1))
                    out.append((orbital, gc, kappa, w2))
                elif case == "b":
                    v2 = LF.scale(LF.mat_mul(sh.theta(v1), LF.dagger(N)), -1)
                    other = stored[(vc["partner"], gid, kappa)]
                    if not positive_multiple(other[0], col(v2, 0)):
                        raise AssertionError("%s: the image of %s at kappa %d" % (bw.stem, gid, kappa))
                    out.append((orbital, gc, kappa, BWB.hstack(v1, v2)))
                else:
                    v2 = sh.theta(v1)
                    other = stored[(vc["partner"], gc[2][1], kappa)]
                    if not positive_multiple(other[0], col(v2, 0)):
                        raise AssertionError("%s: the image of %s at kappa %d" % (bw.stem, gid, kappa))
                    out.append((orbital, gc, kappa, BWB.hstack(v1, v2)))
            # the second irrep of a complex pair of spinor irreps, in a complex pair of levels: its blocks in the first
            # level are the images of the first irrep's blocks in the second level
            if pair and gid in gcs and gcs[gid][1] == "c":
                gid2 = gcs[gid][2][1]
                for kappa, Es in sorted((k[2], E) for k, E in stored.items() if k[0] == gam and k[1] == gid2):
                    w = projected(sh, bw, gid2, Es[0])
                    v1 = sh.theta(w)                        # the copy of gid in the second level, the image of w
                    other = stored[(vc["partner"], gid, kappa)]
                    if not positive_multiple(other[0], col(v1, 0)):
                        raise AssertionError("%s: the image of %s at kappa %d" % (bw.stem, gid2, kappa))
                    out.append((orbital, gcs[gid], kappa, BWB.hstack(v1, sh.theta(v1))))
    return out


def check_gray(bw, sh, gc, E):
    F = bw.F
    for u in range(bw.n):
        if not LF.mat_equal(LF.mat_mul(sh.T(u), E), LF.mat_mul(E, bw.hat_T(gc, u))):
            raise AssertionError("%s: a spin-orbital copy of %s does not obey the partner law" % (bw.stem, gc[0]))
    if not LF.mat_equal(sh.theta(E), LF.mat_mul(E, bw.hat_UTheta(gc, 1))):
        raise AssertionError("%s: a spin-orbital copy of %s is not adapted to Theta" % (bw.stem, gc[0]))


def spin_orbitals(catalogue, stem, rec, bw=None, sp=None):
    """The field spin_orbitals of the finite preimage of magnetic type III being built."""
    if bw is None:
        bw = BWB.BW(catalogue, stem, rec)
    if sp is None:
        sp = BWB.Splitting(bw, True)
    F = bw.F
    G = bw.G
    so = G.dbl["spin_orbitals"]
    gname = LC.split(rec["group"]["G"])[1]
    vector_coreps = bw.gray_rec_vector_coreps() if hasattr(bw, "gray_rec_vector_coreps") else \
        LC.resolve(bw.gray_rec["vector_corepresentations"])
    Ua_cache = {}
    order = [cr["irrep"] for cr in rec["corepresentations"]]
    gorder = [gc[0] for gc in bw.gray_coreps(True)]
    shells = []
    for shell in so["shells"]:
        sh = Shell(bw, shell)
        Ua = LF.mat_mul(sh.Theta, LF.conj(sh.T(bw.ga)))
        made = []
        for orbital, gc, kappa, E in gray_copies(bw, sh, shell, vector_coreps):
            check_gray(bw, sh, gc, E)
            ES = LF.mat_mul(E, sp.S[gc[0]])
            off = 0
            for cid, k, D, case in sp.blocks[gc[0]]:
                blk = [row[off:off + D] for row in ES]
                off += D
                lv = sp.levels[cid]
                for u in bw.Hgens:
                    if not LF.mat_equal(LF.mat_mul(sh.T(u), blk), LF.mat_mul(blk, lv.T[G.idx[(u, 0)]])):
                        raise AssertionError("%s: a spin-orbital of %s does not obey the partner law" % (stem, cid))
                if not LF.mat_equal(LF.mat_mul(Ua, LF.conj(blk)), LF.mat_mul(blk, lv.T[G.a])):
                    raise AssertionError("%s: the representative does not act on a spin-orbital of %s by its matrix"
                                         % (stem, cid))
                v = col(blk, 0)
                first = next(x for x in v if not x.is_zero())
                if BWB.phase_sign(first) < 0:
                    blk = LF.scale(blk, -1)
                g = [[sh.inner(col(blk, i), col(blk, j)) for j in range(D)] for i in range(D)]
                if not BWB.is_scalar(g):
                    raise AssertionError("%s: a spin-orbital copy of %s is not orthonormal" % (stem, cid))
                made.append(dict(orbital=orbital, corep=cid, E=blk, src=(gc[0], kappa, k)))
        levels = []
        orbitals = []
        for x in made:
            if x["orbital"] not in orbitals:
                orbitals.append(x["orbital"])
        for orb in orbitals:
            mine = [x for x in made if x["orbital"] == orb]
            copies = []
            for cid in order:
                these = [x for x in mine if x["corep"] == cid]
                these.sort(key=lambda x: (gorder.index(x["src"][0]), x["src"][1], x["src"][2]))
                for kap, x in enumerate(these, start=1):
                    E = x["E"]
                    vecs = []
                    for mu in range(len(E[0])):
                        keys, vals = [], []
                        for r in range(2 * sh_nf(E)):
                            e = E[r][mu]
                            if not e.is_zero():
                                keys.append({"function": shell["functions"][r // 2], "twoMs": 1 if r % 2 == 0 else -1})
                                vals.append(Cyc.from_json(e.to_json()))
                        vecs.append(BSC.scaled_vector(keys, vals, mu + 1))
                    copies.append({"corepresentation": cid, "kappa": kap, "dim": len(E[0]),
                                   "from": {"irrep": x["src"][0], "kappa": x["src"][1]}, "vectors": vecs})
            entry = {"orbital_id": orb[0]}
            if len(orb) > 1:
                entry["partner"] = orb[1]
            entry["copies"] = copies
            levels.append(entry)
        shells.append({"shell": shell["shell"], "l": shell["l"], "functions": shell["functions"], "levels": levels})
    return {"form": "LS", "from": pointer("double", gname, "/spin_orbitals"), "shells": shells}


def sh_nf(E):
    return len(E) // 2


def grey_pointer(rec):
    return pointer("double", LC.split(rec["group"]["G"])[1], "/spin_orbitals")
