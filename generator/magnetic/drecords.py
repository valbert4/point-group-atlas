"""The records stage of the catalogue magnetic-double/: the records of names.MAGNETIC_DOUBLE_NAMES
(magnetic-double/CONVENTIONS.md sections 40 to 47) in data/json/, then data/magnetic_double_groups.json.

A record 2<M> of a finite preimage stores what no record of volumes I to III holds: its symbols, magnetic type, the node of
2H in 2G, its abstract type and identifier where they are not 2G's, its normalizer and centralizer, the representative a,
the case, indicator, partner and N of each spinor corepresentation, the merged classes, constituents and characters of the
corepresentation table, the derived values of the antiunitary classes under the law of section 40.2, the signs of 2G's
classes (magnetic type III), the decompositions of the symmetrized powers and of the products with a spinor factor, their
Clebsch-Gordan coefficients where they are not volume II's blocks times 1 or i, the multiplicities in D^(J,p) of
Pin^-(3)1' for half-integer J <= TWOJ_MAX/2, the splitting table of the spinor corepresentations of 2G1', the operators
inside each spinor level of dimension 2 or more (magnetic type III) and its subgroup lattice.  It names every other value by a pointer: volume III's record M that it covers, 2G and 2H of volume II, the
spinor irreps of 2H, M's corepresentations (those on which E-bar acts as +1), M's products, the grey N (2G's block).

A section record over a group M of magnetic type III stores its lift bits, the least of its class, and its identification,
and points to M and to its preimage 2M (section 47).  It names by pointers the values of M that its document prints (the
signs, the representative and the frame, the orbifolds, the corepresentations and their table, the invariants), and its
lattice by M's and, for each node of M's, the node of 2M's lattice that holds its subgroup over that node."""
import itertools
import os

from .. import names, serialize
from ..exact.cyclo import Cyc
from . import pointer
from . import clebsch_gordan as CGM
from . import dclebsch_gordan as DCG
from . import dcoreps as DC
from . import dlattice as DL
from . import dpoint as DP
from . import point as PT

# The multiplicities of the spinor corepresentations in D^(J,p) that the records hold (section 44), 2J <= TWOJ_MAX.
TWOJ_MAX = 13
_IDS = {}


def _null(reason):
    return {"reason": reason, "value": None}


_OLDER = {}


def _resolved(value):
    """A value of a record, or the value that a pointer of it names."""
    if isinstance(value, str) and "#/" in value:
        cat, rest = value.split("/", 1)
        stem, path = rest.split("#", 1)
        node = serialize.read_json(names.catalogue_path(cat, "%s/%s.json" % (names.RECORDS_DIR, stem)))
        for tok in [x for x in path.split("/") if x]:
            node = node[int(tok)] if isinstance(node, list) else node[tok]
        return node
    return value


def older_abstract_types():
    """{GAP identifier: abstract_type} of the finite records of volumes I to III, read once from their records (one string
    for each identifier there, or this raises)."""
    if not _OLDER:
        found = {}
        for cat in ("rotation", "double", "magnetic"):
            folder = names.catalogue_path(cat, names.RECORDS_DIR)
            for f in sorted(os.listdir(folder)):
                g = serialize.read_json(os.path.join(folder, f)).get("group", {})
                gid, at = _resolved(g.get("gap_smallgroup_id")), _resolved(g.get("abstract_type"))
                if isinstance(gid, list) and isinstance(at, str):
                    found.setdefault(tuple(gid), set()).add(at)
        two = {k: v for k, v in found.items() if len(v) > 1}
        if two:
            raise AssertionError("volumes I to III write these identifiers two ways: %s" % two)
        _OLDER.update({k: v.pop() for k, v in found.items()})
    return _OLDER


def abstract_type_of(stem):
    """The abstract_type of the finite preimage `stem` (section 40.5): the string of volumes I to III where they hold a
    group of its identifier; otherwise GAP's description (generator/data/magnetic_double_identification.json) of the
    first preimage of that identifier in the order of the catalogue, so that every record of one identifier has one
    string."""
    from ..double.records import o3_notation
    gid = tuple(_IDS[stem]["gap_smallgroup_id"])
    older = older_abstract_types()
    if gid in older:
        return older[gid]
    first = next(s for s in names.catalogue_names() if s in _IDS and tuple(_IDS[s]["gap_smallgroup_id"]) == gid)
    return o3_notation(_IDS[first]["structure_description"])


def identification(stem, M):
    """abstract_type and gap_smallgroup_id of 2M (GAP, generator/data/magnetic_double_identification.json, computed once
    from the law of section 40.2; abstract_type_of), each equal to 2G's a pointer to it."""
    if not _IDS:
        _IDS.update(serialize.read_json(names.repository_path(names.MAGNETIC_DOUBLE_IDENTIFICATION_TABLE)))
    ident = _IDS[stem]
    order = M.G.n * (2 if M.grey else 1)
    if ident["gap_smallgroup_id"][0] != order:
        raise ValueError("%s: GAP's identifier %s is not of the order %d" % (stem, ident["gap_smallgroup_id"], order))
    out = {"abstract_type": abstract_type_of(stem),
           "gap_smallgroup_id": list(ident["gap_smallgroup_id"])}
    G2 = M.G.group
    for k in ("abstract_type", "gap_smallgroup_id"):
        if out[k] == G2[k]:
            out[k] = pointer("double", M.G.stem, "/group/" + k)
    return out


def normalizer_centralizer(M):
    """The normalizer of 2M in Pin^-(3)1', the preimage of M's (volume III), of the same index; its centralizer, the
    group C(2G)1' (Theta and E-bar are central, so an element commutes with 2M when its part in Pin^-(3) commutes with
    2G), of index [N(M) : C(M)] [N(2G) : C(2G)] / [N(G) : C(G)] in the normalizer."""
    n3, c3 = M.M3["group"]["normalizer"], M.M3["group"]["centralizer"]
    c2 = M.G.group["centralizer"]
    c1 = M.G.G.group["centralizer"]
    idx = [c3["normalizer_index"], c2["normalizer_index"], c1["normalizer_index"]]
    if all(isinstance(x, int) for x in idx):
        q = idx[0] * idx[1]
        if q % idx[2]:
            raise AssertionError("%s: the index of the centralizer is not a whole number" % M.m)
        ni = q // idx[2]
    else:
        ni = _null("continuous-group")
    return ({"index": n3["index"], "symbol": "2" + n3["symbol"]},
            {"normalizer_index": ni, "symbol": preimage_name(c2["symbol"]) + "1'"})


def preimage_name(symbol):
    """The symbol of a group of volume II as this catalogue names it: the parent Pin^-(3) is 2O(3), the preimage of O(3),
    as in the normalizers (section 40.5); every other symbol unchanged."""
    return "2O(3)" if symbol == "Pin^-(3)" else symbol


def characters(M, merged, rows):
    """The character of each spinor corepresentation on each merged class of 2H (section 43)."""
    from ..exact.cyclo import csum
    return [[csum([M.H.chi_class(L)[col[0]] for L in row]).to_json() for col in merged] for row in rows]


def subduction_corepresentations(M, coreps):
    """The multiplicity of each spinor corepresentation in D^(J,p) of Pin^-(3)1' restricted to 2M, 2J = 1, 3, ...,
    TWOJ_MAX, at both parities: the multiplicity of its first irrep in 2H's subduction from Pin^-(3) (volume II), half of it
    in case (b) (section 44)."""
    sp = M.H.rec["subduction_parent"]["parities"]
    out = {"twoJ_max": TWOJ_MAX}
    for par in ("g", "u"):
        table = sp[par]["table"]
        rows = []
        for k in range((TWOJ_MAX + 1) // 2):
            row = table[k]
            entry = {}
            for L, case, _, partner in coreps:
                m = row.get(L, 0)
                if case == "c" and row.get(partner, 0) != m:
                    raise AssertionError("%s: a decomposition not invariant under the antiunitary half" % M.m)
                if case == "b":
                    if m % 2:
                        raise AssertionError("%s: an odd multiplicity of a case (b) irrep" % M.m)
                    m //= 2
                entry[L] = m
            rows.append(entry)
        out[par] = rows
    return out


def record(stem):
    if stem in names.MAGNETIC_DOUBLE_CONTINUOUS:
        # a continuous preimage (section 49)
        from . import dcontinuous
        return dcontinuous.record(stem)
    m = stem[1:]
    M = DC.MagneticDouble(m)
    g3 = M.M3["group"]
    grp = {"symbol": "2" + g3["symbol"], "hermann_mauguin": "^d" + g3["hermann_mauguin"],
           "magnetic_type": g3["magnetic_type"], "cover_of": pointer("magnetic", m),
           "G": pointer("double", M.G.stem)}
    if not M.grey:
        grp.update({"H": pointer("double", M.H.stem), "node": M.node})
    grp.update(identification(stem, M))
    grp["normalizer"], grp["centralizer"] = normalizer_centralizer(M)
    doc = {"schema": names.MAGNETIC_DOUBLE_RECORD_TAG, "group": grp,
           "unitary_irreps": pointer("double", M.H.stem, "/character_table/irreps"),
           "vector_corepresentations": pointer("magnetic", m, "/corepresentations"),
           "vector_products": pointer("magnetic", m, "/fusion")}
    if not M.grey:
        doc["representative"] = M.a
        doc["frame"] = pointer("magnetic", m, "/frame")
        # the frame transport of section 40.4, element by element: entry k is the index in 2G of 2H's element k
        doc["monomorphism"] = {"map": list(M.phi)}
    coreps = M.corepresentations()
    entries, n_matrices = [], {}
    for L, case, iota, partner in coreps:
        e = {"irrep": L, "case": case}
        if not M.grey:
            e["indicator"] = iota
        if case == "c":
            e["partner"] = partner
        elif M.grey:
            path, N = M.grey_N(L)
            e["N"] = pointer("double", M.G.stem, path)
            n_matrices[L] = N
        else:
            E, Nn = M.intertwiner(L)
            e["N"] = {"matrix": PT.as_json(E), "N": Nn.to_json()}
            n_matrices[L] = PT.scal(Cyc.rational(1 / CGM.rational_sqrt(Nn.as_fraction())), E)
        entries.append(e)
    doc["corepresentations"] = entries
    merged = M.merged_classes()
    rows = [M.constituents(x) for x in coreps]
    doc["corepresentation_table"] = {"classes": merged, "rows": rows, "characters": characters(M, merged, rows)}
    doc["antiunitary_classes"] = M.antiunitary_classes()
    if not M.grey:
        doc["signs"] = M.signs()
        doc["splitting"] = M.splitting(coreps)
        doc["level_operators"] = M.level_operators(coreps)
    doc["symmetrized_powers"] = M.symmetrized_powers(coreps, M.vector_corepresentations())
    doc["fusion"], doc["clebsch_gordan"] = DCG.tables(M, coreps, n_matrices)
    doc["subduction_corepresentations"] = subduction_corepresentations(M, coreps)
    doc["subgroup_lattice"] = DL.subgroup_lattice(M)
    return doc


# ---------------------------------------------------------------- the sections (section 47)
def solve_sections(M):
    """[bit vector over the elements of G] of every section over the type III group M: the bits b(g) with
    b_g + b_h + c(g, h) + t_g t_h = b_gh over GF(2), c read from 2G's table (the element (g, b) has the index 2k + b)."""
    G = M.G
    n = G.n // 2
    t = [M.t(2 * k) for k in range(n)]
    piv = {}
    for g, h in itertools.product(range(n), repeat=2):
        prod = G.mt[2 * g][2 * h]
        v = (1 << g) ^ (1 << h) ^ (1 << (prod // 2))
        rhs = (prod % 2) ^ (t[g] & t[h])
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
    free = [i for i in range(n) if i not in piv]
    out = []
    for bits in itertools.product((0, 1), repeat=len(free)):
        b = sum(x << i for x, i in zip(bits, free))
        for k, (v, rhs) in sorted(piv.items()):
            b |= (rhs ^ (bin(v & b).count("1") % 2)) << k
        vec = tuple((b >> i) & 1 for i in range(n))
        S = {2 * i + vec[i] for i in range(n)}
        if any(M.mul(x, y) not in S for x in S for y in S):
            raise AssertionError("%s: a section that is not closed" % M.m)
        out.append(vec)
    return out


def half_turn_conjugations(M):
    """The permutations of 2G's elements by conjugation with the lifts of the half turns about x and z, as SU(2) matrices
    [[0, -i], [-i, 0]] and diag(-i, i), that carry 2G to itself and keep the labels t (section 47)."""
    G = M.G
    i = Cyc.zeta(4)
    mats = [PT.transpose(PT.matrix(it["matrix"])) for it in G.items]
    keys = {}
    for x, u in enumerate(mats):
        keys[(PT.key(u), G.items[x]["parity"])] = x
    out = []
    for q in ([[Cyc.zero(), -i], [-i, Cyc.zero()]], [[-i, Cyc.zero()], [Cyc.zero(), i]]):
        qd = PT.transpose(PT.conj(q))
        perm = []
        for x, u in enumerate(mats):
            y = keys.get((PT.key(PT.mat_mul(PT.mat_mul(q, u), qd)), G.items[x]["parity"]))
            if y is None:
                break
            perm.append(y)
        if len(perm) == G.n and all(M.t(x) == M.t(perm[x]) for x in range(G.n)):
            out.append(perm)
    return out


def section_classes(M):
    """[least bit vector of each class] of the sections over M, the classes the orbits under half_turn_conjugations: one
    class over a group with H = C_n, and two with H = S_2n, told apart by the lift of the inversion, which is central;
    the class with the inversion's bit 0 first."""
    sols = solve_sections(M)
    if not sols:
        return []
    perms = half_turn_conjugations(M)
    remaining, classes = set(sols), []
    while remaining:
        orbit = {min(remaining)}
        size = -1
        while len(orbit) != size:
            size = len(orbit)
            for v in list(orbit):
                S = {2 * k + v[k] for k in range(len(v))}
                for p in perms:
                    T = sorted(p[x] for x in S)
                    orbit.add(tuple(x % 2 for x in T))
        if not orbit <= set(sols):
            raise AssertionError("%s: a conjugate of a section is no section" % M.m)
        remaining -= orbit
        classes.append(min(orbit))
    h = M.M3["group"]["H"].split("#")[0].split("/")[1]
    if len(classes) != (2 if h.startswith("S") else 1):
        raise AssertionError("%s: %d classes of sections over H = %s" % (M.m, len(classes), h))
    ki = next((k for k in range(M.G.G.n) if DL._is_inversion(M.G.G, k)), None)
    if len(classes) == 2 and (ki is None or classes[0][ki] == classes[1][ki]):
        raise AssertionError("%s: the two classes of sections have one lift of the inversion" % M.m)
    return sorted(classes, key=lambda v: (v[ki] if ki is not None else 0, v))


def section_normalizer_centralizer(M, bits):
    """The normalizer and the centralizer of the section of lift bits `bits` over M in Pin^-(3)1' (section 47), in the form
    of volume II's section records: {symbol, index} and {symbol, normalizer_index}.  Conjugation by (y, s) carries (x, t)
    to (y x y^-1, t), so both hold Theta and E-bar: the normalizer is N'1', N' the elements of Pin^-(3) whose conjugation
    keeps the set of pairs (label, t), and the centralizer is that of 2G with Theta, since the labels and their products
    with E-bar fill 2G.  N' is found among the lifts of the normalizer N(G) of G in O(3) that volume I's record of G names
    (classification._lift_set, as volume II finds the normalizer of its sections).  Where N(G) is D_infh, G is axial: the
    lifts of the rotations about the axis and of the inversion commute with every label, and the lift of a perpendicular
    half turn carries the label x of an antiunitary element to x^-1, while the section holds E-bar x^-1, so N' is the
    preimage of C_infh."""
    import re
    from ..double import classification as CL
    from ..double import double_group as DG
    G1 = M.G.G
    gstem = M.M3["group"]["G"].split("#")[0].split("/")[1]
    N0 = CL.o3_name(G1.group["normalizer"]["schoenflies"])
    C0 = CL.o3_name(G1.group["centralizer"]["schoenflies"])
    P = DG.PinGroup(gstem)
    if P.mt != M.G.mt:
        raise AssertionError("%s: volume II's table is not the lifts' table" % M.m)
    labels = [2 * k + b for k, b in enumerate(bits)]
    S = [((P.det[x], P.su2(x)), M.t(x)) for x in labels]
    keys = {(CL._key(e), t) for e, t in S}
    if N0 in names.FINITE or re.fullmatch(r"D\d+h", N0):
        cand = CL._lift_set(N0)
        if not {CL._key(e) for e, _ in S} <= {CL._key(x) for x in cand}:
            raise AssertionError("%s: the section does not lie in the lifts of %s" % (M.m, N0))
        norm = [x for x in cand if {(CL._key(CL._conj(x, e)), t) for e, t in S} == keys]
        n_name, n_size = CL._image_name(norm)
        index = 4 * n_size // len(labels)
        whole = M.M3["group"]["normalizer"]["index"]
        if 4 * n_size * 2 != whole * 2 * len(labels):
            raise AssertionError("%s: the section's normalizer is not of index 2 in the preimage's" % M.m)
    elif N0 in ("Dinfh", "Cinfh"):
        n_name, n_size, index = "Cinfh", None, _null("continuous-group")
    else:
        raise NotImplementedError("%s: the normalizer of a section in %s" % (M.m, N0))
    if C0 in names.FINITE:
        elems = [(P.det[x], P.su2(x)) for x in range(P.order)]
        cent = [x for x in CL._lift_set(C0) if all(CL._commutes(x, y) == 1 for y in elems)]
        c_name, c_size = CL._image_name(cent)
    else:
        c_name, c_size = ("Cinfh" if C0 == "Dinfh" else C0), None
    if CL.preimage_symbol(c_name) != M.G.group["centralizer"]["symbol"]:
        raise AssertionError("%s: the centralizer %s is not 2G's" % (M.m, c_name))
    if n_size is not None and c_size is not None:
        if n_size % c_size:
            raise AssertionError("%s: [N : C] is not a whole number" % M.m)
        nidx = n_size // c_size
    elif n_size is None and c_size is None and n_name == c_name:
        nidx = 1
    else:
        raise NotImplementedError("%s: [%s : %s]" % (M.m, n_name, c_name))
    return ({"index": index, "symbol": CL.preimage_symbol(n_name) + "1'"},
            {"normalizer_index": nidx, "symbol": CL.preimage_symbol(c_name) + "1'"})


# The fields of the record of M that a section record names by a pointer (section 47): the signs of the classes of G, the
# antiunitary representative and the frame, the orbifolds, the corepresentations and their table, the invariants.
SECTION_POINTERS = ("signs", "representative", "frame", "orbifold", "corepresentations", "corepresentation_table",
                    "invariants")


def section_lattice(M, bits):
    """The subgroup lattice of the section of lift bits `bits` (section 47): the pointer to M's lattice, and for each node
    of it the pointer to the node of the preimage's lattice (section 48) that holds the section's subgroup over it."""
    return {"lattice": pointer("magnetic", M.m, "/subgroup_lattice"),
            "nodes": [pointer("magnetic-double", "2" + M.m, "/subgroup_lattice/nodes/%d" % j)
                      for j in DL.section_nodes(M, bits)]}


def section_record(sname):
    m = sname[:-1] if sname.endswith("b") else sname
    M = DC.MagneticDouble(m)
    classes = section_classes(M)
    k = 1 if sname.endswith("b") else 0
    g3 = M.M3["group"]
    suffix = "b" if k else ""
    normalizer, centralizer = section_normalizer_centralizer(M, classes[k])
    rec = {"schema": names.MAGNETIC_DOUBLE_SECTION_TAG,
           "group": {"symbol": g3["symbol"] + suffix, "hermann_mauguin": g3["hermann_mauguin"] + suffix,
                     "magnetic_type": "III", "image": pointer("magnetic", m),
                     "section_of": pointer(names.CATALOGUE if names.CATALOGUE == "magnetic-double" else
                                           "magnetic-double", "2" + m),
                     "normalizer": normalizer, "centralizer": centralizer},
           "elements": {"count": len(classes[k]), "lift_bits": list(classes[k])}}
    for key in SECTION_POINTERS:
        if key not in M.M3:
            raise AssertionError("%s: the record of %s has no %s" % (sname, m, key))
        rec[key] = pointer("magnetic", m, "/" + key)
    rec["subgroup_lattice"] = section_lattice(M, classes[k])
    return rec


def run(args):
    """Write the records of the catalogue, then data/magnetic_double_groups.json."""
    from . import dgroups_file
    stems = names.catalogue_names()
    os.makedirs(names.path(names.RECORDS_DIR), exist_ok=True)
    for stem in stems:
        rec = record(stem) if stem in names.MAGNETIC_DOUBLE_PREIMAGES else section_record(stem)
        serialize.write_json(names.record_path(stem), rec)
        print("wrote", names.relative(names.record_path(stem)), flush=True)
    dgroups_file.write()
    print("wrote", names.relative(names.path(dgroups_file.PATH)))
    return 0
