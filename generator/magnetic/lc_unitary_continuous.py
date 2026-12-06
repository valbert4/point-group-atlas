"""The couplings of a level of the continuous records of volumes I and II (rotation/CONVENTIONS.md section 13.4,
double/CONVENTIONS.md section 26.5): the fields level_couplings and vector_series and the gzipped files
data/level_couplings/<record>.json.gz, as lc_continuous.py writes them for volumes III and IV (section 37.8) without
time reversal.

A group of volume I or II has no antiunitary element.  The levels are the families of the record (the irrep families of
G in rotation, the spinor families of 2G in double), each at every index, and in an axial group the restrictions D(j)
of D^(j,+) (j = 1, 2 in rotation, 1/2, 3/2 in double).  A quantity of rank l is polar or axial (lc_unitary.py).  Every
count is a Haar integral over the class space of the preimage 2G (volume II's record, with volume I's vector families):
a vector level and a quantity of integer rank do not see E-bar.

For each family and kind a rule gives the count at every index and rank (lc_continuous.py's grammar), found on the Haar
counts of the indices up to RULE_INDEX above the least and the ranks up to RULE_RANK and tested against all of them.
The members of index up to the cap (4 on an axial index; J <= 4 in SO(3) and O(3), j <= 7/2 in SU(2) and Pin^-(3)) and
the restrictions carry the fields of a finite level, and their coupling tensors at ranks up to 4 are in the record's
file.  The copy rule is lc_unitary.py's: a member of dimension 2 takes the copies of the record's family law of
E_n x E_n (A_1 + A_2 + E_2n) carried into the operators by its invariant A_1, a member of dimension 1 the identity, a
member of D^(J) or D^(j) the unit tensor operator of rank l with the kets (their scalar), a restriction the blocks
applied to the unit tensor operators; the copies in the quantity are volume I's blocks (lc_continuous.axial_blocks).
A coupling is invariant under the circle of rotations about z when its keys have total weight 0, and under the rest of
the group when the elements at angle 0 of its other components fix it (with a rotation about y in a spherical group);
every set of couplings is tested exactly against these, Hermitian, independent and as many as the count."""
from fractions import Fraction as Fr

from .. import names, serialize
from . import dcontinuous as DC
from . import lc_continuous as LCC
from . import lc_field as LF
from . import lc_unitary as LU
from . import level_couplings as LC

KINDS = LU.KINDS
VECTORS = LU.VECTORS
PAIRS = LU.PAIRS
LC_KIND = LU.LC_KIND
LC_VECTOR = LU.LC_VECTOR
LMAX = LC.LMAX
FIRST_MAX = LC.FIRST_MAX
CAP_AXIAL = LCC.CAP_AXIAL
CAP_SPHERICAL = {"rotation": Fr(4), "double": Fr(7, 2)}
RULE_INDEX = LCC.RULE_INDEX
RULE_RANK = LCC.RULE_RANK
SERIES_LEN = LCC.SERIES_LEN
DIR = LC.DIR
# the family laws of E_n x E_n in the records (rotation/CONVENTIONS.md section 10.5, double/CONVENTIONS.md section 29.3)
LAW_ROTATION = ("E_n (x) E_n = A_1 + A_2 + E_2n: A_1, A_2 = (e1 f2 +- eps e2 f1)/sqrt2 (N = 2), eps = -1 only for "
                "E_ng (x) E_nu of D_inf_h, else +1; E_2n as above")
LAW_ROTATION_SUM = ("E_m (x) E_n = E_(m+n) + E_|m-n| for m != n, every coefficient +1: E_(m+n) has |1> = e1 f1, "
                    "|2> = e2 f2; E_|m-n| has |1> = e1 f2, |2> = e2 f1 if m > n, and |1> = e2 f1, |2> = e1 f2 if m < n")


def tag(catalogue):
    return LU.tag(catalogue)


# ---------------------------------------------------------------- the model
class UModel(LCC.Model):
    """A continuous record of rotation or double read through its preimage 2G (a model of lc_continuous.Model with
    every component unitary): the components with their Haar masses, the families of the levels, and volume I's
    families of G."""

    def __init__(self, catalogue, stem, rec):
        self.catalogue, self.stem, self.rec = catalogue, stem, rec
        self.double = catalogue == "double"
        g = names.CONTINUOUS[[names.preimage_stem(x) for x in names.CONTINUOUS].index(stem)] if self.double else stem
        self.m = g
        self.grey = False
        self.G = self.H = DC.dpoint(names.preimage_stem(g))
        self.spherical = self.G.spherical
        self.inside = list(self.G.components)
        self.anti = []
        self.a = None
        fams = self.G.spinor if self.double else self.G.vector
        mine = [f["id"] for f in rec["character_functions"]["irrep_families"]]
        if list(fams) != mine:
            raise AssertionError("%s: the families %s are not the record's %s" % (stem, fams, mine))
        self.coreps = [{"family": f} for f in fams]
        self.parts = [(c, 0, self.G.mass[c], self.G) for c in self.inside]
        if sum(x[2] for x in self.parts) != 1:
            raise AssertionError("%s: the masses" % stem)
        self.F = LF.Field(LCC.FIELD)

    def constituents(self, f):
        return [f]

    def kcounts(self, herm, kind, top):
        return self.counts(herm, LC_KIND[kind], top)


class UElements(LCC.Elements):
    """The test elements of a model of type I: the rotation by 2 pi / CIRCLE about z, the element at angle 0 of every
    other component of 2G and, in a spherical group, a rotation by pi/2 about y."""

    def __init__(self, model):
        F = model.F
        self.model = model
        self.z = F.zeta(2 * LCC.CIRCLE)
        P = model.G
        out = [("circle", "Cphi", "circle", self.su2(P, "Cphi", self.z), 1, 0)]
        for c in model.inside:
            if c != "Cphi":
                out.append((c, c, "zero", self.su2(P, c, F.one), model.epsilon(P, c), 0))
        if model.spherical:
            s2 = (F.zeta(8) + F.zeta(8, 7)) * Fr(1, 2)
            out.append(("rot_y", None, None, [[s2, -s2], [s2, s2]], 1, 0))
        self.items = out
        self.keys = [x[0] for x in out]
        self.by = {x[0]: x for x in out}


def member_level(model, E, f, n):
    """The level of the family f at the index n."""
    F = model.F
    P = model.G
    T = {}
    if model.spherical:
        twoj = int(2 * Fr(n))
        d = twoj + 1
        par = -1 if f.endswith("u") else 1
        for key, c, x, U, eps, t in E.items:
            W = LC.mono_action(F, U, twoj)
            T[key] = LF.scale(W, par) if eps == -1 else W
        weights = [Fr(twoj - 2 * i, 2) for i in range(d)]
        return LCC.CLevel(model, f, T, weights, model.chi_member(f, n), kind="restricted", twoJ=twoj, family=f,
                          index=Fr(n), member=True)
    mons = P.monomials(f, n)

    def matrix(c, at):
        cols = mons[c]
        dd = len(cols)
        Mx = LF.zeros(F, dd, dd)
        for col, (row, s, k) in enumerate(cols):
            val = LCC.exact_cyc(F, s)
            if at == "circle":
                val = val * LCC.zpow(E.z, int(k))
            Mx[row][col] = val
        return Mx
    for key, c, x, U, eps, t in E.items:
        T[key] = LF.dagger(matrix(c, x))
    d = len(T["circle"])
    weights, coeffs = [], []
    diag = {row: (Fr(int(k), 2), LCC.exact_cyc(F, sv)) for row, sv, k in mons["Cphi"]}
    for row in range(d):
        w, sv = diag[row]
        weights.append(w)
        coeffs.append(sv)
    for i, w in enumerate(weights):
        row = T["circle"][i]
        if any(not row[j].is_zero() for j in range(d) if j != i) or \
                row[i] * LCC.zpow(E.z, int(2 * w)) != coeffs[i].conjugate():
            raise AssertionError("%s: the rotation about z on %s" % (model.stem, f))
    return LCC.CLevel(model, f, T, weights, model.chi_member(f, n), kind="corep", irrep=(f, Fr(n)), family=f,
                      index=Fr(n), member=True)


# ---------------------------------------------------------------- the copies
class URoutes:
    """The group as lc_unitary.py's routes read it, for one record: the field, volume I's blocks at (J, p), the irreps
    of G over R (a family at an index by its gid, the first family of a complex pair), and the copies of the record's
    family law in the operators on a member."""

    def __init__(self, model, E):
        self.model, self.E = model, E
        self.F = model.F
        self.stem = model.stem
        self._blocks = {}
        self._ops = {}
        rot = model.G.rot
        top = int(2 * (CAP_SPHERICAL[model.catalogue] if model.spherical else CAP_AXIAL)) + LMAX + 2
        self.order, self.case = [], {}
        for f in rot.ids:
            mate = rot.family[f].get("conjugate_of")
            if mate is not None and rot.ids.index(mate) < rot.ids.index(f):
                continue
            ks = [LCC.gid(f, k) for k in range(rot.least(f), top + 1)] if rot.indexed(f) else [LCC.gid(f)]
            for x in ks:
                self.order.append(x)
                self.case[x] = "c" if mate is not None else "a"
        self.check_blocks()

    def vector_corep_order(self):
        return self.order

    def vector_case(self, g):
        return self.case.get(g, "a")

    def blocks(self, J, p):
        key = (J, p)
        if key not in self._blocks:
            fn = LCC.spherical_blocks if self.model.spherical else LCC.axial_blocks
            self._blocks[key] = fn(self.model, J, p)
        return self._blocks[key]

    def check_blocks(self):
        """The blocks at eta = (-1)^J against volume I's enumerated blocks (J <= LMAX)."""
        F = self.F
        rot = self.model.G.rot
        inst = {}
        for f in rot.ids:
            for x in rot.family[f].get("instances", []):
                inst[x["label"]] = LCC.gid(f, x["index"]) if rot.indexed(f) else LCC.gid(f)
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

    def operator_copies(self, lam, d):
        """[(Gamma, kappa, [A_mu])] of the member lam = (family, index): the identity on a member of dimension 1 (the
        law C = [1]); on E_n the copies of A_1, A_2 and E_2n of the record's law of E_n x E_n, each column Y read as a
        matrix and multiplied on the right by N^dagger, N = sqrt(2) times the block of A_1."""
        key = lam
        if key in self._ops:
            return self._ops[key]
        F = self.F
        f, n = lam
        triv = self.model.G.rot.ids[0]
        if d == 1:
            out = [(LCC.gid(triv), 1, [[[F.one]]])]
            self._ops[key] = out
            return out
        law = square_law(self.model, f, n)
        Nm = law[0][2][0]
        Mt = LF.dagger(Nm)
        if not LF.mat_equal(LF.mat_mul(Nm, Mt), LF.identity(F, d)):
            raise AssertionError("%s: N of %s is not unitary" % (self.stem, f))
        # N^dagger carries the second factor onto the conjugate of the first on every test element: with T = M^dagger,
        # conj(M) N^dagger = N^dagger M
        lv = self._level(f, n)
        for k in self.E.keys:
            M = LF.dagger(lv.T[k])
            if not LF.mat_equal(LF.mat_mul(LF.conj(M), Mt), LF.mat_mul(Mt, M)):
                raise AssertionError("%s: N^dagger does not carry %s onto its conjugate" % (self.stem, f))
        out = [(g, kappa, [LF.mat_mul(y, Mt) for y in Y]) for g, kappa, Y in law]
        self._ops[key] = out
        return out

    def _level(self, f, n):
        return member_level(self.model, self.E, f, n)


def sign_value(expr, n, lam, pc):
    """The value of a sign of the double records' family laws at m = n."""
    m = Fr(n)
    table = {"1": 1, "-1": -1, "lam": lam, "-lam": -lam, "pc": pc, "-pc": -pc}
    if expr in table:
        return table[expr]
    if expr == "(-1)^(m+n)":
        e = m + Fr(n)
        if e.denominator != 1:
            raise AssertionError("a sign %r at %s" % (expr, n))
        return (-1) ** (int(e) % 2)
    raise AssertionError("a sign %r" % expr)


def square_law(model, f, n):
    """[(Gamma, kappa, [Y_mu])] of E_n x E_n from the record's family law: A_1 first (its block Y, sqrt(2) times C,
    is N), then A_2 and E_2n; Y_mu[i][k] the coefficient of the partner i of the first factor and k of the second."""
    F = model.F
    rec = model.rec
    rot = model.G.rot
    ids = rot.ids
    gu = ""
    if f.endswith("g") or f.endswith("u"):
        gu = "g"            # the parity of a product of two factors of one parity
    a1, a2 = "A1" + gu, "A2" + gu
    efam = "E" + gu
    if a1 not in ids or a2 not in ids or efam not in ids:
        raise AssertionError("%s: the families of E_n x E_n" % model.stem)
    two = 2 * Fr(n)
    if two.denominator != 1:
        raise AssertionError("%s: the index %s" % (model.stem, n))
    z = F.zero
    one = F.one
    if not model.double:
        if LAW_ROTATION not in rec["clebsch_gordan"]["rules"] or LAW_ROTATION_SUM not in rec["clebsch_gordan"]["rules"]:
            raise AssertionError("%s: the family law of E_n x E_n is not the one read here" % model.stem)
        # A_1, A_2 = (e1 f2 +- eps e2 f1)/sqrt2, eps = +1 for one family; E_2n: |1> = e1 f1, |2> = e2 f2
        A1 = [[z, one], [one, z]]
        A2 = [[z, one], [-one, z]]
        E1 = [[one, z], [z, z]]
        E2 = [[z, z], [z, one]]
    else:
        laws = {c["key"]: c for c in rec["clebsch_gordan"]["couplings"]}
        A = laws["A"]
        S = laws["ss+"]
        if (A["partner_1"], A["result"], S["partner_1"], S["partner_2"]) != (
                "(f1 g2 + t f2 g1)/sqrt2", "A_lambda", "f1 g1", "f2 g2"):
            raise AssertionError("%s: the family law of E_n x E_n is not the one read here" % model.stem)
        # A_lambda = (f1 g2 + t f2 g1)/sqrt2, t = sign(lambda); E_2n: |1> = f1 g1, |2> = s f2 g2
        t1 = sign_value(A["sign"], n, 1, 1)
        t2 = sign_value(A["sign"], n, -1, 1)
        A1 = [[z, one], [F.int(t1), z]]
        A2 = [[z, one], [F.int(t2), z]]
        s = sign_value(S["sign"], n, 1, 1)
        E1 = [[one, z], [z, z]]
        E2 = [[z, z], [z, F.int(s)]]
    r = Fr(1, 1)            # sqrt(2) times C = Y/sqrt(2): N = Y
    N = [[x * r for x in row] for row in A1]
    return [(LCC.gid(a1), 1, [N]), (LCC.gid(a2), 1, [A2]), (LCC.gid(efam, two), 1, [E1, E2])]


# ---------------------------------------------------------------- the couplings
def route_spherical(model, lv, kind, l, count):
    """A member of D^(J) (SO(3), O(3)) or D^(j) (SU(2), Pin^-(3)): the unit tensor operator of rank l paired with the
    kets, their scalar."""
    if count == 0:
        return []
    ct, xi = LCC.scalar_coupling(model, lv, l)
    if ct is None or count != 1:
        raise AssertionError("%s: %s, %s rank %d: count %d" % (model.stem, lv.name, kind, l, count))
    f = model.G.rot.ids[0]
    return [dict(e=ct, via=LCC.gid(f, l), kappa_op=1, kappa_q=1, xi=xi)]


def couplings_of(model, E, R, lv, kind, l, count):
    if model.spherical:
        cps = route_spherical(model, lv, kind, l, count)
    elif lv.info["kind"] == "corep":
        cps = LU.route_copies(R, lv, kind, l)
    else:
        cps = LU.route_multipoles(R, lv, kind, l)
    LCC.assert_couplings(model, E, lv, LC_KIND[kind], l, cps, count)
    return cps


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
            for l, v in enumerate(model.kcounts(h, kind, RULE_RANK)):
                tables[kind][(n, l)] = v
    out = {}
    for kind in KINDS:
        pieces = LCC.fit_rule(model, tables[kind], indexed)
        for (n, l), v in tables[kind].items():
            if LCC.rule_value(model, pieces, n, l) != v:
                raise AssertionError("%s: the rule of %s %s at (%s, %d)" % (model.stem, f, kind, n, l))
        out[kind] = [{"condition": c, "count": v} for c, v in pieces]
    return out


def via_json(g):
    """The label via of a coupling, {"irrep", "index"}: Gamma by its family of irreps and the member's index, an exact
    rational string (rotation/CONVENTIONS.md section 16.2), where volumes III and IV write {"corepresentation",
    "index"} (lc_continuous.via_json, section 37.8)."""
    f, _, k = g.partition("@")
    return {"irrep": f, "index": k} if k else {"irrep": f}


def level_fields(model, E, R, lv, ident):
    """(the record's entry, the vector series, the file's level) of a level."""
    F = model.F
    herm = model.herm(lv.chi)
    counts = {k: model.kcounts(herm, k, SERIES_LEN - 1) for k in KINDS}
    member = lv.info.get("member")
    entry = {"level": lv.info["family"] if member else lv.name}
    if member and model.indexed(lv.info["family"]):
        entry["index"] = LCC.frac_text(lv.info["index"])
    if member:
        al = LCC.alias_of(model, lv.info["family"], lv.info["index"], lv.weights)
        if al:
            entry["alias"] = al
    entry["dimension"] = lv.dim
    entry["operators"] = LCC.operators_of(model, lv)
    entry["rows"] = {k: {"count": counts[k][:LMAX + 1]} for k in KINDS}
    entry["series"] = {k: LCC.document_form(counts[k], 2) for k in KINDS}
    rows = {}
    cps_by = {}
    for kind in KINDS:
        rows[kind] = {"couplings": []}
        for l in range(LMAX + 1):
            cps = couplings_of(model, E, R, lv, kind, l, counts[kind][l])
            cps_by[(kind, l)] = cps
            out = []
            for c, cp in enumerate(cps, start=1):
                item = {"copy": c}
                for key in ("via", "kappa_op", "kappa_q", "xi"):
                    item[key] = via_json(cp[key]) if key == "via" else cp[key]
                item["c"] = LC.tensor_json(lv, l, cp["e"])
                out.append(item)
            rows[kind]["couplings"].append(out)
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
    vs = {"level": entry["level"]}
    if "index" in entry:
        vs["index"] = entry["index"]
    vs["series"] = {X: LCC.document_form(model.vector_counts(herm, LC_VECTOR[X], SERIES_LEN - 1), 3)
                    for X in VECTORS}
    vs["bivariate"] = [{"vectors": [X, Y], "counts": model.bivariate(herm, LC_VECTOR[X], LC_VECTOR[Y], LC.BIDEG)}
                       for X, Y in PAIRS]
    fl = {"level": entry["level"]}
    if "index" in entry:
        fl["index"] = entry["index"]
    fl["rows"] = rows
    return entry, vs, fl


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
    """(level_couplings, vector_series, the file's content) of a continuous record of rotation or double."""
    model = UModel(catalogue, stem, rec)
    E = UElements(model)
    R = None if model.spherical else URoutes(model, E)
    ident = {k: model.kcounts(model.identity(), k, FIRST_MAX) for k in KINDS}
    isym, rsym = LCC.symbols(model)
    fams = []
    for e in model.coreps:
        f = e["family"]
        x = {"family": f}
        if model.indexed(f):
            x["index"] = model.symbol(f)
            x["from"] = LCC.frac_text(model.least(f))
        x["rules"] = family_rules(model, f)
        fams.append(x)
    levels = [member_level(model, E, f, n) for f, n in members(model)]
    if not model.spherical:
        levels += [LCC.spin_level(model, E, tj) for tj in LU.SPINS[catalogue]]
    entries, series, files = [], [], []
    for lv in levels:
        e, v, fl = level_fields(model, E, R, lv, ident)
        entries.append(e)
        series.append(v)
        files.append(fl)
    for x in fams:
        for e in entries:
            if e["level"] == x["family"] and "index" in e:
                for kind in KINDS:
                    for l, v in enumerate(e["rows"][kind]["count"]):
                        if LCC.rule_value(model, [(p["condition"], p["count"]) for p in x["rules"][kind]],
                                          Fr(e["index"]), l) != v:
                            raise AssertionError("%s: the rule of %s against a member" % (stem, x["family"]))
    rel = "%s/%s.json.gz" % (DIR, stem)
    field = {"file": rel, "symbols": {"index": isym, "rank": rsym} if isym else {"rank": rsym},
             "condition_grammar": LCC.grammar(model), "families": fams, "levels": entries}
    content = {"schema": tag(catalogue), "group": stem, "levels": files}
    LC._read.cache_clear()
    return field, series, content


def add_to_record(catalogue, stem, rec):
    """Add level_couplings and vector_series to a continuous record and write its file."""
    field, series, content = compute(catalogue, stem, rec)
    rec["level_couplings"] = field
    rec["vector_series"] = series
    serialize.write_json_gz(names.catalogue_path(catalogue, field["file"]), content)
    return rec
