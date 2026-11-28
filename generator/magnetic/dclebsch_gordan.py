"""The products of the corepresentations of a magnetic double point group with a spinor factor and their Clebsch-Gordan
coefficients, the fields `fusion` and `clebsch_gordan` of a record of magnetic-double (magnetic-double/CONVENTIONS.md
section 46): volume III's convention, "inherit, then project" (magnetic/CONVENTIONS.md section 38), with volume II's blocks
to inherit from.

The corepresentations of 2M are volume III's corepresentations of M, on which E-bar acts as +1 (their constituents the
irreps of H lifted to 2H, their N volume III's), and the record's spinor corepresentations.  The products of two of M's
are volume III's (`vector_products`); this module makes every product D1 <= D2 with a spinor factor, in the order M's
corepresentations then the spinor ones: vector x spinor -> spinor, spinor x spinor -> M's.  The rule is that of
clebsch_gordan.py, whose functions it calls on the preimage 2H (dpoint.Dpoint): F = Hom_2H(L, V|2H) from the blocks of
2H's table in volume II (its clebsch_gordan holds every product with a spinor factor), the projection rule, the
inheritance of volume I's separations as volume II keeps them, the pointer of a copy that is a block of 2H's table times
1 or i.  The representative's U in case (c) is ((0, D(a^2)^T), (1, 0)) with a^2 = E-bar in a grey group and E-bar x_a^2
in magnetic type III (the law of section 40.2), so D(a^2) = -1 on a spinor corepresentation of a grey group."""
from fractions import Fraction as Fr

from ..exact.cyclo import Cyc
from . import clebsch_gordan as CGM
from . import pointer
from . import point as PT


class DRep(CGM.Rep):
    """A corepresentation of 2M in the stored form of clebsch_gordan.Rep: its constituents (irreps of 2H, vector or
    spinor), its dimension, N (cases a and b), U and its characters on the classes of 2H."""

    def __init__(self, M, entry, N=None):
        H = M.H
        L, case, _, partner = entry
        self.id, self.case, self.dL = L, case, H.dim(L)
        dL = self.dL
        DL = H.D(L)
        self.cons = [(L, DL, 0)]
        if case == "b":
            self.cons.append((L, DL, dL))
        elif case == "c":
            tw = [PT.conj(DL[M.conj[h]]) for h in range(H.n)]
            same = all(PT.equal(H.D(partner)[h], tw[h]) for h in range(H.n))
            self.cons.append((partner if same else None, tw, dL))
        self.d = dL * len(self.cons)
        Z, E1 = CGM.zeros(dL, dL), PT.identity(dL)
        if case in ("a", "b"):
            self.N = N
            self.U = N if case == "a" else CGM.blocks([[Z, N], [PT.scal(CGM.MINUS, N), Z]])
        else:
            self.N = None
            self.U = CGM.blocks([[Z, PT.transpose(DL[M.a2])], [E1, Z]])
        if not PT.equal(PT.mat_mul(self.U, CGM.dagger(self.U)), PT.identity(self.d)):
            raise AssertionError("%s: U is not unitary" % L)
        self.chi = M.class_characters(entry)


def vector_N(M, entry):
    """N of a corepresentation of M of the case (a) or (b), as volume III's record holds it: type III its stored E / sqrt(N);
    grey sqrt(d) times the (real) block irrep x irrep -> trivial of G's record that the record names."""
    L = entry[0]
    e = next(x for x in M.M3["corepresentations"] if x["irrep"] == L)
    if isinstance(e["N"], dict):
        E = PT.matrix(e["N"]["matrix"])
        n = PT.exact(e["N"]["N"]).as_fraction()
        return PT.scal(Cyc.rational(1 / CGM.rational_sqrt(n)), E)
    return CGM.grey_N(M.G.G, L)


def entry(R, kappa, sep, E, N, ptr, H, d2):
    """The record's coupling: a pointer into 2H's table of volume II with its phase, or N and partners."""
    if ptr is not None:
        pi, cp, phase = ptr
        return {"c": R.id, "kappa": kappa, "separation": sep, "phase": phase,
                "pointer": pointer("double", H.stem, "/clebsch_gordan/products/%d/couplings/%d" % (pi, cp["j"]))}
    partners = [{"mu": mu + 1,
                 "terms": [{"i": r // d2 + 1, "k": r % d2 + 1, "e": E[r][mu].to_json()}
                           for r in range(len(E)) if not E[r][mu].is_zero()]}
                for mu in range(R.d)]
    return {"c": R.id, "kappa": kappa, "separation": sep, "N": N.to_json(), "partners": partners}


def parent_twoJ(H, R1, R2, R, seps):
    """[parent_twoJ or None] for the copies of R in R1 x R2: the parent_twoJ of volume II's copies of the first irreps,
    by kappa, when the copies are volume II's inherited ones (the same separations in the same order, at least one with
    SU(2) parentage, double/CONVENTIONS.md section 24); None for every other copy."""
    out = [None] * len(seps)
    if len(seps) < 2:
        return out
    for p in H.rec["clebsch_gordan"]["products"]:
        if {p["a"], p["b"]} == {R1.id, R2.id} and (p["a"] == R1.id or p["b"] == R1.id):
            mine = [c for c in p["couplings"] if c["c"] == R.id]
            if [c["separation"] for c in mine] == list(seps) and any("parent_twoJ" in c for c in mine):
                return [c.get("parent_twoJ") for c in mine]
    return out


def tables(M, coreps, n_matrices, project=False):
    """(fusion, clebsch_gordan) of the record of 2M: every product D1 <= D2 of its corepresentations (M's, then the spinor
    ones) with a spinor factor.  n_matrices {L: N} holds the exact N of the spinor corepresentations of the cases (a), (b)."""
    H = M.H
    vector = M.vector_corepresentations()
    vreps = [DRep(M, e, vector_N(M, e) if e[1] in ("a", "b") else None) for e in vector]
    sreps = [DRep(M, e, n_matrices.get(e[0])) for e in coreps]
    reps = vreps + sreps
    spinor = {R.id for R in sreps}
    vol1 = CGM.volume_one(H)
    gens = CGM.generators(H)
    ids = [R.id for R in reps]
    fusion, table = [], []
    for i, R1 in enumerate(reps):
        for R2 in reps[i:]:
            if R1.id not in spinor and R2.id not in spinor:
                continue
            prod = CGM.Product(R1, R2, gens)
            terms = CGM.multiplicities(H, reps, R1, R2)
            fusion.append({"a": R1.id, "b": R2.id,
                           "terms": [{"corepresentation": R.id, "multiplicity": b} for R, b in terms]})
            rows, made = [], []
            for R, b in terms:
                found = CGM.couplings(H, vol1, prod, R, b, project)
                parents = parent_twoJ(H, R1, R2, R, [sep for sep, _, _, _ in found])
                for kappa, (sep, E, N, ptr) in enumerate(found, 1):
                    e = entry(R, kappa, sep, E, N, ptr, H, prod.d2)
                    if parents[kappa - 1] is not None:
                        e["parent_twoJ"] = parents[kappa - 1]
                    rows.append(e)
                    made.append((E, N))
            CGM.unitary(made, prod)
            table.append({"a": R1.id, "b": R2.id, "couplings": rows})
    return ({"corepresentations": ids, "products": fusion},
            {"kind": "table", "corepresentations": ids, "products": table})
