"""The subgroup lattice of a magnetic double point group 2M (magnetic-double/CONVENTIONS.md section 48): the classes of its
subgroups under conjugation by its elements.

A subgroup S of 2M contains E-bar or meets {E, E-bar} in E alone.  In the first case it is the preimage of its image, a
subgroup K of M; in the second it is a section over K, which the covering map carries one to one onto K.  The classes of
the preimages are thus those of M (volume III's lattice of M, section 36 of its conventions), and over each class of M
lie the classes of its sections, if any.  An element of 2M conjugates as its label does in 2G, with t unchanged (Theta and
E-bar are central), so the sections over a representative K fall into the orbits of the preimage of the normalizer of K
in M.

A node has its id, the node of M's lattice it lies over (`node`, an id of volume III's lattice of M, which is G's in
magnetic type III), its `kind` ("preimage" or "section"), its magnetic type, symbol and record, its order, the number of
its conjugates, whether it is normal, the classes of its normalizer and centralizer in 2M, and the classes that it
covers.  The nodes are sorted by order, then by the place of their node in M's lattice (a section has half the order of
the preimage over the same node, so the two never tie), the sections over one node by their least members."""
import itertools

from .. import names
from . import pointer

OUTSIDE = "outside-the-catalogue"


def _null():
    return {"value": None, "reason": OUTSIDE}


class Elements:
    """The elements of 2M as integers (a label x of 2G in magnetic type III; x + t |2G| in a grey group), their product,
    inverses and the table of conjugation."""

    def __init__(self, M):
        self.M = M
        G = M.G
        self.n2 = G.n
        if M.grey:
            self.all = list(range(2 * G.n))
        else:
            self.all = list(range(G.n))
        self.size = len(self.all)
        self.mul = [[self._mul(a, b) for b in self.all] for a in self.all]
        e = G.e
        self.inv = [next(b for b in self.all if self.mul[a][b] == e) for a in self.all]
        # conj[g][s] = g s g^-1 (the product that applies g^-1 first, as volume III's lattice reads conjugation)
        self.conj = [[self.mul[self.mul[g][s]][self.inv[g]] for s in self.all] for g in self.all]

    def _mul(self, a, b):
        M, G = self.M, self.M.G
        if M.grey:
            x, s = a % G.n, a // G.n
            y, u = b % G.n, b // G.n
            r = G.mt[x][y]
            if s and u:
                r = G.mt[G.z][r]
            return r + G.n * (s ^ u)
        return M.mul(a, b)

    def label(self, a):
        return a % self.n2

    def t(self, a):
        return a // self.n2 if self.M.grey else self.M.t(a)


def m_subgroups(M):
    """[(volume III's node entry, the representative subgroup of M as a set of (g, t))] in the order of M's lattice."""
    G1 = M.G.G
    M3 = M.M3
    lat = M3["subgroup_lattice"]
    rep = {nd["id"]: frozenset(nd["embedding"]["representative"]["elements"]) for nd in G1.rec["subgroup_lattice"]["nodes"]}
    members = {nd["id"]: [frozenset(m["elements"]) for m in nd["embedding"]["members"]]
               for nd in G1.rec["subgroup_lattice"]["nodes"]}
    out = []
    if not M.grey:
        chi = {k: M.t(2 * k) for k in range(G1.n)}
        for nd in lat["nodes"]:
            K = rep[nd["node"]]
            out.append((nd, frozenset((k, chi[k]) for k in K)))
        return out
    for nd in lat["nodes"]:
        K = rep[nd["node"]]
        t = nd["magnetic_type"]
        if t == "I":
            S = frozenset((k, 0) for k in K)
        elif t == "II":
            S = frozenset((k, s) for k in K for s in (0, 1))
        else:
            Kp = members[nd["unitary"]["node"]][nd["unitary"]["member"]]
            if not Kp < K:
                raise AssertionError("%s: the unitary half of %s is not in its group" % (M.m, nd["id"]))
            S = frozenset((k, 0) for k in Kp) | frozenset((k, 1) for k in K - Kp)
        out.append((nd, S))
    return out


def preimage(E, S):
    """The elements of 2M over the subgroup S of M (pairs (g, t))."""
    M = E.M
    return frozenset(a for a in E.all if (M.G.base[E.label(a)], E.t(a)) in S)


def sections(E, S):
    """[the subgroups of 2M that the covering map carries one to one onto S]: the bits b over the elements of S with
    b_g + b_h + c + t_g t_h = b_gh over GF(2), each element (g, t) of S lifted to the element of label 2g + b of 2G."""
    M = E.M
    G = M.G
    els = sorted(S)
    pos = {x: i for i, x in enumerate(els)}

    def lift(x, b):
        g, t = x
        lab = 2 * g + b
        return lab + G.n * t if M.grey else lab
    # the product of two lifts with bits 0 is the lift of the product with the bit c + t t' (read from the table)
    piv = {}
    for x, y in itertools.product(els, repeat=2):
        p = E.mul[lift(x, 0)][lift(y, 0)]
        g = G.base[E.label(p)]
        z = (g, E.t(p))
        if z not in pos:
            raise AssertionError("%s: a subgroup of M that is not closed" % M.m)
        c = E.label(p) % 2
        v = (1 << pos[x]) ^ (1 << pos[y]) ^ (1 << pos[z])
        rhs = c
        while v:
            k = v.bit_length() - 1
            if k not in piv:
                piv[k] = (v, rhs)
                break
            q, b = piv[k]
            v ^= q
            rhs ^= b
        if not v and rhs:
            return []
    free = [i for i in range(len(els)) if i not in piv]
    out = []
    for bits in itertools.product((0, 1), repeat=len(free)):
        b = sum(x << i for x, i in zip(bits, free))
        for k, (v, rhs) in sorted(piv.items()):
            b |= (rhs ^ (bin(v & b).count("1") % 2)) << k
        T = frozenset(lift(x, (b >> pos[x]) & 1) for x in els)
        if any(E.mul[p][q] not in T for p in T for q in T):
            raise AssertionError("%s: a section that is not closed" % M.m)
        out.append(T)
    return out


def orbits(E, sets, by):
    """The orbits of the sets under conjugation by the elements `by`, each orbit by its least member (sorted tuples)."""
    remaining, out = set(sets), []
    while remaining:
        T = min(remaining, key=lambda s: sorted(s))
        orb = {frozenset(E.conj[g][s] for s in T) for g in by}
        orb.add(T)
        remaining -= orb
        out.append(T)
    return out


def symbol_of(kind, nd, second=False):
    s = nd["symbol"]
    if kind == "preimage":
        return "2" + s
    return s + ("b" if second else "")


def record_of(kind, nd, inv_bit):
    """The record of a node: a preimage of type I is volume II's 2K, one of type II or III a preimage of this catalogue; a
    section of type I is volume II's section over K (the second class over S_2n with the inversion lifted to E-bar i, b
    appended), one of type III a section of this catalogue named likewise."""
    rec = nd["record"]
    if not isinstance(rec, str):
        return _null(), False
    cat, stem = rec.split("#")[0].split("/")
    second = inv_bit == 1
    if kind == "preimage":
        if cat == "rotation":
            return pointer("double", names.preimage_stem(stem)), False
        target = "2" + stem
        return (pointer("magnetic-double", target) if target in names.MAGNETIC_DOUBLE_NAMES else _null()), False
    target = stem + ("b" if second else "")
    if cat == "rotation":
        return (pointer("double", target) if target in names.DOUBLE_SECTIONS else _null()), second
    return (pointer("magnetic-double", target) if target in names.MAGNETIC_DOUBLE_NAMES else _null()), second


def classes(M):
    """The classes of subgroups of 2M in the order of its lattice: (the elements E, [(sort key, kind, M's node entry,
    representative, the bit of the inversion's lift)], [the set of the members of each class])."""
    E = Elements(M)
    G = M.G
    ki = next((k for k in range(G.G.n) if _is_inversion(G.G, k)), None)
    inv_idx = None if ki is None else 2 * ki             # the canonical lift (i, 0); (i, 1) is 2 ki + 1
    entries = []                                   # (sort key, node entry, representative)
    for place, (nd, S) in enumerate(m_subgroups(M)):
        P = preimage(E, S)
        entries.append(((len(P), place, 0, ()), "preimage", nd, P, None))
        secs = sections(E, S)
        if not secs:
            continue
        norm_M = [a for a in E.all if frozenset(E.conj[a][p] for p in P) == P]
        for T in orbits(E, secs, norm_M):
            ib = None
            if inv_idx is not None:
                lifts = {E.label(a) for a in T}
                ib = 1 if (inv_idx + 1) in lifts else 0 if inv_idx in lifts else None
            entries.append(((len(T), place, 1, tuple(sorted(T))), "section", nd, T, ib))
    entries.sort(key=lambda x: x[0])
    conjugates = [{frozenset(E.conj[g][s] for s in x[3]) for g in E.all} for x in entries]
    return E, entries, conjugates


def section_nodes(M, bits):
    """For each node of M's lattice, in its order, the index of the node of 2M's lattice that holds the subgroup over it
    of the section of lift bits `bits` (magnetic-double/CONVENTIONS.md section 47): the elements of the section over the
    node's representative K, labels 2g + b(g) of 2G.  Since 2M is the section times {E, E-bar}, its classes of subgroups
    of the section are those of the section, one over each node of M."""
    if M.grey:
        raise ValueError("%s: a group of magnetic type II has no section" % M.m)
    E, entries, conjugates = classes(M)
    S = frozenset(2 * k + b for k, b in enumerate(bits))
    out = []
    for nd, K in m_subgroups(M):
        SK = frozenset(2 * g + bits[g] for g, _ in K)
        if not SK <= S:
            raise AssertionError("%s: the lifts over %s are not in the section" % (M.m, nd["node"]))
        found = [j for j, cl in enumerate(conjugates) if SK in cl]
        if len(found) != 1 or entries[found[0]][1] != "section" or entries[found[0]][2]["node"] != nd["node"]:
            raise AssertionError("%s: the section over the node %s lies in the classes %s" % (M.m, nd["node"], found))
        out.append(found[0])
    if [k for k, b in enumerate(bits)] != sorted(g for g, _ in m_subgroups(M)[-1][1]):
        raise AssertionError("%s: the last node of M's lattice is not M" % M.m)
    return out


def subgroup_lattice(M):
    E, entries, conjugates = classes(M)
    reps = [x[3] for x in entries]
    ids = ["n%02d" % k for k in range(len(entries))]
    where = {}
    for k, cl in enumerate(conjugates):
        for S in cl:
            where[S] = k
    below = []
    for j, R in enumerate(reps):
        b = set()
        for i in range(len(reps)):
            if i != j and len(reps[i]) < len(R) and len(R) % len(reps[i]) == 0 and any(S <= R for S in conjugates[i]):
                b.add(i)
        below.append(b)
    nodes = []
    for j, (key, kind, nd, R, ib) in enumerate(entries):
        covers = sorted(i for i in below[j] if not any(i in below[k] for k in below[j]))
        normalizer = frozenset(a for a in E.all if frozenset(E.conj[a][s] for s in R) == R)
        centralizer = frozenset(a for a in E.all if all(E.conj[a][s] == s for s in R))
        rec, second = record_of(kind, nd, ib)
        out = {"id": ids[j], "node": nd.get("id", nd["node"]), "kind": kind, "magnetic_type": nd["magnetic_type"],
               "symbol": symbol_of(kind, nd, second), "record": rec, "order": len(R),
               "class_size": len(conjugates[j]), "normal": len(conjugates[j]) == 1,
               "normalizer": ids[where[normalizer]], "centralizer": ids[where[centralizer]],
               "covers": [ids[i] for i in covers]}
        nodes.append(out)
    return {"lattice": pointer("magnetic", M.m, "/subgroup_lattice"), "nodes": nodes}


def _is_inversion(P, k):
    from ..exact.cyclo import Cyc
    m = P.P[k]
    return all(m[i][j] == (Cyc.rational(-1) if i == j else Cyc.zero()) for i in range(3) for j in range(3))
