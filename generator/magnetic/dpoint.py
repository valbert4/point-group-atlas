"""A finite preimage 2G of the double point groups as the catalogue magnetic-double reads it (double/CONVENTIONS.md
sections 21 to 24, 28): the elements (g, b) of index 2k + b with the multiplication table, E-bar and the canonical lifts,
the classes, the irreps of the preimage (the vector irreps of G, lifted to 2G, then the spinor irreps of the record, as
the preimage orders them), their characters and matrices, the subgroup lattice with its embeddings, and the couplings of
the record's clebsch_gordan (every product with a spinor factor).  Records are read once and kept."""
from .. import names, serialize
from . import point as PT

_CACHE = {}


class Dpoint:
    """The record double/data/json/<stem>.json of a finite preimage, with exact matrices.  `irreps` lists the vector
    irreps (those of the covered point group G, of volume I, with chi(g, b) = chi(g)) and then the spinor irreps; an
    irrep entry has id, dim, chi (by class of 2G), frobenius_schur, conjugate_of, label, display and spinor."""

    def __init__(self, stem):
        self.stem = stem
        self.rec = rec = serialize.read_json(names.catalogue_path("double", "%s/%s.json" % (names.RECORDS_DIR, stem)))
        if rec["schema"] != names.DOUBLE_RECORD_TAG:
            raise ValueError("%s is not a finite preimage" % stem)
        self.group = rec["group"]
        el = rec["elements"]
        self.items = el["items"]
        self.n = el["count"]
        self.e = el["identity_index"]
        self.z = el["ebar_index"]
        self.mt = el["multiplication_table"]
        self.inv = [it["inverse"] for it in self.items]
        self.base = [it["base"] for it in self.items]
        self.bar = [it["bar"] for it in self.items]
        self.G = PT.point(self.group["cover_of"].split("#")[0].split("/")[1])
        ct = rec["character_table"]
        self.classes = [c["id"] for c in ct["classes"]]
        self.class_info = {c["id"]: c for c in ct["classes"]}
        self.class_of = [it["class_id"] for it in self.items]
        self.spinor = ct["irreps"]
        self.vector = []
        for ir in self.G.irreps:
            chi = self.G.chi_class(ir["id"])
            self.vector.append(dict(ir, spinor=False, chi=[chi[self.class_info[c]["base_class"]].to_json()
                                                            for c in self.classes]))
        self.irreps = self.vector + self.spinor
        self.irrep = {ir["id"]: ir for ir in self.irreps}
        self.ids = [ir["id"] for ir in self.irreps]
        self.spinor_ids = [ir["id"] for ir in self.spinor]
        self._chi = {}
        self._D = {}
        lat = rec["subgroup_lattice"]
        self.nodes = {nd["id"]: nd for nd in lat["nodes"]}
        self.node_order = [nd["id"] for nd in lat["nodes"]]
        self.emb = {x["id"]: x for x in rec["subduction_embeddings"]["embeddings"]}
        self.trivial = rec["fusion"]["identity"]

    # ---------------------------------------------------------------- characters and matrices
    def chi_class(self, irrep_id):
        """{class id of 2G: exact character}."""
        if irrep_id not in self._chi:
            ir = self.irrep[irrep_id]
            self._chi[irrep_id] = {c: PT.exact(v) for c, v in zip(self.classes, ir["chi"])}
        return self._chi[irrep_id]

    def chi(self, irrep_id, k):
        return self.chi_class(irrep_id)[self.class_of[k]]

    def D(self, irrep_id):
        """The stored matrices of the irrep by element of 2G (row-vector form, double C 23.3): a spinor irrep's of the
        record, a vector irrep's those of G at the covered element."""
        if irrep_id not in self._D:
            ir = self.irrep[irrep_id]
            if ir["spinor"]:
                self._D[irrep_id] = [PT.matrix(M) for M in ir["matrices"]["by_element"]]
            else:
                DG = self.G.D(irrep_id)
                self._D[irrep_id] = [DG[self.base[x]] for x in range(self.n)]
        return self._D[irrep_id]

    def dim(self, irrep_id):
        return self.irrep[irrep_id]["dim"]

    def is_spinor(self, irrep_id):
        return self.irrep[irrep_id]["spinor"]

    # ---------------------------------------------------------------- the lattice
    def node_map(self, nid):
        """The monomorphism of the node's embedding: the preimage's element index -> 2G's."""
        return [int(x) for x in self.emb[nid]["monomorphism"]["map"]]

    def node_over(self, elements):
        """The node of the subgroup lattice whose representative has these elements (a set of indices of 2G)."""
        want = sorted(elements)
        found = [nid for nid in self.node_order if sorted(self.emb[nid]["elements"]) == want]
        if len(found) != 1:
            raise AssertionError("%s: %d nodes with the representative %s" % (self.stem, len(found), want[:6]))
        return found[0]

    def self_coupling(self, irrep_id):
        """The JSON pointer path of the coupling irrep x irrep -> trivial of the record (a spinor irrep) and the coupling."""
        for pk, p in enumerate(self.rec["clebsch_gordan"]["products"]):
            if p["a"] == p["b"] == irrep_id:
                for ck, c in enumerate(p["couplings"]):
                    if c["c"] == self.trivial:
                        return "/clebsch_gordan/products/%d/couplings/%d" % (pk, ck), c
        raise AssertionError("%s: no coupling %s x %s -> %s" % (self.stem, irrep_id, irrep_id, self.trivial))


def point(stem):
    if stem not in _CACHE:
        _CACHE[stem] = Dpoint(stem)
    return _CACHE[stem]
