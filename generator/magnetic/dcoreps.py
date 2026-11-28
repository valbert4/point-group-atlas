"""The spinor corepresentations of a magnetic double point group 2M, their table, the splitting table from 2G1', the
derived values of the antiunitary elements and the symmetrized powers (magnetic-double/CONVENTIONS.md sections 40 to 45).

2M is the preimage in Pin^-(3)1' of a magnetic point group M of volume III: 2G1' (magnetic type II) or
2M = 2H u Theta(2G \\ 2H) (magnetic type III, 2H the node of 2G over the node of H in volume III's record).  An element is
(x, t), x in 2G and t = 0, 1, and the law of section 40.2 is (x, t)(y, u) = (E-bar^(t u) x y, t + u mod 2): in magnetic
type III the label x names the element and t = chi(pi(x)); in magnetic type II both t occur over every x.  Theta and E-bar
are central, so the classes of 2M are those of 2G inside 2H and Theta times those outside it, and conjugation by an
antiunitary element is 2G's conjugation by its label.

For the spinor irreps L of 2H (those with chi(E-bar) = -d):
- magnetic type II: iota = -nu_FS (Theta^2 = E-bar acts as -1); N of the cases (a) and (b) is sqrt(d) times 2G's block
  L x L -> trivial of volume II (the block rule), by pointer;
- magnetic type III: the representative a = Theta (g_a, 0), g_a volume III's; iota = (1/|2H|) sum over the labels x of
  the antiunitary elements of chi_L(E-bar x^2); the conjugate irrep has the character chi_L(a h a^-1)^*, the
  conjugation 2G's (the table's mt[mt[a][h]][a^-1], as volume III); N with D(h)^T N = N D(a h a^-1)^*T and
  N N^* = iota D(a^2)^T, a^2 = E-bar x_a^2, scaled as a Clebsch-Gordan block (rotation C 10.3).
The corepresentations on which E-bar acts as +1 are volume III's of M, which the records name by a pointer; this module
reads them where a decomposition reaches them (the squares of the spinor corepresentations)."""
from fractions import Fraction as F

from .. import names, serialize
from ..exact.cyclo import Cyc, csum
from ..tables import clebsch_gordan as CG
from . import dpoint as DP
from . import point as PT

CASE_OF = {1: "a", -1: "b", 0: "c"}


def magnetic_record(stem):
    return serialize.read_json(names.catalogue_path("magnetic", "%s/%s.json" % (names.RECORDS_DIR, stem)))


class MagneticDouble:
    """The group 2M of the record 2<M>: 2G and 2H (Dpoint), phi (2H's index -> 2G's), the labels of the antiunitary
    elements, the representative a (a label of 2G), the conjugation, a^2 and the squares of the antiunitary elements as
    indices of 2H, and volume III's record of M."""

    def __init__(self, m):
        self.m = m
        self.M3 = magnetic_record(m)
        g3 = self.M3["group"]
        self.grey = g3["magnetic_type"] == "II"
        gstem = g3["G"].split("#")[0].split("/")[1]
        self.G = DP.point("2" + gstem)
        if self.grey:
            self.H = self.G
            self.phi = list(range(self.G.n))
            self.inv_phi = {x: x for x in self.phi}
            self.coset = list(range(self.G.n))            # every label, with t = 1
            self.a = None
            self.conj = list(range(self.G.n))
            self.a2 = self.G.z                           # Theta^2 = E-bar
            self.squares = [self.G.mt[self.G.z][self.G.mt[x][x]] for x in range(self.G.n)]
            self.node = None
            return
        hstem = g3["H"].split("#")[0].split("/")[1]
        P = PT.point(gstem)
        phi1 = P.node_map(g3["node"])
        self.node = self.G.node_over({2 * k + b for k in phi1 for b in (0, 1)})
        if self.G.emb[self.node]["subgroup"]["double_class"] != "2" + hstem:
            raise AssertionError("%s: the node %s of 2G is of class %s" % (m, self.node,
                                                                        self.G.emb[self.node]["subgroup"]["double_class"]))
        self.H = DP.point("2" + hstem)
        self.phi = self.G.node_map(self.node)
        if any(self.phi[x] // 2 != phi1[x // 2] or self.G.base[self.phi[x]] != phi1[self.H.base[x]]
               for x in range(self.H.n)):
            raise AssertionError("%s: the monomorphism of 2H does not cover volume I's" % m)
        self.inv_phi = {x: i for i, x in enumerate(self.phi)}
        self.coset = [x for x in range(self.G.n) if x not in self.inv_phi]
        G = self.G
        ga = self.M3["representative"]
        self.a = next(x for x in range(G.n) if G.base[x] == ga and G.bar[x] == 0)
        if self.a != min(self.coset):
            raise AssertionError("%s: the canonical lift of g_a is not the least label outside 2H" % m)
        ainv = G.inv[self.a]
        self.conj = [self.inv_phi[G.mt[G.mt[self.a][x]][ainv]] for x in self.phi]
        self.a2 = self.inv_phi[self.mul(self.a, self.a)]
        self.squares = [self.inv_phi[self.mul(x, x)] for x in self.coset]

    # ---------------------------------------------------------------- the law (section 40.2)
    def t(self, x):
        return 0 if x in self.inv_phi else 1

    def mul(self, x, y):
        """The product of two labels of magnetic type III under the law: E-bar times 2G's when both are antiunitary."""
        G = self.G
        r = G.mt[x][y]
        return G.mt[G.z][r] if self.t(x) and self.t(y) else r

    def order(self, x):
        """The order of the antiunitary element labeled x (Theta x in a grey group)."""
        G = self.G
        if self.grey:
            y, t, k = x, 1, 1
            while not (y == G.e and t == 0):
                # (y, t)(x, 1) = (E-bar^t y x, t + 1)
                y = G.mt[y][x]
                if t:
                    y = G.mt[G.z][y]
                t ^= 1
                k += 1
            return k
        y, k = x, 1
        while y != G.e:
            y = self.mul(y, x)
            k += 1
        return k

    # ---------------------------------------------------------------- the cases
    def indicator(self, L):
        H = self.H
        if self.grey:
            return -H.irrep[L]["frobenius_schur"]
        s = csum([H.chi(L, x) for x in self.squares]) * Cyc.rational(F(1, H.n))
        if not s.is_rational() or s.as_fraction() not in (-1, 0, 1):
            raise AssertionError("%s: the indicator of %s is %r" % (self.m, L, s))
        return int(s.as_fraction())

    def conjugate(self, L):
        H = self.H
        if self.grey:
            return H.irrep[L]["conjugate_of"] or L
        target = [H.chi(L, self.conj[x]).conjugate() for x in range(H.n)]
        found = [i for i in H.spinor_ids if all(H.chi(i, x) == target[x] for x in range(H.n))]
        if len(found) != 1:
            raise AssertionError("%s: the conjugate of %s: %s" % (self.m, L, found))
        return found[0]

    def corepresentations(self):
        """[(L, case, indicator, partner)] of the spinor irreps of 2H, in its order, a pair under its first member."""
        out, seen = [], set()
        for L in self.H.spinor_ids:
            if L in seen:
                continue
            iota = self.indicator(L)
            partner = self.conjugate(L)
            seen.add(L)
            if iota == 0:
                if partner == L:
                    raise AssertionError("%s: case (c) without a partner: %s" % (self.m, L))
                seen.add(partner)
            elif partner != L:
                raise AssertionError("%s: case %s with a partner: %s" % (self.m, CASE_OF[iota], L))
            out.append((L, CASE_OF[iota], iota, partner if iota == 0 else None))
        return out

    def vector_corepresentations(self):
        """[(L, case, indicator, partner)] of volume III's record of M (the corepresentations on which E-bar is +1)."""
        out = []
        for e in self.M3["corepresentations"]:
            iota = e.get("indicator")
            if iota is None:
                iota = {"a": 1, "b": -1, "c": 0}[e["case"]]
            out.append((e["irrep"], e["case"], iota, e.get("partner")))
        return out

    # ---------------------------------------------------------------- N
    def grey_N(self, L):
        """(pointer path, N) of a grey corepresentation of the case (a) or (b): N = sqrt(d / n) E of 2G's block L x L ->
        trivial, row (mu1, mu2) as row mu1 and column mu2; the block must be real, and N exact (n d a square)."""
        G = self.G
        path, c = G.self_coupling(L)
        d = G.dim(L)
        n = PT.exact(c["N"]).as_fraction()
        s = Cyc.rational(rational_sqrt(F(d) / n))
        N = [[Cyc.zero()] * d for _ in range(d)]
        for t in c["partners"][0]["terms"]:
            x = PT.exact(t["e"])
            if x.conjugate() != x:
                raise AssertionError("%s: the block %s x %s -> %s is not real" % (G.stem, L, L, G.trivial))
            N[t["i"] - 1][t["k"] - 1] = x * s
        self.check_N(L, N, Cyc.one())
        return path, N

    def intertwiner(self, L):
        """(E, N) of magnetic type III: E exact, N = (E^dagger E)_11, the operator form D(h)^T."""
        H = self.H
        D = H.D(L)
        d = H.dim(L)
        for i in range(d):
            for j in range(d):
                X = [[csum([D[h][i][k] * D[self.conj[h]][j][l] for h in range(H.n)
                            if not (D[h][i][k].is_zero() or D[self.conj[h]][j][l].is_zero())])
                      for l in range(d)] for k in range(d)]
                if any(not x.is_zero() for row in X for x in row):
                    E, Nn = CG.canon(X)
                    self.check_N(L, E, Nn)
                    return E, Nn
        raise AssertionError("%s: no intertwiner for %s" % (self.m, L))

    def check_N(self, L, E, Nn):
        """D(h)^T E = E conj(D(a h a^-1))^T, E E^dagger = N 1 and E E^* = iota N D(a^2)^T (magnetic C 32.2 read for 2M)."""
        H = self.H
        D = H.D(L)
        d = H.dim(L)
        for h in range(H.n):
            A = PT.transpose(D[h])
            B = PT.transpose(PT.conj(D[self.conj[h]]))
            if not PT.equal(PT.mat_mul(A, E), PT.mat_mul(E, B)):
                raise AssertionError("%s: N of %s does not intertwine" % (self.m, L))
        Ed = PT.transpose(PT.conj(E))
        if not PT.equal(PT.mat_mul(E, Ed), PT.scal(Nn, PT.identity(d))):
            raise AssertionError("%s: N of %s is not unitary" % (self.m, L))
        rhs = PT.scal(Nn * Cyc.rational(self.indicator(L)), PT.transpose(D[self.a2]))
        if not PT.equal(PT.mat_mul(E, PT.conj(E)), rhs):
            raise AssertionError("%s: N N^* of %s is not iota D(a^2)" % (self.m, L))

    # ---------------------------------------------------------------- the table and the classes
    def merged_classes(self):
        """The orbits of 2M on 2H's classes: h -> a h^-1 a^-1 (h -> h^-1 in a grey group, Theta central)."""
        H, G = self.H, self.G
        mapped = {}
        for c in H.classes:
            x = H.class_of.index(c)
            if self.grey:
                mapped[c] = H.class_info[c]["inverse_class"]
            else:
                gx = self.phi[x]
                y = G.mt[G.mt[G.inv[self.a]][G.inv[gx]]][self.a]
                mapped[c] = H.class_of[self.inv_phi[y]]
        out, done = [], set()
        for c in H.classes:
            if c in done:
                continue
            orb = sorted({c, mapped[c]}, key=H.classes.index)
            done |= set(orb)
            out.append(orb)
        return out

    @staticmethod
    def constituents(entry):
        L, case, iota, partner = entry
        return [L, L] if case == "b" else [L, partner] if case == "c" else [L]

    def class_characters(self, entry):
        """{class of 2H: the character of the corepresentation}, the sum of its constituents' (a vector corepresentation
        of M: its constituents lifted, chi(g, b) = chi(g))."""
        H = self.H
        return {c: csum([H.chi_class(L)[c] for L in self.constituents(entry)]).minimal() for c in H.classes}

    def antiunitary_classes(self):
        """For each class of 2G that labels antiunitary elements: element_order, inverse_class, power_map and ambivalent
        of a = Theta x under the law (section 40.2): a^-1 is labeled E-bar x^-1 and a^2 = E-bar x^2."""
        G = self.G
        out = []
        for c in G.classes:
            x = G.class_of.index(c)
            if not self.grey and x in self.inv_phi:
                continue
            sq = G.mt[G.z][G.mt[x][x]]
            inv_label = G.mt[G.z][G.inv[x]]
            out.append({"class": c, "element_order": self.order(x), "inverse_class": G.class_of[inv_label],
                        "power_map": G.class_of[sq], "ambivalent": G.class_of[inv_label] == c})
        return out

    def signs(self):
        """The classes of 2G in the order of its record, each with its elements and the sign of the elements of 2M over
        them (magnetic type III)."""
        G = self.G
        return [{"class": c, "elements": [x for x in range(G.n) if G.class_of[x] == c],
                 "sign": -1 if self.t(G.class_of.index(c)) else 1} for c in G.classes]

    # ---------------------------------------------------------------- restrictions
    def restriction(self, ids):
        """{L: multiplicity} over the spinor irreps of 2H of the sum of 2G's spinor irreps ids restricted to 2H."""
        H, G = self.H, self.G
        out = {}
        for L in H.spinor_ids:
            s = csum([csum([G.chi(g, self.phi[h]) for g in ids]) * H.chi(L, h).conjugate() for h in range(H.n)])
            s = (s * Cyc.rational(F(1, H.n))).minimal()
            if not s.is_rational() or s.as_fraction().denominator != 1 or s.as_fraction() < 0:
                raise AssertionError("%s: a multiplicity %r" % (self.m, s))
            if s.as_fraction():
                out[L] = int(s.as_fraction())
        return out

    @staticmethod
    def regroup(mult, coreps):
        out = []
        for L, case, _, partner in coreps:
            m = mult.get(L, 0)
            if case == "c" and mult.get(partner, 0) != m:
                raise AssertionError("a restriction not invariant under the antiunitary half")
            if case == "b":
                if m % 2:
                    raise AssertionError("an odd multiplicity of a case (b) irrep")
                m //= 2
            if m:
                out.append((L, m))
        return out

    def splitting(self, coreps):
        """One row for each spinor corepresentation of 2G1' (a pseudoreal irrep of 2G, a real one doubled, a complex pair
        under its first irrep): its restriction to 2M in spinor corepresentations (section 44)."""
        G = self.G
        rows, seen = [], set()
        for ir in G.spinor:
            g = ir["id"]
            if g in seen:
                continue
            seen.add(g)
            if ir["frobenius_schur"] == 1:
                ids = [g, g]
            elif ir["frobenius_schur"] == 0:
                ids = [g, ir["conjugate_of"]]
                seen.add(ir["conjugate_of"])
            else:
                ids = [g]
            terms = self.regroup(self.restriction(ids), coreps)
            rows.append({"irrep": g, "terms": [{"corepresentation": c, "multiplicity": m} for c, m in terms]})
        return rows

    # ---------------------------------------------------------------- symmetrized powers
    def power_classes(self, k):
        H = self.H
        out = {}
        for c in H.classes:
            h = H.class_of.index(c)
            x = H.e
            for _ in range(k):
                x = H.mt[x][h]
            out[c] = H.class_of[x]
        return out

    def symmetrized_powers(self, coreps, vector):
        """For each spinor corepresentation: the decompositions of its symmetrized and antisymmetrized squares into the
        corepresentations of M (E-bar acts on them as +1) and of its symmetrized cube into spinor corepresentations
        (section 45), from their characters on the classes of 2H (magnetic C 34)."""
        H = self.H
        size = {c: H.class_info[c]["size"] for c in H.classes}
        allc = list(vector) + list(coreps)
        chars = [self.class_characters(e) for e in allc]
        norms = [csum([x[c] * x[c].conjugate() * Cyc.rational(size[c]) for c in H.classes]).as_fraction()
                 for x in chars]
        square, cube = self.power_classes(2), self.power_classes(3)
        unit = H.class_of[H.e]

        def decompose(values):
            terms, left = [], dict(values)
            for entry, x, norm in zip(allc, chars, norms):
                n = csum([values[c] * x[c].conjugate() * Cyc.rational(size[c]) for c in H.classes]).minimal()
                if not n.is_rational():
                    raise AssertionError("%s: a count of %s is %r" % (self.m, entry[0], n))
                n = n.as_fraction() / norm
                if n.denominator != 1 or n < 0:
                    raise AssertionError("%s: a count of %s is %s" % (self.m, entry[0], n))
                if n:
                    terms.append({"corepresentation": entry[0], "multiplicity": int(n)})
                    left = {c: left[c] - x[c] * Cyc.rational(n) for c in H.classes}
            if any(not v.is_zero() for v in left.values()):
                raise AssertionError("%s: the corepresentations of a power do not add up to it" % self.m)
            return terms

        out = []
        half, sixth = Cyc.rational(F(1, 2)), Cyc.rational(F(1, 6))
        for entry in coreps:
            x = self.class_characters(entry)
            powers = {
                "symmetrized_square": {c: (x[c] * x[c] + x[square[c]]) * half for c in H.classes},
                "antisymmetrized_square": {c: (x[c] * x[c] - x[square[c]]) * half for c in H.classes},
                "symmetrized_cube": {c: (x[c] * x[c] * x[c] + x[c] * x[square[c]] * Cyc.rational(3)
                                         + x[cube[c]] * Cyc.rational(2)) * sixth for c in H.classes}}
            d = x[unit].as_fraction()
            dims = {"symmetrized_square": d * (d + 1) / 2, "antisymmetrized_square": d * (d - 1) / 2,
                    "symmetrized_cube": d * (d + 1) * (d + 2) / 6}
            row = {"corepresentation": entry[0]}
            for key, values in powers.items():
                if values[unit].as_fraction() != dims[key]:
                    raise AssertionError("%s: %s of %s has the dimension %r" % (self.m, key, entry[0], values[unit]))
                row[key] = decompose(values)
            out.append(row)
        return out


def rational_sqrt(q):
    import math
    q = F(q)
    n, d = math.isqrt(q.numerator), math.isqrt(q.denominator)
    if n * n != q.numerator or d * d != q.denominator:
        raise AssertionError("%s is not the square of a rational" % q)
    return F(n, d)
