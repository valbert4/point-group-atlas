"""The couplings of a level, the fields `level_couplings` and `vector_series` of the finite records of the catalogues
magnetic and magnetic-double and their gzipped files data/level_couplings/<record>.json.gz (magnetic/CONVENTIONS.md
section 35.2, magnetic-double/CONVENTIONS.md section 45.2).

A level is a corepresentation D of the group M of the record (single-valued in magnetic, spinor in magnetic-double),
every one of the record's corepresentations, and the restriction D(j) of the parent's D^(j,+): j = 1, 2 in magnetic and
j = 1/2, 3/2 in magnetic-double.  A quantity of rank l has one of the four kinds of magnetic/CONVENTIONS.md section 35.1.
A coupling is an invariant Hermitian H = sum c[mu][nu][m] |mu><nu| (x) T^(l)_m with sum |c|^2 = 1, c = e sqrt(r),
r = w / Nn, w = F^l_m on a corepresentation and F^j_mu F^j_nu F^l_m on D(j) (F^J_m = (J + m)! (J - m)!).

The code reads the records only (the input contract of the couplings): the record being built (a dict
in the form of the records), and through its pointers the records of volumes I and II and, for magnetic-double, of M
in volume III.  Every value is exact, in one cyclotomic field per record (lc_field), and the order of every loop is
that of the records, so a rebuild writes the same bytes.

Counts are character sums, and each series reproduces them term by term.  The couplings follow the copy rules of
section 35.2: in a group of magnetic type II they are inherited from the record's Clebsch-Gordan copies of D x D and
from volume I's time-reversal-adapted bases (route 'copies'), on D(j) from the adapted blocks applied to the unit
tensor operators (route 'multipoles'), a complex pair Gamma by X + X^dagger and i (X - X^dagger); in magnetic type III
they are inherited from the record's Clebsch-Gordan copies of D x D'' and from the bases adapted to the
representative a (route 'inherited', lc_type3.py, on the bases of bw_bases.py).  Every set of couplings is tested
exactly: invariant under the generators, Hermitian, independent and as many as the count."""
import functools
import os
from fractions import Fraction as Fr
from math import factorial, gcd, lcm

from .. import names, serialize
from . import lc_field as LF

KINDS = ("electric", "electric-toroidal", "magnetic-toroidal", "magnetic")
VECTORS = ("polar_even", "polar_odd", "axial_even", "axial_odd")
PAIRS = (("axial_odd", "polar_even"), ("axial_odd", "axial_odd"), ("polar_odd", "axial_odd"),
         ("polar_even", "polar_odd"))
LMAX = 4            # coupling tensors and the counts of the record, l <= LMAX
LCHECK = 12         # the series are tested against the counts to l = 12 (one vector: n = 8)
NCHECK = 8
BIDEG = 4           # bivariate counts, a + b <= 4
FIRST_MAX = 12      # first_rank_splitting looks up to l = 12
DIR = "data/level_couplings"


def tag(catalogue):
    return "point-group-atlas/%s/level-couplings/1" % catalogue


def kind_parity(kind, l):
    """The parity p of a quantity of the kind and rank l (magnetic/CONVENTIONS.md section 35.1)."""
    return (-1) ** l if kind in ("electric", "magnetic-toroidal") else -(-1) ** l


def kind_tau(kind):
    return 1 if kind in ("electric", "electric-toroidal") else -1


def vec_sigma(X, det, theta):
    """sigma with R_X(m) of eigenvalues sigma {1, zeta, 1/zeta}: s_X det, s_X = 1, theta, det, theta det."""
    s = {"polar_even": 1, "polar_odd": theta, "axial_even": det, "axial_odd": theta * det}[X]
    return s * det


def F_(twoJ, i):
    """F_m = (J + m)! (J - m)! for row i, m = J - i."""
    return factorial(twoJ - i) * factorial(i)


# ---------------------------------------------------------------- the records
@functools.lru_cache(maxsize=None)
def _read(catalogue, stem):
    return serialize.read_json(names.catalogue_path(catalogue, "%s/%s.json" % (names.RECORDS_DIR, stem)))


def split(ptr):
    head, _, path = ptr.partition("#")
    catalogue, stem = head.split("/")
    return catalogue, stem, path


def resolve(ptr, own=None):
    """The value a pointer names; `own` is (catalogue, stem, record) of the record being built."""
    catalogue, stem, path = split(ptr)
    if own is not None and (catalogue, stem) == own[:2]:
        x = own[2]
    else:
        x = _read(catalogue, stem)
    for part in [p for p in path.split("/") if p]:
        x = x[int(part)] if isinstance(x, list) else x[part]
    return x


def record_of(ptr, own=None):
    catalogue, stem, _ = split(ptr)
    if own is not None and (catalogue, stem) == own[:2]:
        return own[2]
    return _read(catalogue, stem)


def irrep_entry(rec, iid):
    for x in rec["character_table"]["irreps"]:
        if x["id"] == iid:
            return x
    raise KeyError(iid)


def conductors(x, acc):
    if isinstance(x, dict):
        if x.get("f") == "cyc":
            acc.add(x["M"])
        for v in x.values():
            conductors(v, acc)
    elif isinstance(x, list):
        for v in x:
            conductors(v, acc)
    return acc


def mat(F, rows):
    return [[F.exact(v) for v in row] for row in rows]


# ---------------------------------------------------------------- the group
class Group:
    """The input contract read from a record of magnetic (M) or magnetic-double (2M): the unitary group (G's, or 2G's,
    elements), the magnetic structure (type II, or type III with H and the representative), the field, the SU(2)
    matrix, the determinant and the turn of the rotation part of every element; elements of the group as pairs (u, t),
    multiplied by (u, t)(v, s) = (z^(ts) u v, t + s), z the element acting as Theta^2."""

    def __init__(self, catalogue, stem, rec):
        self.catalogue, self.stem, self.rec = catalogue, stem, rec
        self.own = (catalogue, stem, rec)
        self.double = catalogue == "magnetic-double"
        g = rec["group"]
        self.mtype = g["magnetic_type"]
        if self.double:
            self.dbl = record_of(g["G"])                       # double/2G
            self.M3 = record_of(g["cover_of"])                 # magnetic/M
            self.rot = record_of(self.dbl["group"]["cover_of"])
        else:
            self.M3 = rec
            self.rot = record_of(g["G"])
            gstem = split(g["G"])[1]
            self.dbl = _read("double", names.preimage_stem(gstem))
        self.Grec = self.dbl if self.double else self.rot      # the unitary group's record
        E_ = self.Grec["elements"]
        items = E_["items"]
        n = len(items)
        self.n = n
        self.table = E_["multiplication_table"]
        self.base = [it["base"] for it in items] if self.double else list(range(n))
        rit = self.rot["elements"]["items"]
        if self.mtype == "II":
            self.Hrec = self.Grec
            self.hmap = list(range(n))
            H = list(range(n))
            ga = None
        else:
            self.Hrec = record_of(g["H"])
            if self.double:
                self.hmap = list(rec["monomorphism"]["map"])
            else:
                emb = [e for e in self.rot["subduction_embeddings"]["embeddings"] if e["id"] == g["node"]]
                self.hmap = list(emb[0]["monomorphism"]["map"])
            H = sorted(self.hmap)
            ga = rec["representative"]
            signs = {x: c["sign"] for c in rec["signs"] for x in c["elements"]}
            if sorted(x for x in range(n) if signs[x] == 1) != H:
                raise AssertionError("%s: the signs and the unitary half disagree" % stem)
        self.hinv = {x: h for h, x in enumerate(self.hmap)}
        self.H = H
        # the field: the conductors of the data read, the turns, and 4
        acc = {4}
        conductors(rit, acc)
        conductors(self.dbl["elements"]["items"], acc)
        conductors(self.Hrec["character_table"]["irreps"], acc)
        conductors(self.rot["character_table"]["irreps"], acc)
        conductors(rec["corepresentations"], acc)
        conductors(rec.get("clebsch_gordan", {}), acc)
        for cr in rec["corepresentations"]:
            if isinstance(cr.get("N"), str):
                conductors(resolve(cr["N"], self.own), acc)
        for it in rit:
            acc.add(int(it["angle"][1]))
            acc.add(2 * int(it["angle"][1]))
        conductors(self.rot.get("subduction_basis", {}).get("enumerated", {}), acc)
        for cp in rec.get("clebsch_gordan", {}).get("products", []):
            for c in cp["couplings"]:
                if "pointer" in c:
                    conductors(resolve(c["pointer"], self.own), acc)
        self.L = lcm(*acc)
        self.F = F = LF.Field(self.L)
        self.det = [int(rit[self.base[x]]["det"]) for x in range(n)]
        turns = []
        for x in range(n):
            it = rit[self.base[x]]
            t = Fr(int(it["angle"][0]), int(it["angle"][1]))
            if it["det"] == -1:
                t = (t + Fr(1, 2)) % 1
            turns.append(t)
        self.turn = turns
        ditems = self.dbl["elements"]["items"]
        if self.double:
            self._su2 = [LF.transpose(mat(F, it["matrix"])) for it in items]
        else:
            # the canonical lift (g, 0) of each element, of index 2k in the record of 2G
            self._su2 = [LF.transpose(mat(F, ditems[2 * x]["matrix"])) for x in range(n)]
        self.z = E_["ebar_index"] if self.double else E_.get("identity_index", 0)
        self.e = E_.get("identity_index", 0)
        if self.mtype == "II":
            anti = list(range(n))
        else:
            Hs = set(H)
            anti = [u for u in range(n) if u not in Hs]
        self.elems = [(u, 0) for u in H] + [(u, 1) for u in anti]
        self.idx = {x: i for i, x in enumerate(self.elems)}
        self.order = len(self.elems)
        self.a = self.idx[(self.e if ga is None else ga, 1)]
        self._mul = {}

    def su2(self, u):
        return self._su2[u]

    def mul(self, i, j):
        r = self._mul.get((i, j))
        if r is None:
            (u, t), (v, s) = self.elems[i], self.elems[j]
            w = self.table[u][v]
            if t and s:
                w = self.table[self.z][w]
            r = self.idx[(w, (t + s) % 2)]
            self._mul[(i, j)] = r
        return r

    def identity(self):
        return self.idx[(self.e, 0)]

    def inv(self, i):
        e = self.identity()
        return next(j for j in range(self.order) if self.mul(i, j) == e)

    def is_anti(self, i):
        return self.elems[i][1] == 1

    def generators(self):
        """A generating set, greedy in the order of the elements."""
        e = self.identity()
        span, gens = {e}, []
        for i in range(self.order):
            if i in span:
                continue
            gens.append(i)
            frontier = list(span)
            while frontier:
                new = []
                for s in frontier:
                    for g in gens:
                        p = self.mul(s, g)
                        if p not in span:
                            span.add(p)
                            new.append(p)
                frontier = new
            if len(span) == self.order:
                break
        return gens

    def period(self):
        """P such that every pole of the series is a P-th root of unity."""
        qs = {2}
        for u in range(self.n):
            t = self.turn[u]
            qs.add(t.denominator)
            s = (t + Fr(1, 2)) % 1
            qs.add(s.denominator)
        return lcm(*qs)

    def turn_root(self, t):
        return self.F.zeta(t.denominator, t.numerator)

    # -- the corepresentations of M and the adapted bases of G (the inherited copy rule)
    def vector_coreps(self):
        if self.double:
            return resolve(self.rec["vector_corepresentations"], self.own)
        return self.rec["corepresentations"]

    def vector_case(self, gid):
        return [c for c in self.vector_coreps() if c["irrep"] == gid][0]["case"]

    def vector_corep_order(self):
        return [c["irrep"] for c in self.vector_coreps()]

    def N_from_block(self, ptr, d):
        """sqrt(d) times the block Lambda x Lambda -> trivial, row mu1 and column mu2 (section 32.2)."""
        F = self.F
        c = resolve(ptr, self.own)
        Nm = LF.zeros(F, d, d)
        for t in c["partners"][0]["terms"]:
            Nm[t["i"] - 1][t["k"] - 1] = F.exact(t["e"])
        q = Fr(d) / F.exact(c["N"]).as_fraction()
        r = rational_sqrt(q)
        return LF.scale(Nm, r)

    def N_vector(self, gid):
        """N of a real corepresentation of M (case (a)); None for a complex pair or its second irrep."""
        crs = [c for c in self.vector_coreps() if c["irrep"] == gid]
        if not crs or crs[0]["case"] == "c":
            return None
        cr = crs[0]
        if cr["case"] != "a":
            raise AssertionError("%s: a vector corepresentation of case %s" % (self.stem, cr["case"]))
        d = irrep_entry(self.rot, gid)["dim"]
        if isinstance(cr["N"], str):
            return self.N_from_block(cr["N"], d)
        return LF.scale(mat(self.F, cr["N"]["matrix"]), 1 / rational_sqrt(self.F.exact(cr["N"]["N"]).as_fraction()))

    @functools.cached_property
    def rot_irreps(self):
        F = self.F
        return {x["id"]: dict(label=x["label"], dim=x["dim"], D=[mat(F, m) for m in x["matrices"]["by_element"]])
                for x in self.rot["character_table"]["irreps"]}

    @functools.cached_property
    def rot_generators(self):
        T = self.rot["elements"]["multiplication_table"]
        n = len(T)
        span, gens = {0}, []
        for i in range(n):
            if i in span:
                continue
            gens.append(i)
            frontier = list(span)
            while frontier:
                new = []
                for s_ in frontier:
                    for g_ in gens:
                        q = T[s_][g_]
                        if q not in span:
                            span.add(q)
                            new.append(q)
                frontier = new
            if len(span) == n:
                break
        return tuple(gens)

    @functools.lru_cache(maxsize=None)
    def blocks(self, J, p):
        """The copies of the irreps of G in D^(J,p): dicts (irrep, kappa, E (rows m = J..-J, columns the partners,
        e-coordinates), tot, flipped, phase), from volume I's blocks (section 14.4), each partner rescaled to the tot
        of partner 1; at p = -(-1)^J flipped as in rotation/CONVENTIONS.md section 14.3."""
        F = self.F
        irr = self.rot_irreps
        bylabel = {v["label"]: k for k, v in irr.items()}
        out = []
        eta = (-1) ** J
        dets = [int(it["det"]) for it in self.rot["elements"]["items"]]
        for b in self.rot["subduction_basis"]["enumerated"]["blocks"]:
            if b["J"] != J:
                continue
            gid = b.get("irrep_id") or bylabel[b["irrep"]]
            d = b["dim"]
            E = LF.zeros(F, 2 * J + 1, d)
            for v in b["vectors"]:
                mu = v["mu"] - 1
                fac = F.exact(v["factor"]) if "factor" in v else F.one
                for c in v["components"]:
                    val = F.exact(c["e"]) if "e" in c else fac * Fr(c["q"][0], c["q"][1])
                    E[J - c["m"]][mu] = val
            tots = [LF_sum(F, [(E[i][mu] * E[i][mu].conjugate()) * F_(2 * J, i) for i in range(2 * J + 1)])
                    for mu in range(d)]
            for mu in range(1, d):
                rq = (tots[0] / tots[mu]).as_fraction()
                s = rational_sqrt(rq)
                for i in range(2 * J + 1):
                    E[i][mu] = E[i][mu] * s
            blk = dict(irrep=gid, kappa=b["kappa"], E=E, tot=tots[0], flipped=False, phase=F.one)
            if p != eta:
                blk = self._flip(blk, dets)
            out.append(blk)
        return out

    def _flip(self, blk, dets):
        F = self.F
        irr = self.rot_irreps
        g1 = blk["irrep"]
        D1 = irr[g1]["D"]
        n = len(D1)
        chi = [LF.trace(D1[u]) * dets[u] for u in range(n)]
        target = next(gid for gid, v in irr.items() if all(LF.trace(v["D"][u]) == chi[u] for u in range(n)))
        D2 = irr[target]["D"]
        d = len(D1[0])
        # det(u) D1(u) S = S D2(u) on the generators of G, S unique up to a factor
        eqs = []
        for u in self.rot_generators:
            A = LF.scale(D1[u], dets[u])
            B = D2[u]
            for r in range(d):
                for c in range(d):
                    row = [F.zero] * (d * d)
                    for k in range(d):
                        row[k * d + c] = row[k * d + c] + A[r][k]
                        row[r * d + k] = row[r * d + k] - B[k][c]
                    eqs.append(row)
        ker = nullspace(F, eqs, d * d)
        if len(ker) != 1:
            raise AssertionError("%s: the intertwiner of %s x det is not unique" % (self.stem, g1))
        s = ker[0]
        S = [[s[r * d + c] for c in range(d)] for r in range(d)]
        first = next(S[r][c] for r in range(d) for c in range(d) if not S[r][c].is_zero())
        inv = first.inverse()
        S = LF.scale(S, inv)
        SS = LF.mat_mul(LF.dagger(S), S)
        if any(not SS[i][j].is_zero() for i in range(d) for j in range(d) if i != j) or \
                any(SS[i][i] != SS[0][0] for i in range(d)):
            raise AssertionError("%s: S^dagger S is not a multiple of 1" % self.stem)
        E = LF.mat_mul(blk["E"], S)
        J = (len(E) - 1) // 2
        Ng = self.N_vector(target)
        if Ng is None:
            # a complex pair (its first irrep, or the second): factor 1 (rotation/CONVENTIONS.md section 14.3 names a
            # factor for the real irreps only)
            tot = LF_sum(F, [(E[i][0] * E[i][0].conjugate()) * F_(2 * J, i) for i in range(2 * J + 1)])
            return dict(irrep=target, kappa=blk["kappa"], E=E, tot=tot, flipped=True, phase=F.one)
        th0 = theta_e([E[i][0] for i in range(2 * J + 1)], 2 * J)
        rhs = [LF_sum(F, [E[i][nu] * Ng[nu][0] for nu in range(d)]) for i in range(2 * J + 1)]
        i0 = next(i for i in range(2 * J + 1) if not rhs[i].is_zero())
        lam = th0[i0] / rhs[i0]
        xi = None
        for cand in (F.one, -F.one, F.i, -F.i):
            if cand.conjugate() * lam == cand:
                xi = cand
                break
        if xi is None:
            raise AssertionError("%s: no phase in {1, -1, i, -i}" % self.stem)
        E2 = LF.scale(E, xi)
        col = [E2[i][0] for i in range(2 * J + 1)]
        first = next(col[i] for i in reversed(range(2 * J + 1)) if not col[i].is_zero())
        cf = first.to_complex()
        if cf.real < -1e-12 or (abs(cf.real) < 1e-12 and cf.imag < 0):
            E2 = LF.scale(E2, -1)
            xi = -xi
        for mu in range(d):
            th = theta_e([E2[i][mu] for i in range(2 * J + 1)], 2 * J)
            for i in range(2 * J + 1):
                r = LF_sum(F, [E2[i][nu] * Ng[nu][mu] for nu in range(d)])
                if th[i] != r:
                    raise AssertionError("%s: a flipped block not adapted to time reversal" % self.stem)
        tot = LF_sum(F, [(E2[i][0] * E2[i][0].conjugate()) * F_(2 * J, i) for i in range(2 * J + 1)])
        return dict(irrep=target, kappa=blk["kappa"], E=E2, tot=tot, flipped=True, phase=xi)

    def product_copies(self, lam, d):
        """The copies of the vector corepresentations in D x D from the record's clebsch_gordan (section 38), the
        columns of the first irrep of each: dicts (irrep, kappa, separation, E (d^2 rows, Kronecker order),
        exchange sign)."""
        F = self.F
        prods = [p for p in self.rec["clebsch_gordan"]["products"] if p["a"] == lam and p["b"] == lam]
        if len(prods) != 1:
            raise AssertionError("%s: the product %s x %s" % (self.stem, lam, lam))
        out = []
        for cp in prods[0]["couplings"]:
            gid = cp["c"]
            dg = irrep_entry(self.rot, gid)["dim"]
            Emat = LF.zeros(F, d * d, dg)
            if "pointer" in cp:
                blk = resolve(cp["pointer"], self.own)
                ph = F.one if cp["phase"] == "1" else F.i
                for part in blk["partners"]:
                    mu = part["mu"] - 1
                    for t in part["terms"]:
                        Emat[(t["i"] - 1) * d + (t["k"] - 1)][mu] = ph * F.exact(t["e"])
            else:
                for part in cp["partners"]:
                    mu = part["mu"] - 1
                    if mu >= dg:
                        continue
                    for t in part["terms"]:
                        Emat[(t["i"] - 1) * d + (t["k"] - 1)][mu] = F.exact(t["e"])
            sym = all(Emat[i * d + k][c] == Emat[k * d + i][c] for c in range(dg) for i in range(d) for k in range(d))
            anti = all(Emat[i * d + k][c] == -Emat[k * d + i][c] for c in range(dg) for i in range(d)
                       for k in range(d))
            if sym == anti:
                raise AssertionError("%s: a copy in %s x %s neither symmetric nor antisymmetric" % (self.stem, lam,
                                                                                                   lam))
            out.append(dict(irrep=gid, kappa=cp["kappa"], separation=cp["separation"], E=Emat,
                            exchange=1 if sym else -1))
        return out


def rational_sqrt(q):
    q = Fr(q)
    a, b = q.numerator, q.denominator
    ra, rb = isqrt_exact(a), isqrt_exact(b)
    return Fr(ra, rb)


def isqrt_exact(n):
    from math import isqrt
    r = isqrt(n)
    if r * r != n:
        raise AssertionError("%d is not a square" % n)
    return r


def LF_sum(F, it):
    t = F.zero
    for x in it:
        t = t + x
    return t


def theta_e(e, twoJ, rule="III"):
    """Time reversal on e-coordinates over m = J..-J: e_m -> (-1)^m conj(e_-m) (rule III) or (-1)^(J+m)."""
    n = twoJ
    out = []
    for i in range(n + 1):
        twom = n - 2 * i
        j = n - i
        if rule == "III":
            s = (-1) ** ((twom // 2) % 2)
        else:
            s = (-1) ** (((n + twom) // 2) % 2)
        out.append(e[j].conjugate() * s)
    return out


def nullspace(F, eqs, n):
    """A basis of the solutions of the rows of `eqs` (each a list of n elements): one vector per free column of
    their reduced row echelon form."""
    ech = LF.Echelon(n)
    for r in eqs:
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


# ---------------------------------------------------------------- the levels
class Level:
    """A level: its matrices T(i) for every element in the convention in which functions move with the points
    (T(h) = M(h)^dagger, T(a) = U_a K, T(h a) = U_a conj(T(h)) with h applied first), in e-coordinates (the record's
    partner kets for a corepresentation; the monomials of D(j))."""

    def __init__(self, G, name, Mh, Ua, **info):
        self.G, self.name = G, name
        self.info = info
        F = G.F
        T = [None] * G.order
        for i, (u, t) in enumerate(G.elems):
            if t == 0:
                T[i] = LF.dagger(Mh[u])
        ainv = G.inv(G.a)
        for i, (u, t) in enumerate(G.elems):
            if t == 1:
                h = G.mul(i, ainv)
                if G.is_anti(h) or G.mul(h, G.a) != i:
                    raise AssertionError("%s: the coset of the representative" % G.stem)
                T[i] = LF.mat_mul(Ua, LF.conj(T[h]))
        self.T = T
        self.dim = len(T[0])

    def herm_char(self, i):
        W = self.T[i]
        if self.G.is_anti(i):
            return LF.trace(LF.mat_mul(W, LF.conj(W)))
        t = LF.trace(W)
        return t * t.conjugate()

    def kramers(self):
        F = self.G.F
        minus = LF.scale(LF.identity(F, self.dim), -1)
        for i in range(self.G.order):
            if self.G.is_anti(i):
                W = self.T[i]
                if LF.mat_equal(LF.mat_mul(W, LF.conj(W)), minus):
                    return True
        return False

    def law(self):
        """T(i j) = T(j) T(i) with the antiunitary rule (T(j) conj(T(i)) when j is antiunitary), exactly, on the
        products of generators with every element."""
        G = self.G
        for i in range(G.order):
            for j in G.generators():
                k = G.mul(i, j)
                Tj = self.T[j]
                rhs = LF.mat_mul(Tj, LF.conj(self.T[i]) if G.is_anti(j) else self.T[i])
                if not LF.mat_equal(self.T[k], rhs):
                    raise AssertionError("%s: the matrices of %s are not a corepresentation" % (G.stem, self.name))


def corep_level(G, cr):
    F = G.F
    lam, case = cr["irrep"], cr["case"]
    D = [mat(F, m) for m in irrep_entry(G.Hrec, lam)["matrices"]["by_element"]]
    d = len(D[0])
    a = G.a
    a2 = G.mul(a, a)
    Da2 = D[G.hinv[G.elems[a2][0]]]
    ainv = G.inv(a)
    Mh = {}
    for u in G.H:
        Dh = D[G.hinv[u]]
        if case == "a":
            Mh[u] = Dh
        elif case == "b":
            Mh[u] = LF.block_diag(Dh, Dh)
        else:
            i = G.idx[(u, 0)]
            c = G.mul(G.mul(a, i), ainv)
            Mh[u] = LF.block_diag(Dh, LF.conj(D[G.hinv[G.elems[c][0]]]))
    if case in ("a", "b"):
        Nf = cr["N"]
        if isinstance(Nf, str):
            Nm = G.N_from_block(Nf, d)
        else:
            Nm = LF.scale(mat(F, Nf["matrix"]), 1 / rational_sqrt(F.exact(Nf["N"]).as_fraction()))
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
        Dd = LF.dagger(Da2)
        for r in range(d):
            for c in range(d):
                Ua[r][d + c] = Dd[r][c]
            Ua[d + r][r] = F.one
    return Level(G, lam, Mh, Ua, kind="corep", case=case, irrep=lam, partner=cr.get("partner"))


def mono_action(F, U, twoJ):
    """U in SU(2) on the e-coordinates of the kets |J m>, m = J..-J (the monomials u^(J+m) v^(J-m))."""
    from math import comb
    a, b, c, d = U[0][0], U[0][1], U[1][0], U[1][1]
    n = twoJ
    D = LF.zeros(F, n + 1, n + 1)
    pa = [F.one]
    pb = [F.one]
    pc = [F.one]
    pd = [F.one]
    for _ in range(n):
        pa.append(pa[-1] * a)
        pb.append(pb[-1] * b)
        pc.append(pc[-1] * c)
        pd.append(pd[-1] * d)
    for col in range(n + 1):
        jp, jm = n - col, col
        for r in range(jp + 1):
            for s in range(jm + 1):
                row = n - (r + s)
                term = pa[r] * pc[jp - r] * pb[s] * pd[jm - s] * (comb(jp, r) * comb(jm, s))
                if not term.is_zero():
                    D[row][col] = D[row][col] + term
    return D


def restricted_level(G, twoJ):
    """D^(J,+) of the parent restricted to the group, e-coordinates of |J m>, m = J..-J; Theta by
    magnetic-double/CONVENTIONS.md section 41.1 (half-integer J) or magnetic/CONVENTIONS.md section 31.1."""
    F = G.F
    rule = "IV" if twoJ % 2 else "III"
    n = twoJ
    Th = LF.zeros(F, n + 1, n + 1)
    for col in range(n + 1):
        twom = n - 2 * col
        s = (-1) ** ((n - twom) // 2) if rule == "IV" else (-1) ** (twom // 2)
        Th[n - col][col] = F.int(s)
    Dj = {u: mono_action(F, G.su2(u), twoJ) for u in range(G.n)}
    Mh = {u: LF.dagger(Dj[u]) for u in G.H}
    ga = G.elems[G.a][0]
    Ua = LF.mat_mul(Th, LF.conj(Dj[ga]))
    name = "D(%d/2)" % twoJ if twoJ % 2 else "D(%d)" % (twoJ // 2)
    return Level(G, name, Mh, Ua, kind="restricted", twoJ=twoJ)


def levels(G):
    out = [corep_level(G, cr) for cr in G.rec["corepresentations"]]
    for twoJ in ((1, 3) if G.double else (2, 4)):
        out.append(restricted_level(G, twoJ))
    return out


# ---------------------------------------------------------------- counts and series
def class_table(lv):
    G = lv.G
    acc = {}
    for i in range(G.order):
        u, t = G.elems[i]
        key = (G.det[u], G.turn[u], t, lv.herm_char(i))
        acc[key] = acc.get(key, 0) + 1
    return acc


def _chi_l_seq(G, turn, n):
    """chi_l(turn) = sum_{|k| <= l} zeta^k for l = 0..n."""
    F = G.F
    z = G.turn_root(turn)
    zi = z.conjugate()
    out = []
    x, zp, zm = F.one, F.one, F.one
    for l in range(n + 1):
        if l:
            zp = zp * z
            zm = zm * zi
            x = x + zp + zm
        out.append(x)
    return out


def seq_A(lv, kind, n, ct):
    G = lv.G
    F = G.F
    tau = kind_tau(kind)
    acc = [F.zero] * (n + 1)
    for (det, turn, t, chi), cnt in ct.items():
        chis = _chi_l_seq(G, turn, n)
        w = chi * (cnt * (tau ** t))
        for l in range(n + 1):
            s = kind_parity(kind, l) if det == -1 else 1
            acc[l] = acc[l] + w * chis[l] * s
    return [as_count(a, G.order) for a in acc]


def as_count(a, order):
    q = (a * Fr(1, order)).as_fraction()
    if q.denominator != 1 or q < 0:
        raise AssertionError("a count that is not a nonnegative integer: %s" % q)
    return int(q)


def ident_seq(G, kind, n):
    """The couplings through the identity: the invariants of M in the quantity."""
    F = G.F
    tau = kind_tau(kind)
    acc = [F.zero] * (n + 1)
    for i in range(G.order):
        u, t = G.elems[i]
        chis = _chi_l_seq(G, G.turn[u], n)
        for l in range(n + 1):
            s = kind_parity(kind, l) if G.det[u] == -1 else 1
            acc[l] = acc[l] + chis[l] * (s * tau ** t)
    return [as_count(a, G.order) for a in acc]


def _h_seq(G, sig, turn, n):
    """h_k of sigma {1, zeta, 1/zeta}, k = 0..n."""
    F = G.F
    z = G.turn_root(turn)
    c = F.one + z + z.conjugate()
    e1, e2, e3 = c * sig, c, F.int(sig)
    h = [F.one]
    for k in range(1, n + 1):
        v = e1 * h[k - 1]
        if k >= 2:
            v = v - e2 * h[k - 2]
        if k >= 3:
            v = v + e3 * h[k - 3]
        h.append(v)
    return h


def seq_C(lv, X, n, ct):
    G = lv.G
    F = G.F
    acc = [F.zero] * (n + 1)
    for (det, turn, t, chi), cnt in ct.items():
        h = _h_seq(G, vec_sigma(X, det, -1 if t else 1), turn, n)
        w = chi * cnt
        for k in range(n + 1):
            acc[k] = acc[k] + w * h[k]
    return [as_count(a, G.order) for a in acc]


def seq_C2(lv, X, Y, deg, ct):
    G = lv.G
    F = G.F
    acc = {}
    for (det, turn, t, chi), cnt in ct.items():
        th = -1 if t else 1
        hX = _h_seq(G, vec_sigma(X, det, th), turn, deg)
        hY = _h_seq(G, vec_sigma(Y, det, th), turn, deg)
        w = chi * cnt
        # the degrees a, b >= 1 (those with a or b = 0 are the one-vector series), as in section 35.1
        for a in range(1, deg + 1):
            for b in range(1, deg + 1 - a):
                acc[(a, b)] = acc.get((a, b), F.zero) + w * hX[a] * hY[b]
    return {"%d,%d" % k: as_count(v, G.order) for k, v in sorted(acc.items())}


def closed_form(seq, P, power):
    """(N0, D0) with sum seq[k] t^k = N0/D0, D0 = (1 - t^P)^power, deg N0 < deg D0, tested against seq."""
    D0 = [Fr(1)]
    for _ in range(power):
        D0 = LF.poly_mul(D0, LF.one_minus_t(P))
    deg = P * power
    if len(seq) <= deg + P:
        raise AssertionError("a sequence too short for its closed form")
    S = [Fr(x) for x in seq[:deg]]
    N0 = LF.poly_mul(S, D0)[:deg]
    ex = LF.expand(N0, D0, len(seq) - 1)
    if [int(x) for x in ex] != list(seq) or any(x.denominator != 1 for x in ex):
        raise AssertionError("a series that its closed form does not reproduce")
    return N0, D0


def document_form(N0, D0, ndeg, P):
    """The form P(t)/prod (1 - t^a_i), a_i dividing 2P: a numerator with nonnegative integer coefficients first, then
    the least product, then the least a_1, a_2, ... (rotation/CONVENTIONS.md section 14)."""
    import itertools
    divs = [d for d in range(1, 2 * P + 1) if (2 * P) % d == 0]
    best = None
    for combo in itertools.combinations_with_replacement(divs, ndeg):
        Q = [Fr(1)]
        for a in combo:
            Q = LF.poly_mul(Q, LF.one_minus_t(a))
        q, r = LF.poly_divmod(LF.poly_mul(N0, Q), D0)
        if any(x != 0 for x in r):
            continue
        coeffs = LF.poly_trim(q)
        nonneg = all(c >= 0 and c.denominator == 1 for c in coeffs)
        prod = 1
        for a in combo:
            prod *= a
        key = (0 if nonneg else 1, prod, combo)
        if best is None or key < best[0]:
            best = (key, combo, coeffs)
    if best is None:
        raise AssertionError("no document form of a series")
    _, combo, coeffs = best
    if best[0][0]:
        raise AssertionError("a series without a numerator of nonnegative integers")
    if all(c == 0 for c in coeffs):
        coeffs = []             # the zero series
    return [int(c) for c in coeffs], list(combo)


def series_entry(seq_fn, P, power, upto):
    seq = seq_fn(power * P + P + 8)
    N0, D0 = closed_form(seq, P, power)
    num, den = document_form(N0, D0, power, P)
    # the document form against the counts, term by term
    Q = [Fr(1)]
    for a in den:
        Q = LF.poly_mul(Q, LF.one_minus_t(a))
    ex = LF.expand([Fr(x) for x in num], Q, upto)
    if [int(x) for x in ex] != seq[:upto + 1]:
        raise AssertionError("a document form that the counts contradict")
    return {"numerator": num, "denominator": den}, seq


# ---------------------------------------------------------------- the routes
def herm_check(ct, l):
    """+1 if the tensor (e-coordinates) is Hermitian, -1 if anti-Hermitian, 0 otherwise."""
    n = 2 * l + 1
    herm = anti = True
    keys = set(ct)
    for (i, j, mi) in list(keys):
        keys.add((j, i, n - 1 - mi))
    F = None
    for (i, j, mi) in keys:
        x = ct.get((i, j, mi))
        y = ct.get((j, i, n - 1 - mi))
        if F is None:
            F = (x or y).F
        x = x if x is not None else F.zero
        y = y if y is not None else F.zero
        s = (-1) ** ((l - mi) % 2)
        xc = x.conjugate() * s
        if y != xc:
            herm = False
        if y != -xc:
            anti = False
        if not herm and not anti:
            return 0
    return 1 if herm else (-1 if anti else 0)


def dagger_t(ct, l):
    n = 2 * l + 1
    out = {}
    for (i, j, mi), x in ct.items():
        m = l - mi
        out[(j, i, n - 1 - mi)] = x.conjugate() * ((-1) ** (m % 2))
    return out


def hermitian_parts(F, X, l):
    """X + X^dagger (xi = 1) and i (X - X^dagger) (xi = i), the nonzero ones."""
    out = []
    for xi, lab in ((F.one, "1"), (F.i, "i")):
        xX = {k: v * xi for k, v in X.items()}
        xXd = dagger_t(xX, l)
        ct = {}
        for k in sorted(set(xX) | set(xXd)):
            v = xX.get(k, F.zero) + xXd.get(k, F.zero)
            if not v.is_zero():
                ct[k] = v
        if ct:
            out.append((lab, ct))
    return out


def theta_col(E, mu, l):
    return theta_e([E[i][mu] for i in range(2 * l + 1)], 2 * l)


def route_copies(G, lv, kind, l):
    """Route 'copies' (magnetic type II, a corepresentation level): the record's copies of each corepresentation
    Gamma of M in D x D carried into the operators by Theta, A_mu = Y_mu conj(U_Theta), with the adapted copies of
    Gamma in D^(l,p); a pair of copies of the kind's time parity gives xi sum_mu A_mu (x) B_mu^dagger, a complex pair
    X + X^dagger and i (X - X^dagger) with X over the partners of its first irrep."""
    F = G.F
    d = lv.dim
    n = 2 * l + 1
    UTh = lv.T[G.a]
    p, tau = kind_parity(kind, l), kind_tau(kind)
    qblocks = G.blocks(l, p)
    copies = G.product_copies(lv.info["irrep"], d)
    theta2 = 1 if LF.mat_equal(LF.mat_mul(UTh, LF.conj(UTh)), LF.identity(F, d)) else -1
    cUTh = LF.conj(UTh)
    out = []
    for gid in G.vector_corep_order():
        Ng = G.N_vector(gid)
        pair = Ng is None
        if not pair:
            Wg = LF.conj(Ng)
        for cp in [c for c in copies if c["irrep"] == gid]:
            dg = len(cp["E"][0])
            Amu = []
            for mu in range(dg):
                Y = [[cp["E"][i * d + k][mu] for k in range(d)] for i in range(d)]
                Amu.append(LF.mat_mul(Y, cUTh))
            if pair:
                tA = theta2 * cp["exchange"]
            else:
                lhs = LF.dagger(Amu[0])
                rhs = LF.zeros(F, d, d)
                for nu in range(dg):
                    if not Wg[nu][0].is_zero():
                        rhs = [[rhs[i][j] + Amu[nu][i][j] * Wg[nu][0] for j in range(d)] for i in range(d)]
                if LF.mat_equal(lhs, rhs):
                    tA = 1
                elif LF.mat_equal(lhs, LF.scale(rhs, -1)):
                    tA = -1
                else:
                    raise AssertionError("%s: a copy of %s in %s x %s not adapted to time reversal" % (
                        G.stem, gid, lv.name, lv.name))
            if tA != tau:
                continue
            for qb in [b for b in qblocks if b["irrep"] == gid]:
                th = [theta_col(qb["E"], mu, l) for mu in range(dg)]
                ct = {}
                for i in range(d):
                    for j in range(d):
                        for mi in range(n):
                            s = F.zero
                            for mu in range(dg):
                                a_ = Amu[mu][i][j]
                                if not a_.is_zero() and not th[mu][mi].is_zero():
                                    s = s + a_ * th[mu][mi]
                            if not s.is_zero():
                                ct[(i, j, mi)] = s
                if pair:
                    for lab, ctp in hermitian_parts(F, ct, l):
                        out.append(dict(e=ctp, via=gid, kappa_op=cp["kappa"], kappa_q=qb["kappa"], xi=lab,
                                        time_parity=tA))
                    continue
                h = herm_check(ct, l)
                if h == 0:
                    raise AssertionError("%s: a coupling of %s not Hermitian up to i" % (G.stem, lv.name))
                xi = "1"
                if h == -1:
                    xi = "i"
                    ct = {k: v * F.i for k, v in ct.items()}
                out.append(dict(e=ct, via=gid, kappa_op=cp["kappa"], kappa_q=qb["kappa"], xi=xi, time_parity=tA))
    return out


def racah_S(tj1, tj2, tJ, tm1, tm2):
    """The rational sum of Racah's formula; the arguments are twice the angular momenta."""
    a = (tj1 + tj2 - tJ) // 2
    b = (tj1 - tm1) // 2
    c = (tj2 + tm2) // 2
    d_ = (tJ - tj2 + tm1) // 2
    e = (tJ - tj1 - tm2) // 2
    s = Fr(0)
    for t in range(0, 200):
        if a - t < 0 or b - t < 0 or c - t < 0:
            break
        args = [t, a - t, b - t, c - t, d_ + t, e + t]
        if min(args) < 0:
            continue
        den = 1
        for x in args:
            den *= factorial(x)
        s += Fr((-1) ** t, den)
    return s


def operator_copies_j(G, twoj):
    """The copies of the corepresentations of M among the unit tensor operators of D(j): (irrep, k, kappa, block),
    numbered by kappa_op over k = 0..2j and the blocks' kappa, for each irrep."""
    out = {}
    for k in range(0, twoj + 1):
        for ob in G.blocks(k, 1):
            out.setdefault(ob["irrep"], []).append((k, ob))
    return out


def route_multipoles(G, lv, kind, l):
    """Route 'multipoles' (magnetic type II, D(j)): the adapted copies of Gamma at rank k applied to the unit tensor
    operators T^(k)_q(j) = sum (-1)^(j - m') <j m, j -m'|k q> |j m><j m'| (parity even, time parity (-1)^k) paired
    with the adapted copies of Gamma in D^(l,p)."""
    F = G.F
    twoj = lv.info["twoJ"]
    d = twoj + 1
    n = 2 * l + 1
    p, tau = kind_parity(kind, l), kind_tau(kind)
    qblocks = G.blocks(l, p)
    opc = operator_copies_j(G, twoj)
    out = []
    for gid in G.vector_corep_order():
        pair = G.vector_case(gid) == "c"
        for kop, (k, ob) in enumerate(opc.get(gid, []), start=1):
            if (-1) ** k != tau:
                continue
            dg = len(ob["E"][0])
            for qb in [b for b in qblocks if b["irrep"] == gid]:
                th = [theta_col(qb["E"], mu, l) for mu in range(dg)]
                ct = {}
                for a in range(d):
                    tma = twoj - 2 * a
                    for b in range(d):
                        tmb = twoj - 2 * b
                        tq = tma - tmb
                        if abs(tq) > 2 * k:
                            continue
                        q = tq // 2
                        S = racah_S(twoj, twoj, 2 * k, tma, -tmb)
                        if S == 0:
                            continue
                        sign = (-1) ** (((twoj - tmb) // 2) % 2)
                        row_q = k - q
                        Fq = F_(2 * k, row_q)
                        for mi in range(n):
                            s = F.zero
                            for mu in range(dg):
                                x = ob["E"][row_q][mu]
                                if not x.is_zero() and not th[mu][mi].is_zero():
                                    s = s + x * th[mu][mi]
                            if not s.is_zero():
                                ct[(a, b, mi)] = s * (sign * Fq * S)
                if not ct:
                    continue
                if pair:
                    for lab, ctp in hermitian_parts(F, ct, l):
                        out.append(dict(e=ctp, via=gid, kappa_op=kop, kappa_q=qb["kappa"], xi=lab,
                                        time_parity=(-1) ** k))
                    continue
                h = herm_check(ct, l)
                if h == 0:
                    raise AssertionError("%s: a coupling of %s not Hermitian up to i" % (G.stem, lv.name))
                xi = "1"
                if h == -1:
                    xi = "i"
                    ct = {kk: v * F.i for kk, v in ct.items()}
                out.append(dict(e=ct, via=gid, kappa_op=kop, kappa_q=qb["kappa"], xi=xi, time_parity=(-1) ** k))
    return out


class Action:
    """The action of the group on coupling tensors in e-coordinates: c[mu][nu][m] -> the coefficients of g H g^-1,
    H = sum c |mu><nu| (x) T_m, T_m in e-coordinates (the monomial action of the SU(2) part, the parity p on an
    improper element; an antiunitary element conjugates and reverses m with (-1)^m and tau)."""

    def __init__(self, G, lv, kind, l):
        self.G, self.lv, self.l = G, lv, l
        self.n = 2 * l + 1
        self.tau = kind_tau(kind)
        self.p = kind_parity(kind, l)
        self._D = {}

    def Dp(self, u):
        D = self._D.get(u)
        if D is None:
            D = mono_action(self.G.F, self.G.su2(u), 2 * self.l)
            self._D[u] = D
        return D

    def apply(self, i, ct):
        """g c for a sparse tensor ct {(mu, nu, mi): e}."""
        G, l, n = self.G, self.l, self.n
        F = G.F
        u, t = G.elems[i]
        W = self.lv.T[i]
        Wc = LF.conj(W)
        D = self.Dp(u)
        par = self.p if G.det[u] == -1 else 1
        d = self.lv.dim
        out = {}
        if t == 0:
            # c'[a, b, m'] = par sum W[a, mu] conj(W[b, nu]) D[m', m] c[mu, nu, m]
            for (mu, nu, mi), x in ct.items():
                for a in range(d):
                    wa = W[a][mu]
                    if wa.is_zero():
                        continue
                    xa = x * wa
                    for b in range(d):
                        wb = Wc[b][nu]
                        if wb.is_zero():
                            continue
                        xab = xa * wb
                        for mp in range(n):
                            dm = D[mp][mi]
                            if not dm.is_zero():
                                key = (a, b, mp)
                                out[key] = out.get(key, F.zero) + xab * dm
            if par != 1:
                out = {k: -v for k, v in out.items()}
            return {k: v for k, v in out.items() if not v.is_zero()}
        # antiunitary: c'[a, b, m'] = tau par (-1)^m' sum W[a, mu] conj(W[b, nu]) conj(D[-m', m]) conj(c[mu, nu, m])
        tp = self.tau * par
        for (mu, nu, mi), x in ct.items():
            xc = x.conjugate()
            for a in range(d):
                wa = W[a][mu]
                if wa.is_zero():
                    continue
                xa = xc * wa
                for b in range(d):
                    wb = Wc[b][nu]
                    if wb.is_zero():
                        continue
                    xab = xa * wb
                    for mp in range(n):
                        dm = D[n - 1 - mp][mi]
                        if not dm.is_zero():
                            s = (-1) ** ((l - mp) % 2) * tp
                            key = (a, b, mp)
                            v = xab * dm.conjugate()
                            out[key] = out.get(key, F.zero) + (v if s == 1 else -v)
        return {k: v for k, v in out.items() if not v.is_zero()}


def real_coords(F, ct, d, l):
    """The real coordinates of a Hermitian tensor in key order: for each key (mu, nu, mi) whose conjugate key
    (nu, mu, n - 1 - mi) is not earlier, e (a self-conjugate key) or Re e, Im e."""
    n = 2 * l + 1
    out = []
    for i in range(d):
        for j in range(d):
            for mi in range(n):
                k2 = (j, i, n - 1 - mi)
                if k2 < (i, j, mi):
                    continue
                x = ct.get((i, j, mi), F.zero)
                if k2 == (i, j, mi):
                    out.append(x.real())
                else:
                    out.append(x.real())
                    out.append(x.imag())
    return out


def from_coords(F, v, d, l):
    """The Hermitian tensor of real coordinates v (real_coords' order)."""
    n = 2 * l + 1
    ct = {}
    pos = 0
    for i in range(d):
        for j in range(d):
            for mi in range(n):
                k2 = (j, i, n - 1 - mi)
                if k2 < (i, j, mi):
                    continue
                if k2 == (i, j, mi):
                    x = v[pos]
                    pos += 1
                    if not x.is_zero():
                        ct[(i, j, mi)] = x
                else:
                    x = v[pos] + v[pos + 1] * F.i
                    pos += 2
                    if not x.is_zero():
                        s = (-1) ** ((l - mi) % 2)
                        ct[(i, j, mi)] = x
                        ct[k2] = x.conjugate() * s
    return ct


def param_tensors(F, d, l):
    """The unit Hermitian tensors of the real coordinates, in key order."""
    n = 2 * l + 1
    out = []
    for i in range(d):
        for j in range(d):
            for mi in range(n):
                k2 = (j, i, n - 1 - mi)
                if k2 < (i, j, mi):
                    continue
                s = (-1) ** ((l - mi) % 2)
                if k2 == (i, j, mi):
                    out.append({(i, j, mi): F.one})
                else:
                    out.append({(i, j, mi): F.one, k2: F.int(s)})
                    out.append({(i, j, mi): F.i, k2: F.i * (-s)})
    return out


def route_solve(G, lv, kind, l, count):
    """The reduced row echelon basis of the invariant Hermitian tensors over the real coordinates in key order (the
    copy rule of magnetic type III before the bases adapted to a; a test of the spans of route 'inherited').  The
    invariants are spanned by the averages over the group of the unit tensors, projected one by one in key order until
    their span has the dimension that the count gives."""
    F = G.F
    d = lv.dim
    if count == 0:
        return []
    act = Action(G, lv, kind, l)
    Hel = [i for i in range(G.order) if not G.is_anti(i)]
    a = G.a
    nc = d * d * (2 * l + 1)
    ech = LF.Echelon(nc)
    for prm in param_tensors(F, d, l):
        # (1 + a)/2 then the average over H: the average over M
        start = dict(prm)
        for k, v in act.apply(a, prm).items():
            start[k] = start.get(k, F.zero) + v
        acc = {}
        for h in Hel:
            for k, v in act.apply(h, start).items():
                acc[k] = acc.get(k, F.zero) + v
        acc = {k: v for k, v in acc.items() if not v.is_zero()}
        if not acc:
            continue
        ech.add(real_coords(F, acc, d, l))
        if ech.rank() == count:
            break
    if ech.rank() != count:
        raise AssertionError("%s: %s, %s rank %d: the projections span %d of %d invariants" % (
            G.stem, lv.name, kind, l, ech.rank(), count))
    return [dict(e=from_coords(F, row, d, l)) for row in ech.basis()]


# ---------------------------------------------------------------- tests and output
def weight(lv, l, key):
    i, j, mi = key
    w = F_(2 * l, mi)
    if lv.info["kind"] == "restricted":
        tj = lv.info["twoJ"]
        w *= F_(tj, i) * F_(tj, j)
    return w


def assert_couplings(G, lv, kind, l, cps, count):
    """Exactly: every coupling invariant under the generators, Hermitian, and the couplings independent and as many
    as the count."""
    if len(cps) != count:
        raise AssertionError("%s: %s, %s rank %d: %d couplings, count %d" % (G.stem, lv.name, kind, l, len(cps),
                                                                            count))
    act = Action(G, lv, kind, l)
    gens = G.generators()
    F = G.F
    vecs = []
    for cp in cps:
        ct = cp["e"]
        if herm_check(ct, l) != 1:
            raise AssertionError("%s: %s, %s rank %d: a coupling not Hermitian" % (G.stem, lv.name, kind, l))
        for g in gens:
            img = act.apply(g, ct)
            if set(img) != set(ct) or any(img[k] != ct[k] for k in ct):
                raise AssertionError("%s: %s, %s rank %d: a coupling not invariant" % (G.stem, lv.name, kind, l))
        vecs.append(real_coords(F, ct, lv.dim, l))
    if LF.rank(vecs) != len(cps):
        raise AssertionError("%s: %s, %s rank %d: dependent couplings" % (G.stem, lv.name, kind, l))


def tensor_json(lv, l, ct):
    """{"mu,nu,m": {"e", "r"}}: c = e sqrt(r), r = w / Nn, Nn = sum |e|^2 w."""
    F = lv.G.F
    Nn = F.zero
    for key, x in ct.items():
        Nn = Nn + x * x.conjugate() * weight(lv, l, key)
    if Nn.is_zero() or Nn.conjugate() != Nn:
        raise AssertionError("a coupling of norm 0, or of a norm that is not real")
    inv = Nn.inverse()
    out = {}
    for (i, j, mi), x in ct.items():
        r = inv * weight(lv, l, (i, j, mi))
        out["%d,%d,%d" % (i + 1, j + 1, l - mi)] = {"e": x.to_json(), "r": r.to_json()}
    return out


def herm_coords(F, X, d):
    v = [X[j][j].real() for j in range(d)]
    for j in range(d):
        for k in range(j + 1, d):
            v.append(X[j][k].real())
            v.append(X[j][k].imag())
    return v


def m_matrices(F, ct, d, l):
    """The matrices E_m (m = l..-l) of a tensor in e-coordinates."""
    n = 2 * l + 1
    out = [LF.zeros(F, d, d) for _ in range(n)]
    for (i, j, mi), x in ct.items():
        out[mi][i][j] = x
    return out


def g_numbers(F, lv, cps1):
    """The operator span and the g-matrix rank from the couplings to a magnetic rank-1 quantity, in e-coordinates
    (a congruence by a fixed positive diagonal matrix and real factors per coupling and component, which change
    neither number): X_x = E_-1 - E_+1, X_y = -i (E_+1 + E_-1), X_z = E_0."""
    d = lv.dim
    per = []
    ops = []
    for cp in cps1:
        Ep, E0, Em = m_matrices(F, cp["e"], d, 1)
        Xx = [[Em[i][j] - Ep[i][j] for j in range(d)] for i in range(d)]
        Xy = [[(Ep[i][j] + Em[i][j]) * (-F.i) for j in range(d)] for i in range(d)]
        Xz = E0
        per.append((Xx, Xy, Xz))
        ops += [herm_coords(F, X, d) for X in (Xx, Xy, Xz)]
    span = LF.rank(ops)
    best = 0
    if per:
        for choice in (lambda k: k + 1, lambda k: (k + 1) ** 2 + 3, lambda k: (2 * k + 3) ** 3 - k):
            a = [choice(k) for k in range(len(per))]
            cols = []
            for c in range(3):
                Y = [[F.zero] * d for _ in range(d)]
                for k in range(len(per)):
                    Y = [[Y[i][j] + per[k][c][i][j] * a[k] for j in range(d)] for i in range(d)]
                cols.append(herm_coords(F, Y, d))
            best = max(best, LF.rank(cols))
    return span, best


def traceless_span(F, cps, d, l):
    """The traceless Hermitian operators reached by the components of the couplings (a two-dimensional level)."""
    vecs = []
    for cp in cps:
        for X in m_matrices(F, cp["e"], d, l):
            Xd = LF.dagger(X)
            for Y in ([[(X[i][j] + Xd[i][j]) * Fr(1, 2) for j in range(d)] for i in range(d)],
                      [[(X[i][j] - Xd[i][j]) * (-F.i) * Fr(1, 2) for j in range(d)] for i in range(d)]):
                tr = LF.trace(Y) * Fr(1, d)
                Y = [[Y[i][j] - (tr if i == j else F.zero) for j in range(d)] for i in range(d)]
                vecs.append(herm_coords(F, Y, d))
    return vecs


def herm_decomposition(G, lv):
    """The operators on the level: in magnetic type II by time parity as corepresentations of M (the real irreps of G,
    a complex pair under its first irrep), in magnetic type III as the irreps of G over R (through M = G)."""
    F = G.F
    rot = G.rot
    cls = {c["id"]: k for k, c in enumerate(rot["character_table"]["classes"])}
    elcls = [cls[it["class_id"]] for it in rot["elements"]["items"]]
    irreps = rot["character_table"]["irreps"]
    chis = {x["id"]: [F.exact(v) for v in x["chi"]] for x in irreps}
    n = G.n
    herm = {G.elems[i]: lv.herm_char(i) for i in range(G.order)}

    def mult(charfun):
        out = []
        for x in irreps:
            if x.get("conjugate_of") is not None and irreps.index(x) > [y["id"] for y in irreps].index(
                    x["conjugate_of"]):
                continue
            s = F.zero
            ch = chis[x["id"]]
            for u in range(n):
                s = s + charfun(u) * ch[elcls[G.base[u]]].conjugate()
            m = (s * Fr(1, n)).as_fraction()
            if m.denominator != 1 or m < 0:
                raise AssertionError("%s: a multiplicity %s in the operators of %s" % (G.stem, m, lv.name))
            if m:
                out.append((x["id"], int(m)))
        return out
    if G.mtype == "III":
        def ch(u):
            return herm[(u, 0)] if (u, 0) in herm else herm[(u, 1)]
        return {"terms": [{"irrep": i, "multiplicity": m} for i, m in mult(ch)]}
    even = mult(lambda u: (herm[(u, 0)] + herm[(u, 1)]) * Fr(1, 2))
    odd = mult(lambda u: (herm[(u, 0)] - herm[(u, 1)]) * Fr(1, 2))
    return {"even": [{"corepresentation": i, "multiplicity": m} for i, m in even],
            "odd": [{"corepresentation": i, "multiplicity": m} for i, m in odd]}


def level_result(G, lv, ident, route=None, corep_levels=None):
    """The record's entry and vector series of a level and its couplings for the file; `route` the inherited copy rule
    of a group of magnetic type III (lc_type3.Route), with the record's corepresentation levels."""
    F = G.F
    ct = class_table(lv)
    P = G.period()
    entry = {"level": lv.name, "dimension": lv.dim, "kramers": lv.kramers()}
    if lv.info["kind"] == "corep":
        entry["case"] = lv.info["case"]
        if lv.info["case"] == "c":
            entry["blocks"] = [lv.info["irrep"], lv.info["partner"]]
    entry["operators"] = herm_decomposition(G, lv)
    counts, series = {}, {}
    for kind in KINDS:
        s, seq = series_entry(lambda N, k=kind: seq_A(lv, k, N, ct), P, 2, LCHECK)
        series[kind] = s
        counts[kind] = seq
    entry["rows"] = {k: {"count": counts[k][:LMAX + 1]} for k in KINDS}
    entry["series"] = series
    rows = {}
    cps_by = {}
    for kind in KINDS:
        rows[kind] = {"couplings": []}
        for l in range(LMAX + 1):
            cnt = counts[kind][l]
            if G.mtype == "III":
                cps = route.couplings(lv, kind, l, corep_levels)
            elif lv.info["kind"] == "corep":
                cps = route_copies(G, lv, kind, l)
            else:
                cps = route_multipoles(G, lv, kind, l)
            assert_couplings(G, lv, kind, l, cps, cnt)
            cps_by[(kind, l)] = cps
            out = []
            for c, cp in enumerate(cps, start=1):
                item = {"copy": c}
                for key in ("via", "kappa_op", "kappa_q", "unit", "xi", "time_parity"):
                    if key in cp:
                        item[key] = cp[key]
                item["c"] = tensor_json(lv, l, cp["e"])
                out.append(item)
            rows[kind]["couplings"].append(out)
    # properties
    span, grank = g_numbers(F, lv, cps_by[("magnetic", 1)])
    props = {"operator_span": span, "g_matrix_rank": grank}
    if lv.dim == 2:
        s1 = traceless_span(F, cps_by[("magnetic", 1)], 2, 1)
        s3 = traceless_span(F, cps_by[("magnetic", 3)], 2, 3)
        r1 = LF.rank(s1)
        r13 = LF.rank(s1 + s3)
        props["dipolar"] = r1
        props["octupolar"] = r13 - r1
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
    # vector series
    vs = {"level": lv.name, "series": {}, "bivariate": []}
    for X in VECTORS:
        s, _ = series_entry(lambda N, x=X: seq_C(lv, x, N, ct), P, 3, NCHECK)
        vs["series"][X] = s
    for X, Y in PAIRS:
        vs["bivariate"].append({"vectors": [X, Y], "counts": seq_C2(lv, X, Y, BIDEG, ct)})
    return entry, vs, {"level": lv.name, "rows": rows}


def compute(catalogue, stem, rec):
    """(level_couplings for the record, vector_series, the file's content) of a finite record of magnetic or
    magnetic-double."""
    route = None
    if rec["group"]["magnetic_type"] == "III":
        # the inherited copy rule on the bases adapted to the representative, in the field of those bases
        from . import bw_bases, lc_type3
        bw = bw_bases.BW(catalogue, stem, rec)
        G = bw.G
        route = lc_type3.Route(bw)
    else:
        G = Group(catalogue, stem, rec)
    ident = {k: ident_seq(G, k, FIRST_MAX) for k in KINDS}
    entries, series, files = [], [], []
    lvs = levels(G)
    corep_levels = {lv.info["irrep"]: lv for lv in lvs if lv.info["kind"] == "corep"}
    for lv in lvs:
        lv.law()
        e, v, f = level_result(G, lv, ident, route, corep_levels)
        entries.append(e)
        series.append(v)
        files.append(f)
    _read.cache_clear()                 # the records read are kept for one record only
    rel = "%s/%s.json.gz" % (DIR, stem)
    field = {"file": rel, "levels": entries}
    content = {"schema": tag(catalogue), "group": stem, "levels": files}
    return field, series, content


def add_to_record(catalogue, stem, rec):
    """Add level_couplings and vector_series to a finite record being built and write its file."""
    field, series, content = compute(catalogue, stem, rec)
    rec["level_couplings"] = field
    rec["vector_series"] = series
    serialize.write_json_gz(names.catalogue_path(catalogue, field["file"]), content)
    return rec
