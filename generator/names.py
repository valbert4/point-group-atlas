"""The 98 group names, the axial family and parameter N of a name, and the path of every file the
generator reads or writes.

The name of a group is its Schoenflies symbol with every "_" and every parenthesis removed:

    axial (N = 1..12)   C<N>, C<N>h, C<N>v, D<N>, D<N>h, D<N>d, S<2N>
    exceptional         T, Th, Td, O, Oh, I, Ih
    continuous          Cinf, Cinfh, Cinfv, Dinf, Dinfh (Cinfh is also written S_inf), SO3, O3

Paths are relative to the folder of the catalogue, rotation/ in the repository root (the folder
that contains generator/), as the records write them; the references and the generator's tables
are relative to the root (repository_path).  The functions below return them joined to their
folder.

The Double catalogue (double/) names the preimage of a point group G 2<G> (SU2 and Pinminus3 for
SO(3) and O(3)) and a section over G <G>, the second class over S_2n (n odd) <G>b
(double/CONVENTIONS.md section 20.2).  The Magnetic catalogue (magnetic/) names a group G(H) of
magnetic type III <G>-<H>, H its unitary subgroup, of index 2 in G, and the group G1' of magnetic
type II <G>-1p; a group of magnetic type I is the record of the point group G
(magnetic/CONVENTIONS.md section 30.2).  The Magnetic double catalogue (magnetic-double/) names the
preimage of a magnetic group 2 followed by its magnetic name (2C3v-C3, 2C3v-1p), and a section over
a group of magnetic type III its magnetic name, the second class with b appended (magnetic-double/CONVENTIONS.md
section 40.3).
"""
import os
import re

# ---------------------------------------------------------------- group names
FAMILIES = ("Cn", "S2n", "Cnh", "Cnv", "Dn", "Dnh", "Dnd")
N_MAX = 12
EXCEPTIONAL = ("T", "Th", "Td", "O", "Oh", "I", "Ih")
CONTINUOUS = ("Cinf", "Cinfh", "Cinfv", "Dinf", "Dinfh", "SO3", "O3")
# The rotation group and the orthogonal group: one irrep family per parity, of dimension 2J + 1.
SPHERICAL = ("SO3", "O3")

_TEMPLATE = {"Cn": "C%d", "Cnh": "C%dh", "Cnv": "C%dv", "Dn": "D%d", "Dnh": "D%dh", "Dnd": "D%dd"}
_FAMILY = {("C", ""): "Cn", ("C", "h"): "Cnh", ("C", "v"): "Cnv", ("D", ""): "Dn",
           ("D", "h"): "Dnh", ("D", "d"): "Dnd", ("S", ""): "S2n"}
_AXIAL_NAME = re.compile(r"([CDS])([1-9][0-9]*)([hvd]?)\Z")


def name_of(family, N):
    """The name of the axial group of `family` with parameter N: C<N>, ..., D<N>d, and S<2N> for
    the family S2n."""
    if family == "S2n":
        return "S%d" % (2 * N)
    return _TEMPLATE[family] % N


AXIAL = tuple(name_of(f, N) for f in FAMILIES for N in range(1, N_MAX + 1))
FINITE = AXIAL + EXCEPTIONAL
NAMES = FINITE + CONTINUOUS
_KIND = dict([(g, "axial") for g in AXIAL] + [(g, "exceptional") for g in EXCEPTIONAL]
             + [(g, "continuous") for g in CONTINUOUS])


def kind_of(name):
    """"axial", "exceptional" or "continuous" for one of the 98 names."""
    return _KIND[name]


def family_of(name):
    """(family, N) of an axial name, e.g. "C3v" -> ("Cnv", 3), "S4" -> ("S2n", 2); None for a
    name of no axial family."""
    m = _AXIAL_NAME.match(name)
    if not m:
        return None
    letter, digits, suffix = m.groups()
    family = _FAMILY.get((letter, suffix))
    if family is None:
        return None
    k = int(digits)
    if family == "S2n":
        return (family, k // 2) if k % 2 == 0 else None
    return family, k


# The Schoenflies symbols that the rule of schoenflies_of does not give.
SCHOENFLIES = {"SO3": "SO(3)", "O3": "O(3)"}


def schoenflies_of(name):
    """The Schoenflies symbol: the name with "_" after its first letter ("C3v" -> "C_3v",
    "Dinfh" -> "D_infh"); T, O, I have no subscript; SO3 and O3 are "SO(3)" and "O(3)"."""
    if name in SCHOENFLIES:
        return SCHOENFLIES[name]
    return name if len(name) == 1 else name[0] + "_" + name[1:]


def display_schoenflies(name):
    """The Schoenflies symbol with the names C_s for C_1v and C_i for S_2 (the form used for
    subgroup classes in product forms and lattices)."""
    return {"C1v": "C_s", "S2": "C_i"}.get(name) or schoenflies_of(name)


def display_symbol(stem):
    """The symbol of a group of Magnetic by its record's name, or of a point group by its own, with
    the names of display_schoenflies for G and H: "C1v-C1" is "C_s(C_1)", "S2-1p" is "C_i1'"."""
    group, _, half = stem.partition("-")
    symbol = display_schoenflies(group)
    if not half:
        return symbol
    return symbol + "1'" if half == "1p" else "%s(%s)" % (symbol, display_schoenflies(half))


# ---------------------------------------------------------------- symmetry-adapted bases
J_MAX = 60
J_ENUMERATED = 10              # the bases files J <= 10 are in the repository
BASES_GROUPS = ("T", "Th", "Td", "O", "Oh", "I", "Ih")
STORE_GROUPS = ("T", "O", "I")
DERIVED_FROM = {"Th": "T", "Oh": "O", "Td": "O", "Ih": "I"}

# ---------------------------------------------------------------- format tags
RECORD_TAG = "point-group-atlas/group/1"
CONTINUOUS_RECORD_TAG = "point-group-atlas/group-continuous/1"
POINT_GROUP_LATTICE_TAG = "point-group-atlas/point-group-lattice/1"
BASES_TAG = "point-group-atlas/symmetry-adapted-basis/1"
INDEX_TAG = "point-group-atlas/index/1"
DOUBLE_RECORD_TAG = "point-group-atlas/double/group/1"
DOUBLE_SECTION_TAG = "point-group-atlas/double/section/1"
DOUBLE_CONTINUOUS_TAG = "point-group-atlas/double/group-continuous/1"
DOUBLE_LATTICE_TAG = "point-group-atlas/double/lattice/1"
DOUBLE_BASES_TAG = "point-group-atlas/double/symmetry-adapted-basis/1"
MAGNETIC_RECORD_TAG = "point-group-atlas/magnetic/group/1"
MAGNETIC_CONTINUOUS_TAG = "point-group-atlas/magnetic/group-continuous/1"
MAGNETIC_DOUBLE_RECORD_TAG = "point-group-atlas/magnetic-double/group/1"
MAGNETIC_DOUBLE_SECTION_TAG = "point-group-atlas/magnetic-double/section/1"
MAGNETIC_DOUBLE_CONTINUOUS_TAG = "point-group-atlas/magnetic-double/group-continuous/1"
MAGNETIC_DOUBLE_GROUPS_TAG = "point-group-atlas/magnetic-double/groups/1"
MAGNETIC_GROUPS_TAG = "point-group-atlas/magnetic/groups/1"
# data/pdf/numbers.json, the numbers that the PDFs print (formats/pdf.py)
NUMBERS_TAG = "point-group-atlas/pdf-numbers/1"
DOUBLE_NUMBERS_TAG = "point-group-atlas/double/pdf-numbers/1"
MAGNETIC_NUMBERS_TAG = "point-group-atlas/magnetic/pdf-numbers/1"
MAGNETIC_DOUBLE_NUMBERS_TAG = "point-group-atlas/magnetic-double/pdf-numbers/1"

# ---------------------------------------------------------------- paths
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The catalogues, each in the folder of its name at the root, in the order of their volumes, and
# the one whose folder path() resolves against, the one the stages build (build.py, --catalogue).
CATALOGUES = ("rotation", "double", "magnetic", "magnetic-double")
CATALOGUE = "rotation"
# The magnetic catalogues, whose records name the values of the records of the point groups and
# the double point groups by pointers and hold no bases files of their own.
MAGNETIC = ("magnetic", "magnetic-double")
# The name of a record in the literal channels (GAP, Wolfram, SymPy) of each catalogue.
LITERAL = {"rotation": "o3t", "double": "o3d", "magnetic": "o3m", "magnetic-double": "o3md"}


def symbol_of(rec):
    """The symbol of a record: Rotation's schoenflies, a Double record's symbol."""
    return rec["group"].get("schoenflies") or rec["group"]["symbol"]

RECORDS_DIR = "data/json"
GAP_DIR = "data/gap"
WOLFRAM_DIR = "data/wolfram"
SYMPY_DIR = "data/sympy"
LATEX_DIR = "data/latex"
PDF_DIR = "data/pdf"
BASES_DIR = "data/symmetry_adapted_bases"
LEVELS_DIR = "data/subduction_unitary"
SCHEMA_DIR = "schema"
INDEX = "index.json"
IDENTIFICATION_TABLE = "generator/data/identification.json"
SMALLGROUP_IDS_TABLE = "generator/data/smallgroup_ids.json"
DOUBLE_IDENTIFICATION_TABLE = "generator/data/double_identification.json"
MAGNETIC_IDENTIFICATION_TABLE = "generator/data/magnetic_identification.json"
MAGNETIC_DOUBLE_IDENTIFICATION_TABLE = "generator/data/magnetic_double_identification.json"
ABSTRACT_TYPES_TABLE = "generator/data/abstract_types.json"
IRREP_SYMBOLS_TABLE = "generator/data/irrep_symbols.json"
MULTIPLIER_AUTOMORPHISMS_TABLE = "generator/data/multiplier_automorphisms.json"


def use_catalogue(catalogue):
    """Resolve path() against the folder of `catalogue`, one of CATALOGUES."""
    global CATALOGUE
    CATALOGUE = catalogue


def path(rel):
    """The path of `rel` ("/"-separated), relative to the catalogue's folder."""
    return os.path.join(ROOT, CATALOGUE, *rel.split("/"))


def catalogue_path(catalogue, rel):
    """The path of `rel` ("/"-separated), relative to the folder of `catalogue`."""
    return os.path.join(ROOT, catalogue, *rel.split("/"))


def rotation_record_path(name):
    """rotation/data/json/<name>.json, the record a Double record covers or points into."""
    return catalogue_path("rotation", "%s/%s.json" % (RECORDS_DIR, name))


def repository_path(rel):
    """The path of `rel` ("/"-separated), relative to the repository root."""
    return os.path.join(ROOT, *rel.split("/"))


def relative(p):
    """The repository-relative form ("/"-separated) of a path."""
    return os.path.relpath(p, ROOT).replace(os.sep, "/")


def record_path(name):
    return path("%s/%s.json" % (RECORDS_DIR, name))


def gap_path(name):
    return path("%s/%s.g" % (GAP_DIR, name))


def wolfram_path(name):
    return path("%s/%s.wl" % (WOLFRAM_DIR, name))


def sympy_path(name):
    return path("%s/%s.py" % (SYMPY_DIR, name))


def latex_path(name):
    return path("%s/%s.tex" % (LATEX_DIR, name))


def pdf_path(name):
    return path("%s/%s.pdf" % (PDF_DIR, name))


def point_groups_lattice_path():
    """data/point_groups.json, the lattice of the point-group classes in O(3)."""
    return path("data/point_groups.json")


def bases_location(name):
    """The folder of a group's bases files as the records name it (relative, final "/"):
    data/symmetry_adapted_bases/<G>/."""
    return "%s/%s/" % (BASES_DIR, name)


def bases_path(name, J):
    return path("%s/%s/J%03d.json.gz" % (BASES_DIR, name, J))


def double_bases_path(stem, twoJ):
    """data/symmetry_adapted_bases/<2G>/2J<JJJ>.json.gz of the Double catalogue (2J odd)."""
    return catalogue_path("double", "%s/%s/2J%03d.json.gz" % (BASES_DIR, stem, twoJ))


def schema_path(domain):
    """schema/group.schema.json ("finite") or schema/group-continuous.schema.json ("continuous")."""
    return path("%s/%s.schema.json" % (SCHEMA_DIR, {"finite": "group",
                                                     "continuous": "group-continuous"}[domain]))


def missing_store_files():
    """The repository-relative paths of the bases files that the records read and that do not
    exist: data/symmetry_adapted_bases/{T,O,I}/J000.json.gz ... J010.json.gz, or in the
    catalogue double those of its seven exceptional preimages, 2J = 1, 3, ..., 21; none in a
    magnetic catalogue."""
    if CATALOGUE in MAGNETIC:
        return []
    if CATALOGUE == "double":
        return [relative(double_bases_path(s, t)) for s in DOUBLE_EXCEPTIONAL
                for t in range(1, DOUBLE_TWOJ_FILES + 1, 2) if not os.path.exists(
                    double_bases_path(s, t))]
    return [relative(p) for g in STORE_GROUPS for J in range(J_ENUMERATED + 1)
            for p in [bases_path(g, J)] if not os.path.exists(p)]


# ---------------------------------------------------------------- the Double catalogue
# The point groups over which Pin-(3) has a section: C_n and S_2n, n odd (section 27).
SECTION_GROUPS = (tuple(name_of("Cn", k) for k in range(1, N_MAX + 1, 2))
                  + tuple(name_of("S2n", k) for k in range(1, N_MAX + 1, 2)))
DOUBLE_SPHERICAL = {"SO3": "SU2", "O3": "Pinminus3"}


def preimage_stem(G):
    """The stem of the preimage of the point group G: 2<G>; SU2 and Pinminus3 for SO3 and O3."""
    return DOUBLE_SPHERICAL.get(G, "2" + G)


def section_stems(G):
    """The stems of the sections over G: [G], and [G, Gb] over S_2n (n odd); [] when none."""
    if G not in SECTION_GROUPS:
        return []
    return [G, G + "b"] if G.startswith("S") else [G]


DOUBLE_SECTIONS = tuple(s for G in SECTION_GROUPS for s in section_stems(G))
DOUBLE_FINITE = tuple(preimage_stem(G) for G in FINITE) + DOUBLE_SECTIONS
DOUBLE_AXIAL = tuple(preimage_stem(G) for G in AXIAL) + DOUBLE_SECTIONS
DOUBLE_EXCEPTIONAL = tuple(preimage_stem(G) for G in EXCEPTIONAL)
DOUBLE_CONTINUOUS = tuple(preimage_stem(G) for G in CONTINUOUS)
DOUBLE_NAMES = DOUBLE_FINITE + DOUBLE_CONTINUOUS
# The records the records stage builds: the whole catalogue.
DOUBLE_BUILT = DOUBLE_NAMES
DOUBLE_EXCEPTIONAL = ("2T", "2Th", "2Td", "2O", "2Oh", "2I", "2Ih")
# The order in which volume II's volume, its file on the site and the maps of the site list its records: the preimages
# family by family, the exceptional preimages, the continuous preimages, then the sections; the catalogue's order
# (DOUBLE_NAMES, index.json) is another.
DOUBLE_LISTED = tuple(preimage_stem(G) for G in FINITE) + DOUBLE_CONTINUOUS + DOUBLE_SECTIONS
DOUBLE_TWOJ_FILES = 21         # the Double's bases files in the tree: 2J = 1, 3, ..., 21
DOUBLE_TWOJ_MAX = 121          # and in the release: 2J = 23, 25, ..., 121


# ---------------------------------------------------------------- the magnetic catalogues
# The record that names the O(3)-conjugacy class of each N = 1 group whose class is another's
# (rotation/CONVENTIONS.md section 15.2).
CLASS_RECORD = {"C1h": "C1v", "D1": "C2", "D1d": "C2h", "D1h": "C2v"}


# The records of the closed subgroups of index 2 of each continuous point group, in the order that
# halves() has for the finite groups of its series.
CONTINUOUS_HALVES = {"Cinfh": ("Cinf",), "Cinfv": ("Cinf",), "Dinf": ("Cinf",),
                     "Dinfh": ("Dinf", "Cinfh", "Cinfv"), "O3": ("SO3",)}


def halves(G):
    """The records of the (closed) subgroups of index 2 of a point group G, one for each
    O(3)-conjugacy class, by the first node of the class in the lattice of a finite G."""
    if G in CONTINUOUS:
        return CONTINUOUS_HALVES.get(G, ())
    if G in EXCEPTIONAL:
        return {"Th": ("T",), "Td": ("T",), "O": ("T",), "Oh": ("O", "Th", "Td"),
                "Ih": ("I",)}.get(G, ())
    family, N = family_of(G)
    out = [name_of(f, N) for f in {"Cn": (), "S2n": ("Cn",), "Cnh": ("Cn",), "Cnv": ("Cn",),
                                   "Dn": ("Cn",), "Dnh": ("Dn", "Cnh", "Cnv"),
                                   "Dnd": ("Dn", "S2n", "Cnv")}[family]]
    if N % 2 == 0:
        # the subgroups about half of the axis, k = N/2: two classes in C_Nh and D_Nh, which the
        # lattice has in the order C_kh, S_N and D_kh, D_kd for k even and in the other for k odd
        k = N // 2
        out += {"Cn": ["C%d" % k], "Cnv": ["C%dv" % k], "Dn": ["D%d" % k],
                "Cnh": ["C%dh" % k, "S%d" % N][::-1 if k % 2 else 1],
                "Dnh": ["D%dh" % k, "D%dd" % k][::-1 if k % 2 else 1]}.get(family, [])
    return tuple(dict.fromkeys(CLASS_RECORD.get(h, h) for h in out))


# The records of Magnetic and of Magnetic double, in the order of each catalogue: for each G of
# NAMES, G1' then each G(H) in the order of halves.  Magnetic holds the 256 records of the finite
# groups, 91 of magnetic type II and 165 of magnetic type III, and the 14 of the continuous groups,
# 7 of each.
MAGNETIC_FINITE = tuple(G + "-" + h for G in FINITE for h in ("1p",) + halves(G))
MAGNETIC_CONTINUOUS = tuple(G + "-" + h for G in CONTINUOUS for h in ("1p",) + halves(G))
MAGNETIC_NAMES = MAGNETIC_FINITE + MAGNETIC_CONTINUOUS
# Magnetic double: the preimage 2<M> of each finite record M of Magnetic, and one section record for each class of the
# sections over the groups of magnetic type III with H = C_n or S_2n, n odd (magnetic-double/CONVENTIONS.md section 47),
# named by its magnetic name, the second class over S_2n with b appended; a setting of its own (C1h, D1, D1d) has its own
# records, as in Magnetic.  Each preimage is followed by its sections, in the catalogue's order.


def magnetic_double_sections(m):
    """The section records over the record m of Magnetic (magnetic-double/CONVENTIONS.md section 47): [m] over a group
    G(C_n) with n odd whose G holds no inversion, [m, mb] over a group G(S_2n) with n odd (the inversion of S_2n lifted to
    (i, 0) or to (i, 1)); none over a group of magnetic type II or any other group.  A setting of its own (C1h, D1, D1d
    beside C1v, C2, C2h) has its own records, as Magnetic gives it its own record."""
    g, _, h = m.partition("-")
    if h == "1p" or g in CONTINUOUS or h not in SECTION_GROUPS:
        return []
    if h.startswith("S"):
        return [m, m + "b"]
    return [] if has_inversion(g) else [m]


def has_inversion(g):
    """Whether the finite point group g holds the inversion: S_2N with N odd, C_Nh and D_Nh with N even, D_Nd with N odd,
    T_h, O_h and I_h."""
    if g in EXCEPTIONAL:
        return g in ("Th", "Oh", "Ih")
    family, N = family_of(g)
    return (family in ("S2n", "Dnd") and N % 2 == 1) or (family in ("Cnh", "Dnh") and N % 2 == 0)


MAGNETIC_DOUBLE_FINITE = tuple(x for m in MAGNETIC_FINITE for x in ["2" + m] + magnetic_double_sections(m))
# the preimages of the 14 continuous groups of Magnetic (magnetic-double/CONVENTIONS.md section 49), after the finite
# records, as Magnetic has its continuous groups after its finite ones
MAGNETIC_DOUBLE_CONTINUOUS = tuple("2" + m for m in MAGNETIC_CONTINUOUS)
MAGNETIC_DOUBLE_NAMES = MAGNETIC_DOUBLE_FINITE + MAGNETIC_DOUBLE_CONTINUOUS
MAGNETIC_DOUBLE_PREIMAGES = tuple(x for x in MAGNETIC_DOUBLE_NAMES if x.startswith("2"))
# The 39 section records in the order of their images in volume III, the first class before its b.  The volume, its file
# on the site and the maps of the site list the records of volume IV as they list those of volume II (DOUBLE_LISTED):
# the preimages family by family, the exceptional preimages, the continuous preimages, then the sections as a block of
# their own (MAGNETIC_DOUBLE_LISTED); the catalogue's order (MAGNETIC_DOUBLE_NAMES, index.json) is another.
MAGNETIC_DOUBLE_SECTIONS = tuple(x for m in MAGNETIC_FINITE for x in magnetic_double_sections(m))
MAGNETIC_DOUBLE_LISTED = (tuple(x for x in MAGNETIC_DOUBLE_FINITE if x.startswith("2")) + MAGNETIC_DOUBLE_CONTINUOUS
                          + MAGNETIC_DOUBLE_SECTIONS)
# The symbols of the preimages of the three spherical groups of Magnetic, by the symbol of the group: they are written
# as volume II writes the preimages SU(2) and Pin^-(3) of SO(3) and O(3) (magnetic-double/CONVENTIONS.md section 40.3),
# and the preimage of O(3)1' is the parent Pin^-(3)1'.  The symbol with the prefix 2 (2O(3)1') is their alternative
# name.
MAGNETIC_DOUBLE_SPHERICAL = {"SO(3)1'": "SU(2)1'", "O(3)1'": "Pin^-(3)1'", "O(3)(SO(3))": "Pin^-(3)(SU(2))"}


def magnetic_double_symbol(symbol):
    """The symbol of the preimage in Pin^-(3)1' of the group of Magnetic whose symbol is `symbol` (section 40.3): the
    prefix 2 and that symbol (C_3v(C_3) -> 2C_3v(C_3), O_h1' -> 2O_h1'), and for SO(3)1', O(3)1' and O(3)(SO(3)) the
    names of MAGNETIC_DOUBLE_SPHERICAL, SU(2)1', Pin^-(3)1' and Pin^-(3)(SU(2))."""
    return MAGNETIC_DOUBLE_SPHERICAL.get(symbol, "2" + symbol)


def catalogue_names(catalogue=None):
    """The names of the records of a catalogue (by default the one being built), in its order."""
    return {"rotation": NAMES, "double": DOUBLE_NAMES, "magnetic": MAGNETIC_NAMES,
            "magnetic-double": MAGNETIC_DOUBLE_NAMES}[catalogue or CATALOGUE]
