"""The couplings of a level of the finite records of volumes I and II (the catalogues rotation and double): the fields
`level_couplings` and `vector_series` and the gzipped files data/level_couplings/<record>.json.gz (rotation/
CONVENTIONS.md section 13.4, double/CONVENTIONS.md section 26.5).

A group of volume I or II is a magnetic group of type I: it has no antiunitary element.  A level is an irrep of the
group (single-valued in rotation, spinor in double), every one of the record's irreps, or the restriction D(j) of
D^(j,+) of the parent (j = 1, 2 in rotation; j = 1/2, 3/2 in double).  Without time reversal the four kinds of volume
III merge in pairs: a quantity of rank l is polar (parity (-1)^l: the electric and the magnetic toroidal kinds) or
axial (parity -(-1)^l: the electric toroidal and the magnetic kinds).

The code is that of level_couplings.py (section 35.2 of volume III) on the unitary group, read from the records only:
the record being built and, through its pointers, the records of volumes I and II (the SU(2) part of every element).
Every value is exact, in one cyclotomic field per record, and every loop follows the order of the records, so a
rebuild writes the same bytes.  The copy rule is the inherited one of magnetic type II without time reversal (route
'copies'): a copy of an irrep Gamma of G in the operators on a level Lambda is a copy of the record's Clebsch-Gordan
table in Lambda x Lambda' (Lambda' the irrep conjugate to Lambda, Lambda itself when its Frobenius-Schur indicator is
not 0) carried into the operators by the record's invariant of Lambda x Lambda': each column Y read as a matrix,
A = Y N^dagger with N = sqrt(d) C, C the block of Lambda x Lambda' into the trivial irrep.  A copy of Gamma in the
quantity is volume I's block at J = l (flipped at the parity -(-1)^l).  A real Gamma gives xi sum_mu A_mu (x)
B_mu^dagger, xi = 1 or i the factor that makes it Hermitian; a complex pair X + X^dagger and i (X - X^dagger), X over
the partners of its first irrep.  On a restriction D(j) the copies in the operators are the blocks at the ranks
k = 0..2j applied to the unit tensor operators (route 'multipoles').  Every set of couplings is tested exactly:
invariant under the generators, Hermitian, independent and as many as the count."""
from fractions import Fraction as Fr
from math import lcm

from .. import names, serialize
from . import lc_field as LF
from . import level_couplings as LC

KINDS = ("polar", "axial")
VECTORS = ("polar", "axial")
PAIRS = (("polar", "polar"), ("polar", "axial"), ("axial", "axial"))
# the kind and the vector of level_couplings.py of the same parity: a group of type I has no antiunitary element, so
# the time parity never enters a sum
LC_KIND = {"polar": "electric", "axial": "electric-toroidal"}
LC_VECTOR = {"polar": "polar_even", "axial": "axial_even"}
LMAX = LC.LMAX
LCHECK = LC.LCHECK
NCHECK = LC.NCHECK
BIDEG = LC.BIDEG
FIRST_MAX = LC.FIRST_MAX
DIR = LC.DIR
SPINS = {"rotation": (2, 4), "double": (1, 3)}      # 2j of the restrictions


def tag(catalogue):
    """The schema tag of a file of couplings: point-group-atlas/level-couplings/1 (rotation) and
    point-group-atlas/double/level-couplings/1."""
    if catalogue == "rotation":
        return "point-group-atlas/level-couplings/1"
    return "point-group-atlas/%s/level-couplings/1" % catalogue


def kind_parity(kind, l):
    """The parity of a quantity of the kind and rank l: (-1)^l (polar) or -(-1)^l (axial)."""
    return (-1) ** l if kind == "polar" else -(-1) ** l


# ---------------------------------------------------------------- the group
class UGroup(LC.Group):
    """A group of type I read from a record of rotation (G) or double (2G), with the attributes of
    level_couplings.Group: the elements as pairs (u, 0), no representative, the field, the SU(2) matrix (the canonical
    lift (g, 0) of the record of 2G for an element of G), the determinant and the turn of the rotation part of every
    element, and volume I's blocks."""

    def __init__(self, catalogue, stem, rec):
        self.catalogue, self.stem, self.rec = catalogue, stem, rec
        self.own = (catalogue, stem, rec)
        self.double = catalogue == "double"
        self.mtype = "I"
        if self.double:
            self.dbl = rec
            self.rot = LC.record_of(rec["group"]["cover_of"])
        else:
            self.rot = rec
            self.dbl = LC._read("double", names.preimage_stem(stem))
        self.M3 = None
        self.Grec = self.Hrec = self.dbl if self.double else self.rot
        E_ = self.Grec["elements"]
        items = E_["items"]
        n = len(items)
        self.n = n
        self.table = E_["multiplication_table"]
        self.base = [it["base"] for it in items] if self.double else list(range(n))
        rit = self.rot["elements"]["items"]
        self.hmap = list(range(n))
        self.hinv = {x: x for x in range(n)}
        self.H = list(range(n))
        acc = {4}
        LC.conductors(rit, acc)
        LC.conductors(self.dbl["elements"]["items"], acc)
        LC.conductors(self.Grec["character_table"]["irreps"], acc)
        LC.conductors(self.rot["character_table"]["irreps"], acc)
        LC.conductors(self.Grec["clebsch_gordan"]["products"], acc)
        LC.conductors(self.rot["clebsch_gordan"]["products"], acc)
        for it in rit:
            acc.add(int(it["angle"][1]))
            acc.add(2 * int(it["angle"][1]))
        LC.conductors(self.rot.get("subduction_basis", {}).get("enumerated", {}), acc)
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
            self._su2 = [LF.transpose(LC.mat(F, it["matrix"])) for it in items]
        else:
            self._su2 = [LF.transpose(LC.mat(F, ditems[2 * x]["matrix"])) for x in range(n)]
        self.e = E_.get("identity_index", 0)
        self.z = self.e
        self.elems = [(u, 0) for u in range(n)]
        self.idx = {x: i for i, x in enumerate(self.elems)}
        self.order = n
        self.a = None
        self._mul = {}
        self._ops = {}

    # -- the irreps of G over R (volume I's), in the record's order
    def vector_corep_order(self):
        irr = self.rot["character_table"]["irreps"]
        ids = [x["id"] for x in irr]
        return [x["id"] for x in irr
                if x.get("conjugate_of") is None or ids.index(x["id"]) < ids.index(x["conjugate_of"])]

    def vector_case(self, gid):
        return "c" if LC.irrep_entry(self.rot, gid).get("conjugate_of") is not None else "a"

    def N_vector(self, gid):
        """N = sqrt(d) times the block of Gamma x Gamma into the trivial irrep (rotation/CONVENTIONS.md section 14), for
        a real irrep Gamma of G; None for a complex one."""
        if self.vector_case(gid) == "c":
            return None
        d = LC.irrep_entry(self.rot, gid)["dim"]
        return invariant_n(self.F, self.rot, gid, gid, d)

    def matrices(self, gid):
        """The record's matrices of the irrep gid of the group (rotation: G; double: 2G)."""
        return [LC.mat(self.F, m) for m in LC.irrep_entry(self.Grec, gid)["matrices"]["by_element"]]

    def operator_copies(self, lam, d):
        """The copies of the irreps of G over R in the operators on the level lam of dimension d: [(Gamma, kappa,
        [A_mu])], A_mu = Y_mu N^dagger with Y_mu the column mu of a copy of Gamma in Lambda x Lambda' read as a matrix
        (row: the partner of Lambda, column: that of Lambda') and N = sqrt(d) C (C the block of Lambda x Lambda' into the
        trivial irrep), in the order of the record's couplings."""
        if lam in self._ops:
            return self._ops[lam]
        F = self.F
        ent = LC.irrep_entry(self.Grec, lam)
        mate = ent.get("conjugate_of") or lam
        prods = [p for p in self.Grec["clebsch_gordan"]["products"]
                 if (p["a"], p["b"]) in ((lam, mate), (mate, lam))]
        if len(prods) != 1:
            raise AssertionError("%s: the product %s x %s" % (self.stem, lam, mate))
        prod = prods[0]
        swap = prod["a"] != lam
        triv = self.rot["character_table"]["irreps"][0]["id"]
        Nm = None
        copies = []
        for cp in prod["couplings"]:
            gid = cp["c"]
            dg = LC.irrep_entry(self.rot, gid)["dim"]
            Y = [LF.zeros(F, d, d) for _ in range(dg)]
            for part in cp["partners"]:
                mu = part["mu"] - 1
                if mu >= dg:
                    continue
                for t in part["terms"]:
                    i, k = t["i"] - 1, t["k"] - 1
                    if swap:
                        i, k = k, i
                    Y[mu][i][k] = F.exact(t["e"])
            if gid == triv:
                if Nm is not None:
                    raise AssertionError("%s: two invariants in %s x %s" % (self.stem, lam, mate))
                r = LC.rational_sqrt(Fr(d) / F.exact(cp["N"]).as_fraction())
                Nm = LF.scale(Y[0], r)
            copies.append((gid, cp["kappa"], Y))
        if Nm is None:
            raise AssertionError("%s: no invariant in %s x %s" % (self.stem, lam, mate))
        if not LF.mat_equal(LF.mat_mul(Nm, LF.dagger(Nm)), LF.identity(F, d)):
            raise AssertionError("%s: N of %s x %s is not unitary" % (self.stem, lam, mate))
        # N^dagger carries the second factor onto the conjugate of the first: conj(D') N^dagger = N^dagger D
        Mt = LF.dagger(Nm)
        D, Dm = self.matrices(lam), self.matrices(mate)
        for u in self.generators():
            if not LF.mat_equal(LF.mat_mul(LF.conj(Dm[u]), Mt), LF.mat_mul(Mt, D[u])):
                raise AssertionError("%s: N^dagger does not carry %s onto the conjugate of %s" % (self.stem, mate,
                                                                                                  lam))
        out = []
        order = {g: k for k, g in enumerate(self.vector_corep_order())}
        for gid, kappa, Y in copies:
            if gid not in order:
                continue            # the second irrep of a complex pair: X^dagger of the first
            out.append((gid, kappa, [LF.mat_mul(y, Mt) for y in Y]))
        self._ops[lam] = out
        return out


def invariant_n(F, rec, a, b, d):
    """sqrt(d) times the block of a x b into the trivial irrep of a record's table (row: the partner of a)."""
    triv = rec["character_table"]["irreps"][0]["id"]
    prods = [p for p in rec["clebsch_gordan"]["products"] if (p["a"], p["b"]) in ((a, b), (b, a))]
    if len(prods) != 1:
        raise AssertionError("the product %s x %s" % (a, b))
    swap = prods[0]["a"] != a
    for cp in prods[0]["couplings"]:
        if cp["c"] != triv:
            continue
        Nm = LF.zeros(F, d, d)
        for t in cp["partners"][0]["terms"]:
            i, k = t["i"] - 1, t["k"] - 1
            if swap:
                i, k = k, i
            Nm[i][k] = F.exact(t["e"])
        return LF.scale(Nm, LC.rational_sqrt(Fr(d) / F.exact(cp["N"]).as_fraction()))
    raise AssertionError("no invariant in %s x %s" % (a, b))


# ---------------------------------------------------------------- the levels
class ULevel:
    """A level: its matrices T(g) = M(g)^dagger for every element (functions move with the points), in
    e-coordinates (the record's partner kets of an irrep; the monomials of D(j))."""

    def __init__(self, G, name, T, **info):
        self.G, self.name, self.T, self.info = G, name, T, info
        self.dim = len(T[0])

    def herm_char(self, i):
        t = LF.trace(self.T[i])
        return t * t.conjugate()

    def law(self):
        """T(i j) = T(j) T(i), exactly, on the products of the generators with every element."""
        G = self.G
        for i in range(G.order):
            for j in G.generators():
                if not LF.mat_equal(self.T[G.mul(i, j)], LF.mat_mul(self.T[j], self.T[i])):
                    raise AssertionError("%s: the matrices of %s are not a representation" % (G.stem, self.name))


def irrep_level(G, lam):
    T = [LF.dagger(m) for m in G.matrices(lam)]
    return ULevel(G, lam, T, kind="corep", irrep=lam)


def restricted_level(G, twoJ):
    """D^(J,+) of the parent restricted to the group, on the e-coordinates of |J m>, m = J..-J."""
    T = [LC.mono_action(G.F, G.su2(u), twoJ) for u in range(G.n)]
    name = "D(%d/2)" % twoJ if twoJ % 2 else "D(%d)" % (twoJ // 2)
    return ULevel(G, name, T, kind="restricted", twoJ=twoJ)


def levels(G):
    out = [irrep_level(G, x["id"]) for x in G.Grec["character_table"]["irreps"]]
    for twoJ in SPINS[G.catalogue]:
        out.append(restricted_level(G, twoJ))
    return out


# ---------------------------------------------------------------- the routes
def pairing(F, Amu, th, d, n):
    """sum_mu A_mu (x) B_mu^dagger in e-coordinates, th[mu] the e-coordinates of B_mu^dagger."""
    ct = {}
    for i in range(d):
        for j in range(d):
            for mi in range(n):
                s = F.zero
                for mu in range(len(Amu)):
                    a_ = Amu[mu][i][j]
                    if not a_.is_zero() and not th[mu][mi].is_zero():
                        s = s + a_ * th[mu][mi]
                if not s.is_zero():
                    ct[(i, j, mi)] = s
    return ct


def hermitian(G, lv, l, ct, labels):
    """The Hermitian parts of the sum X of one pair of copies: X + X^dagger (xi = 1), then i (X - X^dagger) (xi = i),
    the nonzero ones."""
    return [dict(e=ctp, xi=lab, **labels) for lab, ctp in LC.hermitian_parts(G.F, ct, l)]


def select(G, lv, l, cands):
    """The candidates, in their order, that are independent of those before them, over the real coordinates: for a
    real Gamma whose sum X has X^dagger = lambda X, the first nonzero part, X + X^dagger = (1 + lambda) X, which is
    X times the square root of lambda of argument in (-pi/2, pi/2] up to a positive factor, or i (X - X^dagger) when
    lambda = -1; for a complex pair both parts."""
    ech = LF.Echelon(lv.dim * lv.dim * (2 * l + 1))
    out = []
    for cp in cands:
        before = ech.rank()
        ech.add(LC.real_coords(G.F, cp["e"], lv.dim, l))
        if ech.rank() > before:
            out.append(cp)
    return out


def route_copies(G, lv, kind, l):
    """A corepresentation level: the copies of each irrep Gamma of G over R in the operators (the record's
    Clebsch-Gordan table, operator_copies) paired with its copies in the quantity (volume I's blocks at J = l)."""
    F = G.F
    d = lv.dim
    n = 2 * l + 1
    qblocks = G.blocks(l, kind_parity(kind, l))
    copies = G.operator_copies(lv.info["irrep"], d)
    out = []
    for gid in G.vector_corep_order():
        for cg, kop, Amu in copies:
            if cg != gid:
                continue
            for qb in [b for b in qblocks if b["irrep"] == gid]:
                th = [LC.theta_col(qb["E"], mu, l) for mu in range(len(Amu))]
                ct = pairing(F, Amu, th, d, n)
                if ct:
                    out += hermitian(G, lv, l, ct, dict(via=gid, kappa_op=kop, kappa_q=qb["kappa"]))
    return select(G, lv, l, out)


def route_multipoles(G, lv, kind, l):
    """A restriction D(j): the blocks of Gamma at the ranks k = 0..2j applied to the unit tensor operators
    T^(k)_q(j) = sum (-1)^(j - m') <j m, j -m'|k q> |j m><j m'| (parity even), numbered by kappa_op in the order of k,
    then of the blocks, paired with the blocks of Gamma in D^(l,p)."""
    F = G.F
    twoj = lv.info["twoJ"]
    d = twoj + 1
    n = 2 * l + 1
    qblocks = G.blocks(l, kind_parity(kind, l))
    opc = LC.operator_copies_j(G, twoj)
    out = []
    for gid in G.vector_corep_order():
        for kop, (k, ob) in enumerate(opc.get(gid, []), start=1):
            dg = len(ob["E"][0])
            for qb in [b for b in qblocks if b["irrep"] == gid]:
                th = [LC.theta_col(qb["E"], mu, l) for mu in range(dg)]
                ct = {}
                for a in range(d):
                    tma = twoj - 2 * a
                    for b in range(d):
                        tmb = twoj - 2 * b
                        tq = tma - tmb
                        if abs(tq) > 2 * k:
                            continue
                        q = tq // 2
                        S = LC.racah_S(twoj, twoj, 2 * k, tma, -tmb)
                        if S == 0:
                            continue
                        sign = (-1) ** (((twoj - tmb) // 2) % 2)
                        row_q = k - q
                        Fq = LC.F_(2 * k, row_q)
                        for mi in range(n):
                            s = F.zero
                            for mu in range(dg):
                                x = ob["E"][row_q][mu]
                                if not x.is_zero() and not th[mu][mi].is_zero():
                                    s = s + x * th[mu][mi]
                            if not s.is_zero():
                                ct[(a, b, mi)] = s * (sign * Fq * S)
                if ct:
                    out += hermitian(G, lv, l, ct, dict(via=gid, kappa_op=kop, kappa_q=qb["kappa"]))
    return select(G, lv, l, out)


# ---------------------------------------------------------------- the fields
def operators(G, lv):
    """The Hermitian operators on the level as irreps of G over R (a complex pair under its first irrep)."""
    F = G.F
    rot = G.rot
    cls = {c["id"]: k for k, c in enumerate(rot["character_table"]["classes"])}
    elcls = [cls[it["class_id"]] for it in rot["elements"]["items"]]
    order = set(G.vector_corep_order())
    out = []
    for x in rot["character_table"]["irreps"]:
        if x["id"] not in order:
            continue
        ch = [F.exact(v) for v in x["chi"]]
        s = F.zero
        for u in range(G.n):
            s = s + lv.herm_char(u) * ch[elcls[G.base[u]]].conjugate()
        m = (s * Fr(1, G.n)).as_fraction()
        if m.denominator != 1 or m < 0:
            raise AssertionError("%s: a multiplicity %s in the operators of %s" % (G.stem, m, lv.name))
        if m:
            out.append({"irrep": x["id"], "multiplicity": int(m)})
    return {"terms": out}


def level_result(G, lv, ident):
    """The record's entry and vector series of a level and its couplings for the file."""
    F = G.F
    ct = LC.class_table(lv)
    P = G.period()
    entry = {"level": lv.name, "dimension": lv.dim, "operators": operators(G, lv)}
    counts, series = {}, {}
    for kind in KINDS:
        s, seq = LC.series_entry(lambda N, k=kind: LC.seq_A(lv, LC_KIND[k], N, ct), P, 2, LCHECK)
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
            if lv.info["kind"] == "corep":
                cps = route_copies(G, lv, kind, l)
            else:
                cps = route_multipoles(G, lv, kind, l)
            LC.assert_couplings(G, lv, LC_KIND[kind], l, cps, cnt)
            cps_by[(kind, l)] = cps
            out = []
            for c, cp in enumerate(cps, start=1):
                item = {"copy": c}
                for key in ("via", "kappa_op", "kappa_q", "xi"):
                    item[key] = cp[key]
                item["c"] = LC.tensor_json(lv, l, cp["e"])
                out.append(item)
            rows[kind]["couplings"].append(out)
    # properties: the g numbers and the dipolar and octupolar components from the couplings of axial rank 1 and 3
    span, grank = LC.g_numbers(F, lv, cps_by[("axial", 1)])
    props = {"operator_span": span, "g_matrix_rank": grank}
    if lv.dim == 2:
        s1 = LC.traceless_span(F, cps_by[("axial", 1)], 2, 1)
        s3 = LC.traceless_span(F, cps_by[("axial", 3)], 2, 3)
        r1 = LF.rank(s1)
        props["dipolar"] = r1
        props["octupolar"] = LF.rank(s1 + s3) - r1
    split = {k: [counts[k][l] - ident[k][l] for l in range(FIRST_MAX + 1)] for k in KINDS}
    props["splits_first_order"] = {k: [l for l in range(3) if split[k][l] > 0] for k in KINDS
                                   if any(split[k][l] > 0 for l in range(3))}
    ls = [l for k in KINDS for l in range(FIRST_MAX + 1) if split[k][l] > 0]
    if ls:
        props["first_rank_splitting"] = min(ls)
    entry["properties"] = props
    vs = {"level": lv.name, "series": {}, "bivariate": []}
    for X in VECTORS:
        s, _ = LC.series_entry(lambda N, x=X: LC.seq_C(lv, LC_VECTOR[x], N, ct), P, 3, NCHECK)
        vs["series"][X] = s
    for X, Y in PAIRS:
        vs["bivariate"].append({"vectors": [X, Y], "counts": LC.seq_C2(lv, LC_VECTOR[X], LC_VECTOR[Y], BIDEG, ct)})
    return entry, vs, {"level": lv.name, "rows": rows}


def compute(catalogue, stem, rec):
    """(level_couplings for the record, vector_series, the file's content) of a finite record of rotation or a finite
    preimage of double."""
    G = UGroup(catalogue, stem, rec)
    ident = {k: LC.ident_seq(G, LC_KIND[k], FIRST_MAX) for k in KINDS}
    entries, series, files = [], [], []
    for lv in levels(G):
        lv.law()
        e, v, f = level_result(G, lv, ident)
        entries.append(e)
        series.append(v)
        files.append(f)
    LC._read.cache_clear()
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
