"""The invariants of a magnetic group in two vectors (magnetic/CONVENTIONS.md section 35.1): the field
two_vectors holds the pair of a polar vector even under time reversal and an axial vector odd under
time reversal, such as a polarization and a magnetization, and the field vector_pairs the other
nine pairs of the four kinds, two vectors of one kind included.  The point groups of volume I hold
the three pairs of a polar and an axial vector without time reversal (rotation/CONVENTIONS.md
section 13.5), computed here as a magnetic group without antiunitary elements (point_pairs).

An element of M over g, of sign theta, moves a vector of each of the four kinds of section 31.2 by
s P(g) with s = 1, det g, theta and theta det g (polar or axial, even or odd under time reversal).
For a pair, a vector u of the first kind and a vector v of the second, M acts on the polynomials in
u = (u_x, u_y, u_z) and v as on the polynomials in x, y, z (rotation/CONVENTIONS.md section 13):
the element sends u_j to sum_i u_i s_1 P(g)_ij and v_j to sum_i v_i s_2 P(g)_ij.  Two vectors of
one kind are two vectors, with the same s.

- `counts`: c(a, b), the number of independent invariants of degree a in u and b in v, for
  a, b >= 1 and a + b <= 6, from the Molien series (1/|M|) sum over M of
  h_a(s_1 P(g)) h_b(s_2 P(g)), h_k the character of the symmetric power k.
- `polynomials`: for a + b <= DEGREE, a basis of those invariants: the reduced row echelon basis of
  the invariant polynomials of degree (a, b), in the monomials ordered by their exponents
  descending (u first), each scaled to coprime integer coordinates with a positive pivot.
"""
import json
import math
import re
from fractions import Fraction as F

from ..exact.cyclo import Cyc, csum
from ..bases.exact_fields import cyc_inverse
from . import point as PT

KINDS = ("polar_even", "axial_even", "polar_odd", "axial_odd")
# the pair of kinds of the field two_vectors
PAIR = ("polar_even", "axial_odd")
# The ten pairs of the four kinds, two vectors of one kind included, in the order of the kinds polar_even, polar_odd,
# axial_even, axial_odd (that of vector_series, section 35.2); the field vector_pairs holds those other than PAIR.
PAIR_ORDER = ("polar_even", "polar_odd", "axial_even", "axial_odd")
PAIRS = tuple((PAIR_ORDER[i], PAIR_ORDER[j]) for i in range(4) for j in range(i, 4))
OTHER_PAIRS = tuple(p for p in PAIRS if p != PAIR)
# The kinds of volume I, without time reversal, act as the two kinds even under it; its three pairs.
POINT_KINDS = {"polar": "polar_even", "axial": "axial_even"}
POINT_PAIRS = (("polar", "polar"), ("polar", "axial"), ("axial", "axial"))
COUNT_DEGREE = 6
DEGREE = 4


def signs(M, kind, g, t):
    """s of the element (g, t) of M (t = 1 for the antiunitary elements) on a vector of `kind`."""
    d = M.G.det[g]
    theta = -1 if t else 1
    return {"polar_even": 1, "axial_even": d, "polar_odd": theta, "axial_odd": theta * d}[kind]


def elements(M):
    """[(g, t)] of M: (g, 0) and (g, 1) for every g of a grey group; (g, t(g)) otherwise."""
    if M.grey:
        return [(g, t) for t in (0, 1) for g in range(M.G.n)]
    return [(g, 0 if g in M.inside else 1) for g in range(M.G.n)]


def generators(M):
    """A few elements of M that generate it: elements of G added in index order while they lie
    outside the subgroup generated so far, then (E, 1) for a grey group."""
    G = M.G
    gens, have = [], {G.e}
    for k in range(G.n):
        if k in have:
            continue
        gens.append(k)
        frontier = list(have)
        have = set(have)
        changed = True
        while changed:
            changed = False
            for x in list(have):
                for s in gens:
                    y = G.mt[x][s]
                    if y not in have:
                        have.add(y)
                        changed = True
        if len(have) == G.n:
            break
    out = [(g, 0 if (M.grey or g in M.inside) else 1) for g in gens]
    if M.grey:
        out.append((G.e, 1))
    return out


# ---------------------------------------------------------------- the Molien counts
def _power_trace(G, g, j):
    """tr P(g^j)."""
    x = G.e
    for _ in range(j):
        x = G.mt[x][g]
    return PT.trace(G.P[x])


def _h(G, g, s, k, cache):
    """h_k of s P(g): the character of the symmetric power k, by Newton's identities."""
    key = (g, s, k)
    if key in cache:
        return cache[key]
    if k == 0:
        return Cyc.one()
    tot = Cyc.zero()
    for j in range(1, k + 1):
        pj = cache.setdefault(("p", g, j), _power_trace(G, g, j)) * Cyc.rational(s ** j)
        tot = tot + pj * _h(G, g, s, k - j, cache)
    out = (tot * Cyc.rational(F(1, k))).minimal()
    cache[key] = out
    return out


def counts(M, pair):
    els = elements(M)
    cache = {}
    out = []
    for a in range(1, COUNT_DEGREE):
        for b in range(1, COUNT_DEGREE - a + 1):
            tot = csum([_h(M.G, g, signs(M, pair[0], g, t), a, cache)
                        * _h(M.G, g, signs(M, pair[1], g, t), b, cache) for g, t in els])
            c = (tot * Cyc.rational(F(1, len(els)))).minimal()
            if not c.is_rational() or c.as_fraction().denominator != 1:
                raise AssertionError("a count %r" % c)
            out.append({"a": a, "b": b, "count": int(c.as_fraction())})
    return out


# ---------------------------------------------------------------- the polynomials
def monomials(a, b):
    """The exponent tuples (u_x, u_y, u_z, v_x, v_y, v_z) of degree a in u and b in v, descending."""
    def parts(n):
        return [(i, j, n - i - j) for i in range(n, -1, -1) for j in range(n - i, -1, -1)]
    out = [p + q for p in parts(a) for q in parts(b)]
    return sorted(out, reverse=True)


def _image(mono, A1, A2):
    """The polynomial that the element (u -> u A1, v -> v A2) makes of the monomial: the product of
    the images of its variables, {exponents: coefficient}."""
    poly = {(0,) * 6: Cyc.one()}
    for var, e in enumerate(mono):
        if not e:
            continue
        A, off, j = (A1, 0, var) if var < 3 else (A2, 3, var - 3)
        form = {}
        for i in range(3):
            if not A[i][j].is_zero():
                ex = [0] * 6
                ex[off + i] = 1
                form[tuple(ex)] = A[i][j]
        for _ in range(e):
            new = {}
            for m1, c1 in poly.items():
                for m2, c2 in form.items():
                    m = tuple(x + y for x, y in zip(m1, m2))
                    new[m] = new.get(m, Cyc.zero()) + c1 * c2
            poly = {m: c for m, c in new.items() if not c.is_zero()}
    return poly


def _rref(rows, ncol):
    """The reduced row echelon form of the rows (lists of Cyc), and its pivot columns."""
    A = [list(r) for r in rows]
    piv, r = [], 0
    for col in range(ncol):
        p = next((i for i in range(r, len(A)) if not A[i][col].is_zero()), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = cyc_inverse(A[r][col].minimal())
        A[r] = [(x * iv).minimal() if not x.is_zero() else x for x in A[r]]
        for i in range(len(A)):
            if i != r and not A[i][col].is_zero():
                f = A[i][col]
                A[i] = [(x - f * y) if not y.is_zero() else x for x, y in zip(A[i], A[r])]
        piv.append(col)
        r += 1
        if r == len(A):
            break
    return A[:r], piv


def _scale(vec):
    """The vector times the positive rational that makes its power-basis coordinates coprime
    integers."""
    vec = [x.minimal() for x in vec]
    num, den = 0, 1
    for x in vec:
        for q in x.c:
            if q:
                num = math.gcd(num, abs(q.numerator))
                den = den * q.denominator // math.gcd(den, q.denominator)
    lam = Cyc.rational(F(den, num))
    return [(x * lam).minimal() for x in vec]


def invariant_basis(M, pair, a, b):
    """The reduced row echelon basis of the invariants of degree (a, b), scaled."""
    monos = monomials(a, b)
    col = {m: i for i, m in enumerate(monos)}
    rows = []
    for g, t in generators(M):
        P = M.G.P[g]
        A1 = PT.scal(Cyc.rational(signs(M, pair[0], g, t)), P)
        A2 = PT.scal(Cyc.rational(signs(M, pair[1], g, t)), P)
        images = [_image(m, A1, A2) for m in monos]
        for mp in monos:
            row = [im.get(mp, Cyc.zero()) for im in images]
            row[col[mp]] = row[col[mp]] - Cyc.one()
            if any(not x.is_zero() for x in row):
                rows.append(row)
    n = len(monos)
    R, piv = _rref(rows, n)
    free = [c for c in range(n) if c not in piv]
    null = []
    for f in free:
        v = [Cyc.zero()] * n
        v[f] = Cyc.one()
        for i, pc in enumerate(piv):
            v[pc] = -R[i][f]
        null.append(v)
    if not null:
        return []
    B, _ = _rref(null, n)
    out = []
    for v in B:
        v = _scale(v)
        out.append({key(monos[i]): v[i].to_json() for i in range(n) if not v[i].is_zero()})
    return out


def key(mono):
    return "%d,%d,%d;%d,%d,%d" % mono


def pair_block(M, pair, kinds=None):
    """The invariants in the two vectors of the kinds `pair`, with their counts and their polynomials, under the
    names `kinds` (by default the pair's)."""
    cs = counts(M, pair)
    polys = []
    for a in range(1, DEGREE):
        for b in range(1, DEGREE - a + 1):
            basis = invariant_basis(M, pair, a, b)
            want = next(c["count"] for c in cs if (c["a"], c["b"]) == (a, b))
            if len(basis) != want:
                raise AssertionError("%s: %d invariants of degree (%d, %d), Molien %d"
                                     % (pair, len(basis), a, b, want))
            polys.append({"a": a, "b": b, "basis": basis})
    return {"kinds": list(kinds or pair), "counts": cs, "polynomials": polys}


def block(M):
    """The field two_vectors: the pair PAIR, with its counts and its polynomials."""
    return pair_block(M, PAIR)


def vector_pairs(M):
    """The field vector_pairs: the pairs OTHER_PAIRS, in their order, each as two_vectors is."""
    return [pair_block(M, pair) for pair in OTHER_PAIRS]


# ---------------------------------------------------------------- the point groups (volume I)
class Elements:
    """The elements of a finite record of the point groups (its field elements) with their exact matrices, as a
    magnetic group reads its G here."""

    def __init__(self, elements):
        items = elements["items"]
        self.n = elements["count"]
        self.e = elements["identity_index"]
        self.mt = elements["multiplication_table"]
        self.det = [it["det"] for it in items]
        self.P = [PT.matrix(it["matrix"]) for it in items]


class PointAsMagnetic:
    """A point group as a magnetic group without antiunitary elements: every element is unitary, so it moves a vector
    of a kind even under time reversal by s P(g), s = 1 for a polar and det g for an axial vector."""
    grey = False

    def __init__(self, G):
        self.G = G
        self.inside = range(G.n)


def point_pairs(elements):
    """The field vector_pairs of a finite record of volume I (rotation/CONVENTIONS.md section 13.5): the pairs
    POINT_PAIRS of its field `elements`, each with the kinds polar and axial."""
    M = PointAsMagnetic(Elements(elements))
    return [pair_block(M, tuple(POINT_KINDS[k] for k in pair), pair) for pair in POINT_PAIRS]


# ---------------------------------------------------------------- pointers into volume I (P2)
# A value of the two-vector fields of a record of volume III equal to the value of a record of volume I that the record
# names is the pointer to it (magnetic/CONVENTIONS.md section 35.1; nothing stored twice, P2): the counts and the
# polynomials of a pair equal to those of a pair of such a record, both; otherwise its counts, its polynomials or an
# entry of them whose JSON has POINTER_LIMIT characters or more (the size from which P2 asks for a pointer).
POINTER_LIMIT = 400
NAMED = re.compile(r"^rotation/([A-Za-z0-9]+)#")


def _size(v):
    return len(json.dumps(v, sort_keys=True))


def named_point_groups(rec):
    """The records of volume I that a record of volume III names, in the order in which its two-vector fields choose
    one to point to: G, H, the images (in the order of group.images), then the others by name."""
    found = set()

    def walk(v):
        if isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, str):
            m = NAMED.match(v)
            if m:
                found.add(m.group(1))
    walk(rec)
    grp = rec["group"]
    first = [grp["G"], grp.get("H")] + [x.get("record") for x in grp.get("images", {}).values()]
    first = [NAMED.match(x).group(1) for x in first if isinstance(x, str) and NAMED.match(x)]
    first = list(dict.fromkeys(s for s in first if s in found))
    return first + sorted(found - set(first))


def point_to_volume_one(rec, read):
    """Point the fields two_vectors and vector_pairs of the record `rec` of volume III, in place, at the equal values of
    the records of volume I that it names (named_point_groups; `read(stem)` gives such a record).  A pair whose counts
    and polynomials are those of one pair of such a record points both to it; otherwise its counts, its polynomials,
    or else each entry of its polynomials, of POINTER_LIMIT characters or more points to the first equal value.  The
    pairs of a record are searched from the one of the even kinds of the same names (POINT_KINDS).  A value that is a
    pointer already stays as it is."""
    from . import pointer
    named = named_point_groups(rec)
    targets = [(stem, i, X) for stem in named
               for i, X in enumerate(read(stem).get("invariants", {}).get("vector_pairs") or [])]

    def candidates(kinds):
        even = tuple("polar" if k.startswith("polar") else "axial" for k in kinds)
        return sorted(targets, key=lambda t: (named.index(t[0]), tuple(t[2]["kinds"]) != even, t[1]))

    def at(stem, i, path):
        return pointer("rotation", stem, "/invariants/vector_pairs/%d%s" % (i, path))
    inv = rec["invariants"]
    for block in [inv["two_vectors"]] + list(inv["vector_pairs"]):
        cands = candidates(block["kinds"])
        counts, polys = block["counts"], block["polynomials"]
        if isinstance(counts, list) and isinstance(polys, list):
            whole = next(((s, i) for s, i, X in cands if X["counts"] == counts and X["polynomials"] == polys), None)
            if whole:
                block["counts"], block["polynomials"] = at(*whole, "/counts"), at(*whole, "/polynomials")
                continue
        if isinstance(counts, list) and _size(counts) >= POINTER_LIMIT:
            hit = next(((s, i) for s, i, X in cands if X["counts"] == counts), None)
            if hit:
                block["counts"] = at(*hit, "/counts")
        if not isinstance(polys, list):
            continue
        if _size(polys) >= POINTER_LIMIT:
            hit = next(((s, i) for s, i, X in cands if X["polynomials"] == polys), None)
            if hit:
                block["polynomials"] = at(*hit, "/polynomials")
                continue
        for j, entry in enumerate(polys):
            if isinstance(entry, dict) and _size(entry) >= POINTER_LIMIT:
                hit = next(((s, i) for s, i, X in cands if X["polynomials"][j] == entry), None)
                if hit:
                    polys[j] = at(*hit, "/polynomials/%d" % j)
    return rec


_VECTOR_PAIRS = {}


def point_group_pairs(stem):
    """The record of volume I named `stem` as point_to_volume_one reads it: its field invariants.vector_pairs alone,
    kept for the next record."""
    if stem not in _VECTOR_PAIRS:
        from .. import names, serialize
        rec = serialize.read_json(names.rotation_record_path(stem))
        _VECTOR_PAIRS[stem] = {"invariants": {"vector_pairs": rec["invariants"]["vector_pairs"]}}
    return _VECTOR_PAIRS[stem]


def resolved(block, follow):
    """A pair of the two-vector fields with its pointers followed (`follow(pointer)` gives the value one names): the
    pair's kinds, counts and polynomials as values."""
    def value(v):
        return follow(v) if isinstance(v, str) else v
    polys = value(block["polynomials"])
    return {"kinds": block["kinds"], "counts": value(block["counts"]),
            "polynomials": [value(e) for e in polys]}
