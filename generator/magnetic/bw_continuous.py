"""The symmetry-adapted bases of a continuous group of magnetic type III adapted to its representative a, and the
inherited copy rule of its couplings of a level (magnetic/CONVENTIONS.md sections 32.4 and 37.8,
magnetic-double/CONVENTIONS.md sections 42.4 and 49.7): route G of bw_bases.py on the model of lc_continuous.py.

The group is read through lc_continuous's model: the test elements are the rotation by 2 pi / CIRCLE about z, the
element at angle 0 of every other component of H, a rotation about y in a spherical group, and the representative a.
The blocks of G at (J, p) are those of volume I (section 14.1: lc_continuous.axial_blocks, spherical_blocks) at integer
J and those of volume II (section 29.4, the records' enumerated blocks at p = +1) at half-integer J.  The block of a
member of a family of G over R (a complex pair with its partner's block of the same index) times the splitting matrix S
of its index is a sum of copies of the members of the families of corepresentations of M that `splitting` names, each
copy then in the phase form of section 14 in the order of the components of G's record (|m| ascending, +m before -m;
the kets m = J, ..., -J in a spherical group).  S satisfies the equations of section 33.1 on the test elements and
takes the forms of section 38.1 on its column 1; it depends on the index of the member only through its parity (the
parity of n, or of n - 1/2 at a half-integer index, or of J), which the field splitting[].blocks states."""
import copy
import functools
from fractions import Fraction as Fr

from . import bw_bases as BWB
from . import lc_continuous as LCC
from . import level_couplings as LC
from . import lc_field as LF
from . import lc_type3 as T3
from . import pointer

# the J of the blocks that a continuous record holds (the caps of section 37.8): J <= 4 (magnetic), 2J <= 7
# (magnetic-double)
TWOJ_CAP = {"magnetic": 8, "magnetic-double": 7}
# the indices on which the rule of each splitting matrix is found and tested: every member whose block occurs at
# 2J <= TWOJ_RULE (the weights of the kets stay below CIRCLE / 2, so that the test rotation separates them)
TWOJ_RULE = 14


def vector_model(model):
    """The model read with the vector corepresentations of M (volume III's families) as its levels."""
    v = copy.copy(model)
    v.coreps = model.vcoreps
    return v


def parity_of(n):
    """The parity that a splitting matrix may depend on: n mod 2 at an integer index, (n - 1/2) mod 2 at a
    half-integer one."""
    n = Fr(n)
    k = n if n.denominator == 1 else n - Fr(1, 2)
    return int(k) % 2


def index_of(expr, n):
    """The index of a term of `splitting` at the index n of its entry: the expressions n, J, j (the index itself), or
    none for a family of one irrep."""
    if expr is None:
        return None
    if expr in ("n", "J", "j"):
        return Fr(n)
    return LCC.index_value(expr, n)


class CBW:
    """A continuous record of magnetic type III (magnetic: vector families; magnetic-double: spinor families, and the
    vector ones of M for the couplings) with its test elements and members."""

    def __init__(self, catalogue, stem, rec, model=None, E=None):
        self.cat, self.stem, self.rec = catalogue, stem, rec
        self.double = catalogue == "magnetic-double"
        self.model = model if model is not None else LCC.Model(catalogue, stem, rec)
        if self.model.grey:
            raise AssertionError("%s: not of magnetic type III" % stem)
        self.vmodel = vector_model(self.model) if self.double else self.model
        self.E = E if E is not None else LCC.Elements(self.model)
        self.F = self.model.F
        self.keys_u = [k for k in self.E.keys if not self.E.by[k][5]]
        self.spherical = self.model.spherical
        self._members = {}

    # -- kets
    def theta(self, twoJ):
        F = self.F
        n = twoJ
        Th = LF.zeros(F, n + 1, n + 1)
        for c in range(n + 1):
            twom = n - 2 * c
            s = (-1) ** ((n - twom) // 2) if twoJ % 2 else (-1) ** (twom // 2)
            Th[n - c][c] = F.int(s)
        return Th

    @functools.lru_cache(maxsize=None)
    def ket(self, key, twoJ, p):
        """The matrix of the test element `key` on the kets of D^(J,p), m = J, ..., -J, where a function moves with the
        points (U K for the representative)."""
        _, c, x, U, eps, t = self.E.by[key]
        D = LC.mono_action(self.F, U, twoJ)
        if eps == -1 and p == -1:
            D = LF.scale(D, -1)
        if t:
            return LF.mat_mul(self.theta(twoJ), LF.conj(D))
        return D

    def member(self, f, n, spinor):
        """The level of the member of the family f of corepresentations of M at the index n (lc_continuous)."""
        key = (f, Fr(n), spinor)
        if key not in self._members:
            model = self.model if (spinor or not self.double) else self.vmodel
            self._members[key] = LCC.member_level(model, self.E, f, Fr(n))
        return self._members[key]

    def m_coreps(self, spinor):
        return self.model.coreps if (spinor or not self.double) else self.model.vcoreps

    def m_splitting(self, spinor):
        if spinor or not self.double:
            return self.rec["splitting"]
        return LC._read("magnetic", self.model.m)["splitting"]

    # -- the blocks of G
    def g_blocks(self, twoJ, p):
        """[(family of G, index, kappa, E)] at (J, p): volume I's blocks at integer J; volume II's at half-integer J
        (p = +1), a complex pair under its first family with the block of its partner beside it."""
        if twoJ % 2 == 0:
            J = twoJ // 2
            raw = (LCC.spherical_blocks if self.spherical else LCC.axial_blocks)(self.model, J, p)
            out = []
            for b in raw:
                f, _, k = b["irrep"].partition("@")
                out.append((f, Fr(k) if k else None, b["kappa"], b["E"]))
            return self._pairs(out, self.model.G.rot.family)
        F = self.F
        sb = self.model.G.rec["subduction_basis"]
        relabel = {}
        if p != 1:
            # the parity rule of volume II (section 29.4): at p = -1 a block keeps its kets and partners, and the g of
            # its family becomes u; a group without it has no such families
            if "parity_rule" not in sb["closed_form"]:
                return []
            for g_ in self.model.G.spinor:
                if g_.endswith("g") and g_[:-1] + "u" in self.model.G.family:
                    relabel[g_] = g_[:-1] + "u"
        out = []
        for b in sb["enumerated"]["blocks"]:
            if b["twoJ"] != twoJ:
                continue
            f, n = self.model.G.instance(b["irrep_id"])
            if p != 1:
                f = relabel[f]
            E = LF.zeros(F, twoJ + 1, b["dim"])
            for v in b["vectors"]:
                for c in v["components"]:
                    E[(twoJ - c["twoM"]) // 2][v["mu"] - 1] = F.exact(c["e"])
            out.append((f, n, b["kappa"], E))
        return self._pairs(out, self.model.G.family)

    def _pairs(self, blocks, family):
        """A complex pair of G (its second family conjugate_of the first) under its first family, the blocks of one
        index and kappa side by side."""
        out = []
        index = {(f, n, k): E for f, n, k, E in blocks}
        for f, n, k, E in blocks:
            mate = family[f].get("conjugate_of")
            if mate is None:
                out.append((f, n, k, E))
                continue
            first = sorted([f, mate], key=lambda x: list(family).index(x))[0]
            if f != first:
                continue
            out.append((f, n, k, BWB.hstack(E, index[(mate, n, k)])))
        return out

    def terms(self, spinor):
        """{family of G: [(family of M, index expression or None, multiplicity)]} of the field splitting."""
        out = {}
        for e in self.m_splitting(spinor):
            out[e["irrep"]] = [(t["corepresentation"], t.get("index"), t["multiplicity"]) for t in e["terms"]]
        return out

    def split(self, f, n, E, twoJ, p, spinor):
        """[(family of M, index, copy, S)] of the block E of the member (f, n) of G at (J, p): S solved on the test
        elements and fixed by the forms of section 38.1."""
        F = self.F
        cases = {e["family"]: e["case"] for e in self.m_coreps(spinor)}
        out = []
        for fm, expr, mult in self.terms(spinor)[f]:
            k = index_of(expr, n)
            lv = self.member(fm, k if k is not None else 0, spinor)
            D = lv.dim
            conds = []
            for key in self.keys_u:
                TkE = LF.mat_mul(self.ket(key, twoJ, p), E)
                conds.append(lambda X, TkE=TkE, Tl=lv.T[key]: [[x - y for x, y in zip(r1, r2)] for r1, r2 in
                                                              zip(LF.mat_mul(TkE, X), LF.mat_mul(LF.mat_mul(E, X), Tl))])
            Ua = self.ket("a", twoJ, p)
            conds.append(lambda X, Ua=Ua, lv=lv: [[x - y for x, y in zip(r1, r2)] for r1, r2 in
                                                  zip(LF.mat_mul(Ua, LF.conj(LF.mat_mul(E, X))),
                                                      LF.mat_mul(LF.mat_mul(E, X), lv.T["a"]))])
            sols = BWB.real_solve(F, len(E[0]), D, conds)
            case = cases[fm]
            for c, X in enumerate(BWB.choose(F, sols, case, D if case == "a" else D // 2, mult), start=1):
                out.append((fm, k, c, X))
        if sum(len(X[0]) for _, _, _, X in out) != len(E[0]):
            raise AssertionError("%s: the block of %s at %s splits into %d of %d" % (
                self.stem, f, n, sum(len(X[0]) for _, _, _, X in out), len(E[0])))
        return out

    # -- the copies
    def rows(self, twoJ):
        """The rows of the kets in the order of the components of G's record: |m| ascending and +m before -m in an
        axial group, m = J, ..., -J in a spherical one."""
        if self.spherical:
            return list(range(twoJ + 1))
        return BWB.component_rows(twoJ, True)

    def corep_order(self, spinor):
        return [e["family"] for e in self.m_coreps(spinor)]

    @functools.lru_cache(maxsize=None)
    def bases(self, twoJ, p, spinor):
        """[dict(corep = (family, index), E, src = (family of G, index, kappa of G's block, copy), kappa, case)] at
        (J, p), by the families of M in their order and their indices, then kappa: in the order of G's families, their
        indices, the kappa of G's blocks and the copies of one block; every copy tested."""
        rows = self.rows(twoJ)
        gfams = list(self.model.G.family)
        made = []
        for f, n, kap, E in self.g_blocks(twoJ, p):
            for fm, k, c, X in self.split(f, n, E, twoJ, p, spinor):
                blk = LF.mat_mul(E, X)
                v1 = BWB.col(blk, 0)
                first = next(v1[i] for i in rows if not v1[i].is_zero())
                if BWB.phase_sign(first) < 0:
                    blk = LF.scale(blk, -1)
                made.append(dict(corep=(fm, k), E=blk, src=(f, n, kap, c)))
        forder = self.corep_order(spinor)
        made.sort(key=lambda x: (forder.index(x["corep"][0]), x["corep"][1] if x["corep"][1] is not None else -1,
                                 gfams.index(x["src"][0]), x["src"][1] if x["src"][1] is not None else -1,
                                 x["src"][2], x["src"][3]))
        cnt = {}
        cases = {e["family"]: e["case"] for e in self.m_coreps(spinor)}
        for x in made:
            cnt[x["corep"]] = cnt.get(x["corep"], 0) + 1
            x["kappa"] = cnt[x["corep"]]
            x["case"] = cases[x["corep"][0]]
        self.assert_laws(twoJ, p, spinor, made)
        return made

    def assert_laws(self, twoJ, p, spinor, out):
        """Every copy: the partner law on the test elements of H, a acting by the member's matrix, orthonormal; the
        copies of one member orthogonal."""
        F = self.F
        Ua = self.ket("a", twoJ, p)
        for x in out:
            f, k = x["corep"]
            lv = self.member(f, k if k is not None else 0, spinor)
            E = x["E"]
            for key in self.keys_u:
                if not LF.mat_equal(LF.mat_mul(self.ket(key, twoJ, p), E), LF.mat_mul(E, lv.T[key])):
                    raise AssertionError("%s 2J=%d: the partner law of %s" % (self.stem, twoJ, x["corep"]))
            if not LF.mat_equal(LF.mat_mul(Ua, LF.conj(E)), LF.mat_mul(E, lv.T["a"])):
                raise AssertionError("%s 2J=%d: a does not act by U on %s" % (self.stem, twoJ, x["corep"]))
            g = BWB.gram(F, twoJ, E)
            # the partners of a block of the spherical groups are single kets of e = 1 (rotation/CONVENTIONS.md
            # section 14.1), each of its own tot: orthogonal; elsewhere the partners share one tot
            ok = (all(g[i][j].is_zero() for i in range(len(g)) for j in range(len(g)) if i != j) if self.spherical
                  else BWB.is_scalar(g))
            if not ok:
                raise AssertionError("%s 2J=%d: a copy of %s not orthonormal" % (self.stem, twoJ, x["corep"]))
        by = {}
        for x in out:
            by.setdefault(x["corep"], []).append(x)
        for c, xs in by.items():
            for i in range(len(xs)):
                for j in range(i + 1, len(xs)):
                    for mu in range(len(xs[i]["E"][0])):
                        for nu in range(len(xs[j]["E"][0])):
                            if not BWB.fip(F, twoJ, BWB.col(xs[i]["E"], mu), BWB.col(xs[j]["E"], nu)).is_zero():
                                raise AssertionError("%s: copies of %s not orthogonal" % (self.stem, c))

    # -- the splitting matrices for every index
    def splitting_rules(self, spinor):
        """{family of G: [block]} of the field splitting[].blocks of a continuous record: for each term and copy, the
        matrix S at every index of the family as cases by the parity of the index (`condition`), each S = E / sqrt(N)
        (E a positive rational multiple of S whose power-basis coordinates are coprime integers) by its partners, or in
        a spherical group, where S is a multiple of the identity, by its `diagonal`.  Found on the members whose blocks
        occur at 2J <= TWOJ_RULE, and every block of those J tested against it."""
        from ..exact.cyclo import Cyc, csum
        seen = {}
        rng = range(1, TWOJ_RULE + 1, 2) if spinor else range(0, TWOJ_RULE + 1, 2)
        for twoJ in rng:
            for p in (1, -1):
                for f, n, kap, E in self.g_blocks(twoJ, p):
                    for fm, k, c, X in self.split(f, n, E, twoJ, p, spinor):
                        key = (f, fm, c)
                        par = parity_of(n) if n is not None else None
                        mats = seen.setdefault(key, {})
                        if (par, n) in mats and not LF.mat_equal(mats[(par, n)], X):
                            raise AssertionError("%s: S of %s at %s depends on J" % (self.stem, f, n))
                        mats[(par, n)] = X
        out = {}
        sym = None
        for e in self.m_splitting(spinor):
            f = e["irrep"]
            sym = e.get("index")
            blocks = []
            for fm, expr, mult in [(t["corepresentation"], t.get("index"), t["multiplicity"]) for t in e["terms"]]:
                for c in range(1, mult + 1):
                    mats = seen[(f, fm, c)]
                    bypar = {}
                    for (par, n), X in mats.items():
                        form = self.stored_form(X)
                        if par in bypar and bypar[par] != form:
                            raise AssertionError("%s: S of %s -> %s at the parity %s depends on the index" % (
                                self.stem, f, fm, par))
                        bypar[par] = form
                    if None in bypar:
                        cases = [dict(condition="always", **bypar[None])]
                    else:
                        if set(bypar) != {0, 1}:
                            raise AssertionError("%s: S of %s -> %s at one parity only" % (self.stem, f, fm))
                        if bypar[0] == bypar[1]:
                            cases = [dict(condition="always", **bypar[0])]
                        else:
                            half = self.model.G.family[f]["index"].get("domain") == "half-odd-integers"
                            word = ("%s - 1/2" % sym) if half else sym
                            cases = [dict(condition="%s even" % word, **bypar[0]),
                                     dict(condition="%s odd" % word, **bypar[1])]
                    blk = {"corepresentation": fm}
                    if expr is not None:
                        blk["index"] = expr
                    blk.update({"copy": c, "cases": cases})
                    blocks.append(blk)
            out[f] = blocks
        return out

    def stored_form(self, X):
        """{N, partners} of S = E / sqrt(N), or {N, diagonal} in a spherical group (S a multiple of the identity), E at
        the scale of bw_scale.scaled_matrix."""
        from ..exact.cyclo import Cyc
        from . import bw_scale
        B = [[Cyc.from_json(x.to_json()) for x in row] for row in X]
        E, N = bw_scale.scaled_matrix(B)
        if self.spherical:
            d = len(E)
            if any((not E[r][c].is_zero()) != (r == c) for r in range(d) for c in range(d)) or \
                    any(E[r][r] != E[0][0] for r in range(d)):
                raise AssertionError("%s: a splitting matrix that is not a multiple of the identity" % self.stem)
            return {"N": N.to_json(), "diagonal": E[0][0].to_json()}
        partners = []
        for mu in range(len(E[0])):
            partners.append({"mu": mu + 1, "terms": [{"i": r + 1, "e": E[r][mu].to_json()}
                                                     for r in range(len(E)) if not E[r][mu].is_zero()]})
        return {"N": N.to_json(), "partners": partners}

    # -- the record's fields
    def record_blocks(self, twoJ, out, spinor):
        rows = self.rows(twoJ)
        blocks = []
        for x in out:
            E = x["E"]
            fm, k = x["corep"]
            f, n, kap, c = x["src"]
            blk = {"twoJ": twoJ} if spinor else {"J": twoJ // 2}
            blk["corepresentation"] = fm
            if k is not None and self.model.H.indexed(fm):
                blk["index"] = LCC.frac_text(k)
            src = {"irrep": f}
            if n is not None and self.model.G.indexed(f):
                src["index"] = LCC.frac_text(n)
            src["kappa"] = kap
            blk.update({"kappa": x["kappa"], "dim": len(E[0]), "from": src,
                        "vectors": [BWB.record_vector(twoJ, spinor, rows, E, mu) for mu in range(len(E[0]))]})
            blocks.append(blk)
        return blocks

    def subduction_basis(self, spinor):
        cap = TWOJ_CAP[self.cat]
        if spinor:
            js = list(range(1, cap + 1, 2))
            src = pointer("double", self.model.G.stem, "/subduction_basis")
        else:
            js = list(range(0, cap + 1, 2))
            src = pointer("rotation", self.model.G.rot.stem, "/subduction_basis")
        blocks = []
        for twoJ in js:
            p = 1 if spinor else (-1) ** (twoJ // 2)
            blocks += self.record_blocks(twoJ, self.bases(twoJ, p, spinor), spinor)
        en = {"twoJ_min": 1, "twoJ_max": cap} if spinor else {"J_min": 0, "J_max": cap // 2}
        en.update({"block_count": len(blocks), "vector_count": sum(len(b["vectors"]) for b in blocks),
                   "blocks": blocks})
        return {"status": "split", "from": src, "enumerated": en}


def add_to_record(catalogue, stem, rec):
    """Add splitting[].blocks and subduction_basis to the record of a continuous group of magnetic type III being
    built: the vector families in magnetic (J <= 4), the spinor ones in magnetic-double (2J <= 7)."""
    cb = CBW(catalogue, stem, rec)
    spinor = catalogue == "magnetic-double"
    rules = cb.splitting_rules(spinor)
    for entry in rec["splitting"]:
        entry["blocks"] = rules[entry["irrep"]]
    rec["subduction_basis"] = cb.subduction_basis(spinor)
    return rec


# ---------------------------------------------------------------- the couplings of a level
class CRoute:
    """The inherited copy rule of the couplings of a level of a continuous record of magnetic type III (section 37.8):
    the copies in the quantity are the vector bases above at the rank and the parity of the kind; the copies in the
    operators of a member of an axial group are those of the family laws of `clebsch_gordan` in D (x) D'' at the
    member's index, carried onto D (x) Dbar by Z^-1 (lc_type3.py), and on a restriction or a member of D^(J) the vector
    bases at the ranks k <= 2j applied to the unit tensor operators.  The candidates run by the vector members of M
    (the families in their order, then the index), the conjugate of an earlier member skipped, then kappa_op, kappa_q
    and the unit of the commutant."""

    def __init__(self, cb):
        self.cb = cb
        self.F = cb.F
        self.vorder = [e["family"] for e in cb.model.vcoreps]
        self.vcases = {e["family"]: e["case"] for e in cb.model.vcoreps}
        self._ops = {}
        self._skip = {}

    # -- conjugates by the character on the test elements of H
    def chars(self, lv):
        return [LF.trace(lv.T[key]) for key in self.cb.keys_u]

    def is_conjugate(self, lv1, lv2):
        return [x.conjugate() for x in self.chars(lv1)] == self.chars(lv2)

    def skipped(self, f, k):
        """Whether the vector member (f, k) is the conjugate of an earlier member (the families in their order, a member
        of an indexed family conjugate to a member of the same index)."""
        key = (f, k)
        if key not in self._skip:
            cb = self.cb
            H = cb.model.H
            lv = cb.member(f, k if k is not None else 0, False)
            hit = False
            for g in self.vorder[:self.vorder.index(f)]:
                if H.indexed(g) != (k is not None):
                    continue
                if k is not None and k not in H.indices(g, k):
                    continue
                other = cb.member(g, k if k is not None else 0, False)
                if other.dim == lv.dim and self.is_conjugate(lv, other):
                    hit = True
                    break
            self._skip[key] = hit
        return self._skip[key]

    # -- the copies in the operators
    def op_copies(self, lv):
        key = (lv.name, lv.info.get("index"), lv.info["kind"])
        if key not in self._ops:
            if lv.info["kind"] == "restricted":
                self._ops[key] = self.op_restricted(lv)
            else:
                self._ops[key] = self.op_member(lv)
        return self._ops[key]

    def op_restricted(self, lv):
        twoj = lv.info["twoJ"]
        out = {}
        for k in range(0, twoj + 1):
            for x in self.cb.bases(2 * k, 1, False):
                lst = out.setdefault(x["corep"], [])
                lst.append((len(lst) + 1, T3.unit_tensor_ops(self.F, twoj, k, x["E"]), (-1) ** k))
        return out

    def conj_member(self, lv):
        """(family, index, level) of the member of the level's kind whose character is the conjugate of lv's."""
        cb = self.cb
        spinor = cb.double
        n = lv.info["index"]
        for e in cb.m_coreps(spinor):
            g = e["family"]
            kk = n if cb.model.H.indexed(g) else Fr(0)
            if cb.model.H.indexed(g) and kk not in cb.model.H.indices(g, kk):
                continue
            if not cb.model.H.indexed(g) and cb.model.H.indexed(lv.info["family"]):
                continue
            other = cb.member(g, kk, spinor)
            if other.dim == lv.dim and self.is_conjugate(lv, other):
                return g, kk, other
        raise AssertionError("%s: no conjugate of %s at %s" % (cb.stem, lv.name, n))

    def bar_Z(self, lv, lv2):
        """Z: Dbar -> D'' adapted to a, by the forms of section 33.1 on its row 1."""
        cb = self.cb
        F = self.F
        d = lv.dim
        conds = []
        for key in cb.keys_u:
            conds.append(lambda X, Tb=LF.conj(lv.T[key]), T2=lv2.T[key]: [[x - y for x, y in zip(r1, r2)]
                                                                         for r1, r2 in zip(LF.mat_mul(X, Tb),
                                                                                           LF.mat_mul(T2, X))])
        Ub, U2 = LF.conj(lv.T["a"]), lv2.T["a"]
        conds.append(lambda X: [[x - y for x, y in zip(r1, r2)]
                                for r1, r2 in zip(LF.mat_mul(X, Ub), LF.mat_mul(U2, LF.conj(X)))])
        sols = BWB.real_solve(F, d, d, conds)
        case = lv2.info["case"]
        Zs = BWB.choose(F, [LF.transpose(S) for S in sols], case, d if case == "a" else d // 2, 1)
        return LF.transpose(Zs[0])

    def op_member(self, lv):
        """{(family, index): [(kappa_op, [A_mu], s_A)]} of a member of an axial group: the copies of the record's family
        law of D (x) D'' at the indices of the two members, every column, tested on the test elements."""
        cb = self.cb
        F = self.F
        spinor = cb.double
        f, n = lv.info["family"], lv.info["index"]
        g, n2, lv2 = self.conj_member(lv)
        Zi = T3.inverse(F, self.bar_Z(lv, lv2))
        d = lv.dim
        prods = []
        for pr in cb.rec["clebsch_gordan"]["products"]:
            fa, fb = pr["a"]["corepresentation"], pr["b"]["corepresentation"]
            if (fa, fb) == (f, g) and LCC.holds(pr["condition"], n, n2):
                prods.append((pr, False))
            elif (fa, fb) == (g, f) and f != g and LCC.holds(pr["condition"], n2, n):
                prods.append((pr, True))
        if len(prods) != 1:
            raise AssertionError("%s: the family law of %s x %s at %s" % (cb.stem, f, g, n))
        pr, swapped = prods[0]
        ma, nb = (n2, n) if swapped else (n, n2)
        lva, lvb = (lv2, lv) if swapped else (lv, lv2)
        U12 = T3.kron(LF.conj(lva.T["a"]), LF.conj(lvb.T["a"]))
        cases = {e["family"]: e["case"] for e in cb.model.vcoreps}
        out = {}
        for cp in pr["couplings"]:
            c = cp["c"]
            kc = LCC.index_value(c.get("index"), nb, ma) if c.get("index") is not None else None
            fc = c["corepresentation"]
            lvc = cb.member(fc, kc if kc is not None else 0, False)
            Dc = lvc.dim
            Cm = LF.zeros(F, d * d, Dc)
            for part in cp["partners"]:
                for t in part["terms"]:
                    Cm[(t["i"] - 1) * d + (t["k"] - 1)][part["mu"] - 1] = F.exact(t["e"])
            full = all(any(not Cm[r][q].is_zero() for r in range(d * d)) for q in range(Dc))
            case = cases[fc]
            if not full and case != "a":
                dL = Dc // 2
                CL = [row[:dL] for row in Cm]
                if case == "b":
                    Nc = LF.conj(lvc.T["a"])
                    N = [row[dL:] for row in Nc[:dL]]
                    C2 = LF.scale(LF.conj(LF.mat_mul(LF.mat_mul(U12, CL), LF.dagger(N))), -1)
                else:
                    C2 = LF.conj(LF.mat_mul(U12, CL))
                Cm = [list(CL[r]) + list(C2[r]) for r in range(d * d)]
            for key in cb.keys_u:
                if not LF.mat_equal(LF.mat_mul(T3.kron(lva.T[key], lvb.T[key]), Cm), LF.mat_mul(Cm, lvc.T[key])):
                    raise AssertionError("%s: the family law %s x %s fails at %s" % (cb.stem, f, g, key))
            if not LF.mat_equal(LF.mat_mul(T3.kron(lva.T["a"], lvb.T["a"]), LF.conj(Cm)), LF.mat_mul(Cm, lvc.T["a"])):
                raise AssertionError("%s: the family law %s x %s is not adapted to a" % (cb.stem, f, g))
            As = []
            for mu in range(Dc):
                A = LF.zeros(F, d, d)
                for i in range(d):
                    for kk in range(d):
                        x = Cm[kk * d + i][mu] if swapped else Cm[i * d + kk][mu]
                        if x.is_zero():
                            continue
                        for j in range(d):
                            z = Zi[j][kk]
                            if not z.is_zero():
                                A[i][j] = A[i][j] + z * x
                As.append(A)
            out.setdefault((fc, kc), []).append((cp["kappa"], As, 1))
        return out

    # -- the couplings
    def spherical(self, lv, kind, l):
        """A member of D^(J) of a spherical group: the copy of D^(l) in the operators is the unit tensor operator of
        rank l times c_l (the bases at rank l and p = +1, c_l 1) and the copy in the quantity the kets times c'_l (the
        bases at rank l and the kind's parity), so the one candidate is c_l conj(c'_l) times the 3j tensor of
        lc_continuous.scalar_coupling, of sign s = (-1)^l tau under a, and its Hermitian part is the coupling."""
        cb = self.cb
        F = self.F
        ct, xi0 = LCC.scalar_coupling(cb.model, lv, l)
        if ct is None:
            return []
        raw = ct if xi0 == "1" else {k: v * (-F.i) for k, v in ct.items()}
        p, tau = LC.kind_parity(kind, l), LC.kind_tau(kind)
        c_op = cb.bases(2 * l, 1, False)[0]["E"][0][0]
        c_q = cb.bases(2 * l, p, False)[0]["E"][0][0]
        X = {k: v * c_op * c_q.conjugate() for k, v in raw.items()}
        s = (-1) ** l * tau
        Hx = T3.herm_part(F, X, l, s)
        if not Hx:
            return []
        f = cb.model.vcoreps[0]["family"]
        return [dict(e=Hx, via=LCC.gid(f, l), kappa_op=1, kappa_q=1, unit="1", xi="1" if s == 1 else "i")]

    def couplings(self, lv, kind, l):
        cb = self.cb
        F = self.F
        if cb.spherical and lv.info.get("member"):
            return self.spherical(lv, kind, l)
        opc = self.op_copies(lv)
        p, tau = LC.kind_parity(kind, l), LC.kind_tau(kind)
        q = cb.bases(2 * l, p, False)
        d = lv.dim
        ech = LF.Echelon(d * d * (2 * l + 1))
        vias = sorted({x["corep"] for x in q} & set(opc),
                      key=lambda v: (self.vorder.index(v[0]), v[1] if v[1] is not None else -1))
        kept = []
        for via in vias:
            if self.skipped(*via):
                continue
            qs = [x for x in q if x["corep"] == via]
            D = len(qs[0]["E"][0])
            units = T3.commutant_basis(F, self.vcases[via[0]], D)
            for kop, As, sA in opc[via]:
                s = sA * tau
                for x in qs:
                    for lab, r in units:
                        Br = LF.mat_mul(x["E"], r)
                        Bth = [LC.theta_e([Br[i][mu] for i in range(2 * l + 1)], 2 * l) for mu in range(D)]
                        Hx = T3.herm_part(F, T3.tensor_from(F, As, Bth, l), l, s)
                        if not Hx or not ech.add(LC.real_coords(F, Hx, d, l)):
                            continue
                        kept.append(dict(e=Hx, via=LCC.gid(via[0], via[1]), kappa_op=kop, kappa_q=x["kappa"],
                                         unit=lab, xi="1" if s == 1 else "i"))
        return kept
