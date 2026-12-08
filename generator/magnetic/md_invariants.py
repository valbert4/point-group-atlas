"""The invariant polynomials of a preimage of magnetic type II or III (magnetic-double/CONVENTIONS.md section 45.4): the
field `invariants` beside the pointers to the invariants in two vectors.

- binary: the real form of volume II's ring of the binary forms of 2H that the antiunitary half fixes (md_binary): its
  generators as combinations of 2H's, chosen in each degree as the reduced row echelon basis over R of the fixed
  combinations (polyinv.fixed_combinations) at the scale of bw_scale; the relation, with real coefficients; the label
  of the real form; and the semi-invariants of the one-dimensional irreps of 2H by their case under the antiunitary
  half (a: the fixed generators of the module; b: the Kramers pairs (f, a f); c: the partner, the image of the module).
- molien: the Molien series of the spinor corepresentations: those of 2H's irreps and of the gray levels by pointer, a
  new series only for a level Lambda + Lambda (case b) or Lambda + Lambda^a (case c) that is not a level of 2H.
- higher: the real forms of volume II's rings of the spinor irreps of dimension 4 and 6, and of 2T's ring on D^(3/2)
  for the joined level 1G3/2 2G3/2, the series of which volume II stores (its generators of degree <= 12 computed here,
  with their primary invariants and completeness from generator/data/magnetic_invariants.json.gz).

The label of the real form (section 45.4): pointless when no antiunitary element squares to E (the only real point of
the quotient is the origin); otherwise non-split when the antiunitary half moves an irrep of the image of 2H on u, v
(an irrep of 2H trivial on the elements that act on u, v as the identity, of case (c)), and split when it moves none."""
import math
from fractions import Fraction as Fr

from .. import names, serialize
from ..exact.cyclo import Cyc
from . import pointer
from . import bw_scale as BSC
from . import lc_field as LF
from . import level_couplings as LC
from . import md_binary as MB
from . import polyinv as PI


def ptr(catalogue, stem, path=""):
    return pointer(catalogue, stem, path)


def to_cyc(x):
    return Cyc.from_json(x.to_json())


def scaled(keys, coeffs):
    """A combination at the scale of bw_scale (magnetic/CONVENTIONS.md section 32.4), without its partner index."""
    vec = BSC.scaled_vector(keys, [to_cyc(c) for c in coeffs], 0)
    vec.pop("mu", None)
    return vec


def vector_values(F, vec):
    """The coefficients of a scaled vector, as field elements in the order of its components."""
    fac = F.exact(vec["factor"]) if "factor" in vec else None
    out = []
    for c in vec["components"]:
        out.append(F.exact(c["e"]) if "e" in c else fac * Fr(c["q"][0], c["q"][1]))
    return out


def degree_blocks(gens):
    out = {}
    for k, (d, _) in enumerate(gens):
        out.setdefault(d, []).append(k)
    return out


# ---------------------------------------------------------------- the ring
def fixed_generators(F, gens, sigma):
    """[(degree, [(index, coefficient)], form)] of the generators fixed by sigma, degree by degree: the real fixed
    combinations of the generators `gens` [(degree, form)] of that degree (each degree's generators span a sigma-stable
    space: the complement of the products of lower degree, for a product for which sigma is antiunitary)."""
    out = []
    for d, idx in sorted(degree_blocks(gens).items()):
        basis = [gens[k][1] for k in idx]
        for c in PI.fixed_combinations(F, basis, sigma):
            vec = scaled([{"generator": idx[j] + 1} for j in range(len(idx)) if not c[j].is_zero()],
                         [c[j] for j in range(len(idx)) if not c[j].is_zero()])
            vals = vector_values(F, vec)
            form = {}
            for comp, v in zip(vec["components"], vals):
                form = PI.padd(F, form, gens[comp["generator"] - 1][1], v)
            if sigma(form) != form:
                raise AssertionError("a generator that sigma does not fix")
            out.append((d, vec, form))
    return out


def relation(F, fixed, degree):
    """The relation of degree `degree` among the fixed generators: the kernel of their products of that degree,
    one-dimensional, with real coefficients, at the scale of bw_scale."""
    from ..double.invariants import exponents
    degs = [d for d, _, _ in fixed]
    forms = [f for _, _, f in fixed]
    mons = exponents(degs, degree)
    prods = []
    for e in mons:
        p = {(0, 0): F.one}
        for f, a in zip(forms, e):
            for _ in range(a):
                p = PI.pmul(F, p, f)
        prods.append(p)
    keys = sorted({k for p in prods for k in p}, key=lambda k: -k[0])
    index = {k: i for i, k in enumerate(keys)}
    rows = [[p.get(k, F.zero) for p in prods] for k in keys]
    ker = PI.nullspace(F, rows, len(mons))
    if len(ker) != 1:
        raise AssertionError("%d relations in degree %d" % (len(ker), degree))
    v = ker[0]
    if any(not (x - x.conjugate()).is_zero() for x in v):
        raise AssertionError("a relation without real coefficients")
    terms = [(e, c) for e, c in zip(mons, v) if not c.is_zero()]
    vec = scaled([{"exponents": list(e)} for e, _ in terms], [c for _, c in terms])
    vals = vector_values(F, vec)
    return {"degree": degree, "terms": [{"exponents": c["exponents"], "value": x.to_json()}
                                        for c, x in zip(vec["components"], vals)]}


def real_form_label(rec, M3, H2):
    """pointless, non-split or split (the module docstring)."""
    if not any(c["power_map"] == "E" for c in rec["antiunitary_classes"]):
        return "pointless"
    items = H2["elements"]["items"]
    one = [[{"f": "q", "v": [1, 1]}, {"f": "q", "v": [0, 1]}], [{"f": "q", "v": [0, 1]}, {"f": "q", "v": [1, 1]}]]
    kernel_classes = {it["class_id"] for it in items if it["matrix"] == one}
    classes = [c["id"] for c in H2["character_table"]["classes"]]
    trivial_on_kernel = set()
    for ir in H2["character_table"]["irreps"]:
        chi = dict(zip(classes, ir["chi"]))
        if all(chi[c] == {"f": "q", "v": [ir["dim"], 1]} for c in kernel_classes):
            trivial_on_kernel.add(ir["id"])
    cases = {}
    for c in list(M3["corepresentations"]) + list(rec["corepresentations"]):
        cases[c["irrep"]] = c["case"]
        if c.get("partner"):
            cases[c["partner"]] = c["case"]
    moved = [i for i in trivial_on_kernel if cases.get(i) == "c"]
    return "non-split" if moved else "split"


# ---------------------------------------------------------------- the semi-invariants
def semi_invariant_entries(B, rec, M3):
    """The semi-invariants of the one-dimensional irreps of 2H that volume II lists, by their case under a."""
    F = B.F
    b = B.H2["invariants"]["binary"]
    cases, partners = {}, {}
    for c in list(M3["corepresentations"]) + list(rec["corepresentations"]):
        cases[c["irrep"]] = c["case"]
        if c.get("partner"):
            cases[c["partner"]] = "c"
            partners[c["irrep"]] = c["partner"]
            partners[c["partner"]] = c["irrep"]
    out = []
    for j, s in enumerate(b["semi_invariants"]):
        chi = s["irrep_id"]
        case = cases[chi]
        e = {"irrep": chi, "case": case, "module": ptr("double", B.Hstem, "/invariants/binary/semi_invariants/%d" % j)}
        gens = [(g["degree"], MB.binary_poly(F, g["poly"], g["degree"])) for g in s["generators"]]
        if case == "c":
            e["partner"] = partners[chi]
        elif case == "a":
            e["generators"] = [dict({"degree": d}, **vec) for d, vec, _ in fixed_generators(F, gens, B.sigma)]
        else:
            pairs = []
            for d, idx in sorted(degree_blocks(gens).items()):
                basis = [gens[k][1] for k in idx]
                for first in PI.quaternionic_pairs(F, basis, B.sigma):
                    vec = scaled([{"generator": idx[t] + 1} for t in range(len(idx)) if not first[t].is_zero()],
                                 [first[t] for t in range(len(idx)) if not first[t].is_zero()])
                    pairs.append(dict({"degree": d}, **vec))
            e["pairs"] = pairs
        out.append(e)
    return out


# ---------------------------------------------------------------- Molien series of the spinor corepresentations
class _Group:
    """The record of 2H as the group that double.invariants.Rep reads."""

    def __init__(self, rec):
        E_ = rec["elements"]
        self.mt = E_["multiplication_table"]
        self.order = len(self.mt)
        self.identity = E_["identity_index"]
        self.elem_order = [it["order"] for it in E_["items"]]
        self.class_of = [it["class_id"] for it in E_["items"]]


def character(rec, iid):
    classes = [c["id"] for c in rec["character_table"]["classes"]]
    ir = LC.irrep_entry(rec, iid)
    chi = dict(zip(classes, [Cyc.from_json(v) for v in ir["chi"]]))
    return [chi[c] for c in [it["class_id"] for it in rec["elements"]["items"]]], ir["dim"]


def partner_character(rec, H2, iid, conj_map):
    """The character of Lambda^a on the elements of the record of 2H: conj(chi(a h a^-1)), conj_map[h] the index of
    a h a^-1 in 2H's record."""
    chi, d = character(H2, iid)
    return [chi[conj_map[h]].conjugate() for h in range(len(chi))], d


def molien_block(rec, M3, H2, grey, Hstem, Gstem):
    if grey:
        return ptr("double", Gstem, "/invariants/molien")
    from ..double import invariants as DI
    G = _Group(H2)
    levels2 = H2["invariants"]["molien"]["levels"]
    out = []
    for c in rec["corepresentations"]:
        if c["case"] == "a":
            continue
        lam = c["irrep"]
        members = [lam, lam] if c["case"] == "b" else [lam, c["partner"]]
        hit = [j for j, lv in enumerate(levels2) if sorted(lv["members"]) == sorted(members)]
        e = {"corepresentation": lam, "case": c["case"], "members": members}
        chi1, d = character(H2, members[0])
        chi2, _ = character(H2, members[1])
        e["dim"] = 2 * d
        if hit:
            e["hilbert_series"] = ptr("double", Hstem, "/invariants/molien/levels/%d/hilbert_series" % hit[0])
        else:
            total = [(x + y).minimal() for x, y in zip(chi1, chi2)]
            den, num = DI.molien(DI.Rep(G, total, 2 * d))
            e["hilbert_series"] = {"numerator": num, "denominator": den}
        out.append(e)
    return {"irreps": ptr("double", Hstem, "/invariants/molien/irreps"), "levels": out}


# ---------------------------------------------------------------- the record's field
def finite_invariants(rec, stem):
    """invariants.binary, invariants.molien and invariants.higher of the finite preimage `rec` being built."""
    g = rec["group"]
    B = MB.Binary(rec)
    F = B.F
    M3 = B.M3
    b = B.H2["invariants"]["binary"]
    gens = [(x["degree"], MB.binary_poly(F, x["poly"], x["degree"])) for x in b["generators"]]
    for d, f in gens:
        if not B.is_invariant(f):
            raise AssertionError("%s: a generator of 2H's ring is not invariant" % stem)
    out = {}
    binary = {"ring": ptr("double", B.Hstem, "/invariants/binary")}
    if b.get("relation") is None:
        raise NotImplementedError("%s: a finite ring without a relation" % stem)
    fixed = fixed_generators(F, gens, B.sigma)
    binary["generators"] = [dict({"degree": d}, **vec) for d, vec, _ in fixed]
    binary["relation"] = relation(F, fixed, b["relation"]["degree"])
    binary["real_form"] = real_form_label(rec, M3, B.H2)
    binary["semi_invariants"] = semi_invariant_entries(B, rec, M3)
    out["binary"] = binary
    out["molien"] = molien_block(rec, M3, B.H2, B.grey, B.Hstem, B.Gstem)
    from . import md_higher
    higher = md_higher.higher_block(rec, stem, B)
    if higher:
        out["higher"] = higher
    return out


# ---------------------------------------------------------------- continuous preimages
def continuous_invariants(rec, stem):
    """invariants.binary and invariants.molien of a continuous preimage (section 45.4): volume II's ring of 2H, one
    generator (uv, (uv)^2) or none (SU(2)), with the generator fixed by the representative, no relation; the Molien
    series of the families by pointer, a level of two families of case (b) or (c) by pointer to volume II's level of the
    same families."""
    from ..double import continuous as DCONT
    g = rec["group"]
    grey = g["magnetic_type"] == "II"
    Gstem = LC.split(g["G"])[1]
    Hstem = Gstem if grey else LC.split(g["H"])[1]
    H2 = LC._read("double", Hstem)
    b = H2["invariants"]["binary"]
    F = LF.Field(8)
    if grey:
        U = [[F.one, F.zero], [F.zero, F.one]]
    else:
        frame = LC.resolve(rec["frame"]) if isinstance(rec["frame"], str) else rec["frame"]
        if any(F.exact(x) != (F.one if i == j else F.zero) for i, row in enumerate(frame["matrix"])
               for j, x in enumerate(row)):
            raise NotImplementedError("%s: a continuous record whose frame is not the identity" % stem)
        rep = rec["representative"]
        Uc, _ = DCONT.element(rep["component"], Fr(*rep["turn"]))
        U = [[F.from_cyc(x) for x in row] for row in Uc]
    X = MB.ket_operator(F, U)
    T = MB.theta_operator(F)
    sigma = lambda p: T(X(p))
    gens = [(x["degree"], MB.binary_poly(F, x["poly"], x["degree"])) for x in b["generators"]]
    binary = {"ring": ptr("double", Hstem, "/invariants/binary")}
    binary["generators"] = [dict({"degree": d}, **vec) for d, vec, _ in fixed_generators(F, gens, sigma)]
    out = {"binary": binary}
    if grey:
        out["molien"] = ptr("double", Gstem, "/invariants/molien")
        return out
    m2 = H2["invariants"]["molien"]
    levels = []
    for c in rec["corepresentations"]:
        if c["case"] == "a":
            continue
        members = [c["family"], c["family"] if c["case"] == "b" else c["partner"]]
        hit = [j for j, lv in enumerate(m2.get("levels", [])) if sorted(lv["members"]) == sorted(members)]
        if not hit:
            raise NotImplementedError("%s: a level of two families that volume II does not hold" % stem)
        levels.append({"corepresentation": c["family"], "case": c["case"], "members": members,
                       "hilbert_series": ptr("double", Hstem, "/invariants/molien/levels/%d/hilbert_series" % hit[0])})
    key = "instances" if "instances" in m2 else "families"
    out["molien"] = {key: ptr("double", Hstem, "/invariants/molien/" + key), "levels": levels}
    return out
