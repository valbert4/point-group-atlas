r"""A record of the Magnetic catalogue as a LaTeX document: magnetic/data/latex/<M>.tex.

A magnetic point group M of magnetic type II or III is the record of its unitary half H and of the
point group G of its elements (magnetic/CONVENTIONS.md, sections 30 to 35), both records of the
point groups that its pointers name.  Its document has the parts of a document of the point groups,
each section about H or G as M reads it, and leaves the data that the records of G and H hold to
their documents, which it links (scope Q7): The group (Names and structure, and for magnetic type
III Symmetry operations, the elements of G with their signs), Representations (the irreps of H
with the corepresentations they form, the corepresentation table in place of the character table,
the matrices N, the symmetrized powers of the corepresentations, their products and their
Clebsch-Gordan coefficients), Subgroups (Subgroup lattice, the
classes of subgroups with their magnetic types, and Descent of symmetry, the splitting table from
G1'), Angular momentum (Subduction from O(3)1', the multiplicities of the corepresentations
for J <= J_SHOWN), and Tensors (the properties odd under time reversal, the multipoles, the
invariants of the four images and the counts and bases of the invariants in a polar and an axial
vector).

A value of a document is a field of the record, or a value of a record that the record points to,
which the document takes unchanged.  What follows from such values by a rule (the characters of the
corepresentations, their symmetrized powers, the signs of the classes of G, the multiplicities in
D^(J,p), the cases of a grey group) is a field of the record too, which the sections read.  A
section that computes such a value again does so only to refuse a record that holds another.

Doc is the catalogue's profile of latex.Document: the record as the shared sections read it
(View: H's irreps under the key character_table, the record's own fields under theirs), the groups
M, G and H by their symbols, and what the shared sections take from this catalogue's records.  The
sections that the point groups' documents also have are the shared functions of their part, which
add this catalogue's tables where the record holds them: the irreps gain the corepresentations by
their constituents (representations.section_irreps), the character table becomes the
corepresentation table (section_character_table), and Descent of symmetry the splitting table
(subgroups.section_subduction).  This module writes the sections of this catalogue alone.  A
citation of the conventions names the one set of files numbered as one: sections 0 to 19 link to
Rotation's file, 30 and up to this catalogue's (link_conventions).
"""
import re
from collections import Counter

from .. import names
from . import latex as L
from . import representations as R
from .double_latex import follow, record_of, target
from .subgroups import type_rank
from .typeset import (CONSTANTS, ROTATION_PDF, SNAKE_MIN_ROWS, SNAKE_OFF, TEXT_WIDTH, abstract_type, fill_width,
                      label_width, labels_width, listed, mathify, multiple, rotation_linked, row_end, snake_mark)

# The parent, the group O(3)1' of the record O3-1p (CONVENTIONS.md section 30.1), and its text in
# the outline of a PDF.
PARENT, PARENT_TEXT = r"\grp{O(3)1'}", r"O(3)1\unichar{8242}"
# The group {E, Theta} in the name G x Z_2^T of a group G1' in condensed-matter physics, which the
# field alternative_names gives (CONVENTIONS.md section 30.2), and the label of its source in
# REFERENCES.md (the key abstract.SOURCE of references.bib).
TIME_REVERSAL, CONDENSED = r"\grp{Z_{2}^{T}}", "CGLW13"
# The conventions of Rotation, relative to magnetic/data/pdf/.
ROTATION_CONVENTIONS = "../../../rotation/CONVENTIONS.pdf"
# The multiplicities of the corepresentations in D^(J,p) are those of the record, J <= J_SHOWN
# (scope Q7); the record of H holds the irreps of H for every J by its period.
J_SHOWN = 6
# The kinds of vector of the four images (CONVENTIONS.md section 31.2), in the order of the record.
IMAGES = (("polar_even", "polar", "even"), ("axial_even", "axial", "even"),
          ("polar_odd", "polar", "odd"), ("axial_odd", "axial", "odd"))
# Where a function moves with the points (rotation CONVENTIONS.md section 4.3), the corepresentation on the same kets
# is the complex conjugate of the one written (CONVENTIONS.md section 32.2): the sentence of the legend of the
# corepresentation matrices of every document of this catalogue.
COMPLEX_CONJUGATE = (r"Where a function moves with the points (CONVENTIONS.pdf, section 4.3), the "
                     r"corepresentation on the same kets is the complex conjugate of $\mathcal{D}$: a unitary "
                     r"element $h$ acts by $D^{\Lambda}(h)^{\dagger}$, and $N^{*}$ replaces $N$.")
# The kinds of multipole (CONVENTIONS.md section 35.1), in the order of the record.
MULTIPOLES = (("electric", "electric"), ("electric-toroidal", "electric toroidal"),
              ("magnetic-toroidal", "magnetic toroidal"), ("magnetic", "magnetic"))


# ---------------------------------------------------------------- symbols
def halves_of(s):
    """(G, H) of a symbol G(H), by its last pair of parentheses, or None for any other symbol: the
    parentheses of SO(3) and O(3) hold a digit."""
    if not s.endswith(")"):
        return None
    depth = 0
    for k in range(len(s) - 1, -1, -1):
        depth += (s[k] == ")") - (s[k] == "(")
        if depth == 0:
            return (s[:k], s[k + 1:-1]) if k and s[k + 1].isalpha() else None
    return None


def msym(s):
    r"""A symbol of the catalogue in math mode: C_3v(C_3) -> \grp{C_{3v}}(\grp{C_{3}}),
    O_h1' -> \grp{O_{h}1'}, C_infh1' -> \grp{C_{\infty h}1'}; the parent Pin^-(3) of volume II as
    volume II sets it, Pin^-(3)1' -> \grp{Pin^{-}(3)1'} and Pin^-(3)(SU(2)) ->
    \grp{Pin^{-}(3)}(\grp{SU(2)}) (the symbols of volume IV)."""
    s = str(s)
    if s.endswith("1'"):
        return one_group(s[:-2])[:-1] + "1'}"
    pair = halves_of(s)
    if pair:
        return r"%s(%s)" % (one_group(pair[0]), one_group(pair[1]))
    return one_group(s)


def one_group(s):
    r"""A group symbol without its 1' or its subgroup in math mode (latex.grp), Pin^-(3) as
    \grp{Pin^{-}(3)}."""
    return r"\grp{Pin^{-}(3)}" if s == "Pin^-(3)" else L.grp(s)


def stem_of(s):
    """The record name of a symbol of the catalogue: C_3v(C_3) -> C3v-C3, D_6h1' -> D6h-1p,
    C_i1' -> S2-1p, O(3)(SO(3)) -> O3-SO3."""
    def one(x):
        return {"C_i": "S2", "C_s": "C1v"}.get(x) or re.sub(r"[_()]", "", x)
    s = str(s)
    if s.endswith("1'"):
        return one(s[:-2]) + "-1p"
    pair = halves_of(s)
    return "%s-%s" % (one(pair[0]), one(pair[1])) if pair else one(s)


def mlinked(s):
    """A symbol of the catalogue in math mode, linked to the document of its record when this
    catalogue holds it."""
    stem, tex = stem_of(s), "$%s$" % msym(s)
    return r"\href{%s.pdf}{%s}" % (stem, tex) if stem in names.MAGNETIC_NAMES else tex


def shown(s):
    """A symbol of a record as the subgroup lattice writes it, with the names of volume I's
    lattices: C_1v(C_1) -> C_s(C_1), S_2 -> C_i."""
    return names.display_symbol(stem_of(s))


def class_linked(stem):
    """A point group by the name of its class in volume I's lattices (C_s for C1v), linked to its
    document there."""
    return r"\href{%s}{$%s$}" % (ROTATION_PDF % stem, L.grp(names.display_symbol(stem)))


def hm_magnetic(v, stem, grey):
    r"""A magnetic Hermann--Mauguin symbol as a formula, with the bars of the symbol of the record `stem` of G in
    volume I (group.hermann_mauguin, group.hm_barred) and the suffix 1' of magnetic type II apart: m-3m' ->
    \hmname{m\bar{3}m'}, -11' -> \hmname{\bar{1}1'}, -42'm' -> \hmname{\bar{4}2'm'}."""
    from .group import hermann_mauguin, hm_barred
    s, suffix = str(v), ""
    if grey:
        if not s.endswith("1'"):
            raise ValueError("the symbol %s of a group of magnetic type II does not end in 1'" % s)
        s, suffix = s[:-2], "1'"
    return r"$\hmname{%s%s}$" % (hermann_mauguin(s, hm_barred(stem)), suffix)


def rotation_section(stem, title):
    """The section `title` of the document of a point group, by its title and linked group."""
    return r"the section %s of the document of %s" % (title, rotation_linked(stem))


# ------------------------------------------------------------- the record as the sections read it
class View(dict):
    """The record as the shared sections read it: the values that its pointers name under the keys
    of a record of the point groups (H's character table under character_table, H's elements under
    elements), and its own fields under theirs.  Reading a key reads the record's field that holds
    it or names it (`fields`), so that the web stage notes the record's own fields."""

    def __init__(self, record, values, fields):
        super().__init__(values)
        self.record, self.fields = record, fields

    def touch(self, key):
        field = self.fields.get(key, key)
        if field is not None:
            self.record.get(field)

    def __getitem__(self, key):
        self.touch(key)
        return dict.__getitem__(self, key)

    def get(self, key, default=None):
        self.touch(key)
        return dict.get(self, key, default)

    def __contains__(self, key):
        self.touch(key)
        return dict.__contains__(self, key)


class Doc(L.Document):
    """A document of Magnetic: the record as the shared sections read it (View), the groups M, G
    and H, and what the sections take from this catalogue's records."""

    catalogue = "magnetic"
    # the sections of the conventions that Names and structure cites, and the mark of its table, which
    # stays in one copy in every document
    identification_sections = "sections 2, 3, 6, 30 and 31.2"
    identification_mark = SNAKE_OFF

    def __init__(self, rec, name):
        g = rec["group"]
        self.stored = rec
        self.grey = g["magnetic_type"] == "II"
        self.G = target(g["G"])[1]
        self.H = self.G if self.grey else target(g["H"])[1]
        self.Grec, self.Hrec = record_of("rotation", self.G), record_of("rotation", self.H)
        values = {k: rec[k] for k in rec}
        values["character_table"] = self.Hrec["character_table"]
        values["elements"] = self.Hrec["elements"]
        super().__init__(View(rec, values, {"character_table": "unitary_irreps",
                                            "elements": "unitary_irreps"}), None, name)
        self.sym = msym(g["symbol"])
        self.Gsym = L.grp(names.schoenflies_of(self.G))
        self.Hsym = L.grp(names.schoenflies_of(self.H))
        # the irreps of G, which the splitting table and the antiunitary character name
        self.Gdoc = L.Document(self.Grec, None, self.G)
        self.coreps = rec["corepresentations"]
        self.corep_of = {}
        for c in self.coreps:
            self.corep_of[c["irrep"]] = c
            if c.get("partner"):
                self.corep_of[c["partner"]] = c
        if self.grey:
            # magnetic type II: the record's case and partner, which follow from the irrep's
            # Frobenius-Schur indicator and its conjugate (CONVENTIONS.md section 32.1) and must
            # agree with them
            irreps = {ir["id"]: ir for ir in self.Hrec["character_table"]["irreps"]}
            for c in self.coreps:
                ir = irreps[c["irrep"]]
                if (c["case"], c.get("partner")) != (("a", None) if ir["frobenius_schur"] == 1
                                                     else ("c", ir["conjugate_of"])):
                    raise ValueError("%s: the case of %s is not that of its Frobenius-Schur "
                                     "indicator" % (name, c["irrep"]))

    # The group
    def group_fields(self):
        """The fields of the group block, each image a field of its own, and the representative,
        the frame and the orbifold of the record beside them."""
        g = self.stored["group"]
        out = {k: v for k, v in g.items() if k != "images"}
        for key, _, _ in IMAGES:
            out["images." + key] = g["images"][key]
        if "orbifold" in self.stored:
            out["orbifold"] = self.stored["orbifold"]
        return out

    def identification_rows(self):
        return ROWS

    def identification_cell(self, k, v):
        return identification_cell(self, k, v)

    def identification_legend(self, cells, continuous, classes):
        identification_legend(self)

    def outside_images(self):
        """Whether an image lies outside the catalogue (its record the null outside-the-catalogue)."""
        return any(not isinstance(v["record"], str) for v in self.stored["group"]["images"].values())

    def images_sentence(self):
        """The sentence on the images in the legend of Names and structure."""
        if self.outside_images():
            return (r"Each image in the catalogue names the record of its $\grp{O(3)}$-conjugacy class "
                    r"and the frame that carries that record onto the image, and an image outside it "
                    r"gives its symbol alone.")
        return (r"Each names the record of its $\grp{O(3)}$-conjugacy class and the frame that "
                r"carries that record onto the image.")

    def orbits_sentence(self):
        """The sentence on the orbifolds of G and H, in magnetic type III."""
        return (r"The field \texttt{orbifold} of the record gives the orbifold symbols of $%s$ "
                r"and of $%s$." % (self.Gsym, self.Hsym))

    # Representations
    def corep_label(self, c):
        """The label of a corepresentation, by its constituents (CONVENTIONS.md section 32.3): the
        irrep in case (a), twice in case (b), with its partner in case (c).  The section that
        names a corepresentation reads the field corepresentations (noted by the web stage)."""
        self.stored.get("corepresentations")
        first = self.irrep_id(c["irrep"])
        if c["case"] == "b":
            return first + r"\," + first
        if c["case"] == "c":
            return first + r"\," + self.irrep_id(c["partner"])
        return first

    def irreps_corep_lead(self, symbols):
        """The legend of the table of irreps with their corepresentations (section_irreps)."""
        out = [self.define("irrep.Delta")
               + r"A row is an irrep $\Lambda$ of $%s$, the subgroup of the unitary elements of "
               r"$%s$, in the order of %s." % (
                   self.Hsym, self.sym, rotation_section(self.H, "Irreducible representations")),
               self.define("index.dimension", "index.frobenius", "head.irrep", "head.reality",
                           "head.conjugate")
               + r"A row gives its dimension $d$, its Frobenius--Schur indicator $\fsind$, its "
               r"reality and its complex conjugate (conjugate, a dash for the others), as in that "
               r"section."]
        if symbols:
            out.append(self.define("head.bilbao", "irrep.alias.gamma")
                       + r"Bilbao is the irrep's symbol $\Gamma_n$ in the double point group "
                       r"tables of [EBW+17] (CONVENTIONS.pdf, section 6.5).")
        if self.grey:
            out.append(self.define("head.case.corep", "head.corep")
                       + r"A row also gives the case of $\Lambda$ and the corepresentation that "
                       r"contains it (corep), named by its irreps. In magnetic type II a real "
                       r"irrep alone is of case (a), and a complex irrep forms a corepresentation "
                       r"of case (c) with its conjugate.")
        else:
            out.append(self.define("head.case.corep", "head.corep")
                       + r"A row also gives the indicator $\iota$ of $\Lambda$ under the "
                       r"representative $\elt{a}$, its case and the corepresentation that "
                       r"contains it (corep), named by its irreps.")
            out.append(r"In case (a), $\iota = +1$ and $\Lambda$ alone forms the "
                       r"corepresentation. In case (b), $\iota = -1$ and two copies of $\Lambda$ "
                       r"form it. In case (c), $\iota = 0$ and $\Lambda$ forms it with its "
                       r"partner, another irrep.")
        return " ".join(out)

    @property
    def irrep_by_id(self):
        return {ir["id"]: ir for ir in self.Hrec["character_table"]["irreps"]}

    def corep_by_irrep(self, i):
        return self.corep_of[i]

    def corep_character(self, c, column):
        """The character of the corepresentation c on a merged class (a list of H's class ids), as
        the record holds it (corepresentation_table.characters); it must be the sum of its
        constituents' characters on the first class (CONVENTIONS.md section 33)."""
        table = self.stored["corepresentation_table"]
        k = [r[0] for r in table["rows"]].index(c["irrep"])
        stored = table["characters"][k][table["classes"].index(column)]
        ct = self.Hrec["character_table"]
        j = [x["id"] for x in ct["classes"]].index(column[0])
        total = None
        for i in table["rows"][k]:
            chi = self.irrep_by_id[i]["chi"][j]
            total = chi if total is None else add(total, chi)
        if not same_value(stored, total):
            raise ValueError("%s: the stored character of %s on %s is not the sum of its irreps'"
                             % (self.name, c["irrep"], column))
        return stored

    def corep_table_lead(self):
        """The legend of the corepresentation table (representations.corepresentation_table)."""
        merged = (r"the union of a class and of the class of the inverses of its elements"
                  if self.grey else r"the union of a class and of its image under "
                  r"$h \mapsto \elt{a} h^{-1} \elt{a}^{-1}$")
        return (r"A row is a corepresentation of $%s$, named by its irreps "
                r"(section~\ref{s:irreps}). A column is a merged class of $%s$, %s. The entry of "
                r"a row is the character of its corepresentation on the class, the sum of the "
                r"characters of its irreps." % (self.sym, self.Hsym, merged))

    def corep_residues(self):
        """The rows of the corepresentation table whose character is not real, with the residues of the m of the
        kets of their irreps as the record of H lists them (allowed_m, rotation CONVENTIONS.md section 14): {first
        irrep id: (the residues at even J, at odd J)}, the modulus, and whether these residues distinguish the two
        rows of every pair of rows with complex-conjugate characters."""
        from ..exact.value import to_float
        table = self.stored["corepresentation_table"]
        am = self.Hrec["subduction_basis"]["allowed_m"]
        res = {e["irrep_id"]: e for e in am["residues"]}
        values = [[complex(to_float(x)) for x in chars] for chars in table["characters"]]
        out, partner = {}, {}
        for k, (row, chars) in enumerate(zip(table["rows"], values)):
            if all(abs(z.imag) < 1e-9 for z in chars):
                continue
            out[row[0]] = (sorted({q for i in row for q in res[i]["even"]}),
                           sorted({q for i in row for q in res[i]["odd"]}))
            mate = [table["rows"][j][0] for j, other in enumerate(values)
                    if all(abs(a.conjugate() - b) < 1e-9 for a, b in zip(chars, other))]
            if len(mate) != 1:
                raise ValueError("%s: the row of %s has %d rows of the conjugate character"
                                 % (self.name, row[0], len(mate)))
            partner[row[0]] = mate[0]
        apart = all(out[a] != out[b] for a, b in partner.items())
        return out, am["modulus"], apart

    def corep_residues_lead(self, modulus, apart):
        """The legend of the columns of residues of the corepresentation table, and the sentence on the two rows
        of complex-conjugate characters, which exchange where a function moves with the points."""
        return " ".join([
            self.define("head.parity")
            + r"The listed residues are the $m \bmod %d$ of the kets of the irreps of a row whose character is "
              r"not real (a dash for the other rows)." % modulus,
            r"These residues follow %s." % rotation_section(self.H, r"Multiplicities and allowed $m$"),
            R.exchange_sentence("two rows with complex-conjugate characters",
                                ", and these residues distinguish them" if apart else "")])

    def splitting_lead(self):
        """The legend of the splitting table (subgroups.splitting_table): what a row is, how a
        complex-conjugate pair of irreps of G is labeled where G has one, what a row gives."""
        grey = r"\grp{%s1'}" % self.Gsym[len(r"\grp{"):-1]
        out = [r"A row is an irrep $\Gamma$ of %s over $\mathbb{R}$, which is a corepresentation "
               r"of %s (CONVENTIONS.pdf, section 32.1)." % (
                   rotation_linked(self.G), mlinked(names.schoenflies_of(self.G) + "1'"))]
        pair = next((ir for ir in self.Grec["character_table"]["irreps"]
                     if ir["conjugate_of"] is not None), None)
        if pair:
            out.append(r"A complex-conjugate pair of irreps of $%s$, such as $%s$ and $%s$, forms "
                       r"one irrep over $\mathbb{R}$, whose row is labeled $%s$." % (
                           self.Gsym, self.Gdoc.irrep_id(pair["id"]),
                           self.Gdoc.irrep_id(pair["conjugate_of"]),
                           self.Gdoc.over_real(pair["id"])))
        out.append(r"A row gives the restriction of $\Gamma$ to $%s$ as a sum of corepresentations "
                   r"(section~\ref{s:irreps}). A corepresentation of $%s$ splits in $%s$ exactly "
                   r"when the multiplicities of its row sum to more than 1." % (self.sym, grey, self.sym))
        return " ".join(out)

    def merged_display(self, column):
        """A merged class of the corepresentation table: its classes of H joined by a union."""
        return r" \cup ".join(r"\cls{%s}" % self.class_display[i] for i in column)

    # Subgroups
    def g_irrep(self, i):
        """An irrep of G, by its label over R for a complex pair."""
        return self.Gdoc.over_real(i)

    def lattice_view(self):
        """The subgroup lattice as hasse.py and the section Subgroup lattice read it: the record's
        nodes with, in magnetic type III, the values of G's lattice that its pointer names (order,
        conjugates, normalizer, centralizer, edges), each node's symbol (shown) under
        o3_schoenflies."""
        own = self.stored["subgroup_lattice"]
        if "lattice" not in own:
            return {"nodes": [dict(x, o3_schoenflies=shown(x["symbol"])) for x in own["nodes"]],
                    "edges": [{"lower": a, "upper": x["id"]}
                              for x in own["nodes"] for a in x["covers"]]}
        of_g = follow(own["lattice"])
        mine = {x["node"]: x for x in own["nodes"]}
        return {"nodes": [dict(mine[nd["id"]], id=nd["id"], order=nd["order"],
                               class_size=nd["class_size"], normal=nd["normal"],
                               normalizer=nd["normalizer"]["node"],
                               centralizer=nd["centralizer"]["node"],
                               o3_schoenflies=shown(mine[nd["id"]]["symbol"]))
                          for nd in of_g["nodes"]],
                "edges": of_g["edges"]}

    def subgroup_tex(self, symbol):
        return msym(symbol)

    def lattice_link(self, node):
        """The symbol of a node of the subgroup lattice, linked to the document of the record that
        the node names."""
        tex = "$%s$" % msym(node["o3_schoenflies"])
        if not isinstance(node["record"], str):
            return tex
        catalogue, stem, _ = target(node["record"])
        return r"\href{%s}{%s}" % ((ROTATION_PDF if catalogue == "rotation" else "%s.pdf") % stem,
                                   tex)

    def lattice_rank(self, node):
        """The place of a node in the table of the subgroup lattice: by order, then by magnetic
        type, then by the types of its group and of its unitary half (subgroups.type_rank)."""
        stem = stem_of(node["symbol"])
        k, _, unitary = stem.partition("-")
        return (node["order"], ("I", "II", "III").index(node["magnetic_type"]), type_rank(k),
                type_rank(unitary) if node["magnetic_type"] == "III" else ())


def add(a, b):
    """The sum of two exact values of the records."""
    from ..exact.cyclo import Cyc
    return (Cyc.from_json(a) + Cyc.from_json(b)).to_json()


def same_value(a, b):
    """Whether two exact values of the records are one number."""
    from ..exact.cyclo import Cyc
    return (Cyc.from_json(a) - Cyc.from_json(b)).to_json() == {"f": "q", "v": [0, 1]}


# ---------------------------------------------------------------- The group: Names and structure
ROWS = (
    ("symbol", "magnetic_type", "G", "H", "node", "antiunitary_character"),
    ("abstract_type",),
    tuple("images." + key for key, _, _ in IMAGES) + ("preimage",),
    ("normalizer", "centralizer"),
    ("alternative_names", "gap_smallgroup_id", "hermann_mauguin", "orbifold"),
)


def identity(rows):
    """Whether a matrix of exact values is the identity."""
    return all(x == {"f": "q", "v": [1 if i == j else 0, 1]}
               for i, row in enumerate(rows) for j, x in enumerate(row))


def identification_cell(D, k, v):
    if k == "symbol":
        return "$%s$" % D.sym
    if k == "magnetic_type":
        return v
    if k == "G":
        return rotation_linked(target(v)[1])
    if k == "H":
        # its index in G, as G's record holds it at the node of H
        node = next(n for n in D.Grec["subgroup_lattice"]["nodes"]
                    if n["id"] == D.stored["group"]["node"])
        return rotation_linked(target(v)[1]) + ", index %d" % node["index"]
    if k == "node":
        return None
    if k == "antiunitary_character":
        return "$%s$" % D.Gdoc.irrep_id(v)
    # the abstract type and the identifier of M, or pointers to those of G that it has
    if k == "abstract_type":
        return "$%s$" % abstract_type(follow(v) if v.startswith("rotation/") else v)
    if k == "gap_smallgroup_id":
        v = follow(v) if isinstance(v, str) else v
        return None if L.omitted(v) else "[%s]" % ", ".join(str(x) for x in v)
    if k == "alternative_names":
        return ", ".join(condensed_name(a["symbol"]) for a in v)
    if k.startswith("images."):
        if not isinstance(v["record"], str):
            # an image of axial order above 12, which no record of the point groups holds
            return "$%s$, outside the catalogue" % L.grp(v["symbol"])
        return class_linked(target(v["record"])[1]) + (
            "" if identity(v["matrix"]) else ", frame " + D.matrix(v["matrix"]))
    if k == "preimage":
        return preimage_linked(v)
    if k == "normalizer":
        return mlinked(v["symbol"]) + (", index %d" % v["index"]
                                       if isinstance(v["index"], int) else "")
    if k == "centralizer":
        return mlinked(v["symbol"]) + (", index %d in the normalizer" % v["normalizer_index"]
                                       if isinstance(v["normalizer_index"], int) else "")
    if k == "hermann_mauguin":
        return hm_magnetic(v, D.G, D.grey)
    if k == "orbifold":
        return r"%s of %s, %s of %s" % (
            orbifold_cell(follow(follow(v["G"])["symbol"])), rotation_linked(D.G),
            orbifold_cell(follow(follow(v["H"])["symbol"])), rotation_linked(D.H))
    raise ValueError("%s: no cell for the field %s" % (D.name, k))


# The documents of the magnetic double point groups (volume IV), relative to magnetic/data/pdf/.
MAGNETIC_DOUBLE_PDF = "../../../magnetic-double/data/pdf/%s.pdf"


def preimage_linked(v):
    """The preimage 2M of M in Pin^-(3)1' (group.preimage), by the symbol of its record, linked to its document."""
    _, stem, _ = target(v)
    return r"\href{%s}{$%s$}" % (MAGNETIC_DOUBLE_PDF % stem, msym(follow(v)["group"]["symbol"]))


def condensed_name(symbol):
    r"""A name G x Z_2^T of a group G1' in condensed-matter physics as a formula:
    C_4v x Z_2^T -> $\grp{C_{4v}} \dirprod \grp{Z_{2}^{T}}$."""
    g, sep, rest = symbol.partition(" x ")
    if (sep, rest) != (" x ", "Z_2^T"):
        raise ValueError("the name %r is not G x Z_2^T" % symbol)
    return r"$%s \dirprod %s$" % (L.grp(g), TIME_REVERSAL)


def orbifold_cell(symbol):
    return r"$\orbname{%s}$" % symbol.replace("*", r"{\ast}").replace("x", r"{\times}")


def identification_legend(D):
    """The sentences that read the table of Names and structure: the magnetic type, the groups
    and the character, the images, the normalizer and the centralizer, the orbifolds."""
    if D.grey:
        out = [r"The field \texttt{magnetic\symbol{95}type} is II, so $%s$ contains the elements of "
               r"$%s$ and their products with time reversal $\varTheta$. The field \texttt{G} names "
               r"$%s$ by its record (CONVENTIONS.pdf, section 30.3)." % (D.sym, D.Gsym, D.Gsym)]
    else:
        out = [r"The field \texttt{magnetic\symbol{95}type} is III, so $%s$ contains the elements of "
               r"$%s$ and the products of time reversal $\varTheta$ with the other elements of $%s$."
               % (D.sym, D.Hsym, D.Gsym),
               r"The fields \texttt{G} and \texttt{H} name these groups by their records "
               r"(CONVENTIONS.pdf, section 30.3), and \texttt{antiunitary\symbol{95}character} "
               r"names the irrep $\chi$ of $%s$ with kernel $%s$." % (D.Gsym, D.Hsym)]
    out.append(r"The four fields \texttt{images} name the groups by which the elements move a "
               r"polar or an axial vector, even or odd under time reversal (CONVENTIONS.pdf, "
               r"section 31.2).")
    out.append(D.images_sentence())
    out.append(r"The field \texttt{preimage} names the magnetic double group %s that covers $%s$, whose document "
               r"sets its spinor corepresentations (CONVENTIONS.pdf, section 30.4)." % (
                   preimage_linked(D.stored["group"]["preimage"]), D.sym))
    out.append(r"The fields \texttt{normalizer} and \texttt{centralizer} are taken in $%s$, and "
               r"both groups are of magnetic type II." % PARENT)
    if D.grey:
        out.append(D.define("group.timereversal")
                   + r"The field \texttt{alternative\symbol{95}names} gives the name of $%s$ in "
                     r"condensed-matter physics [%s], where $%s$ is the group of order 2 that time "
                     r"reversal $\varTheta$ generates." % (D.sym, CONDENSED, TIME_REVERSAL))
    if not D.grey:
        out.append(D.orbits_sentence())
    D.w(" ".join(out))


# ---------------------------------------------------------------- The group: Symmetry operations
def section_operations(D):
    """The elements of G by class, with the sign of the element of M over them (the record's
    signs), the antiunitary representative and the frame (magnetic type III); a group of magnetic
    type II has both signs over every element and the representative time reversal."""
    if D.grey:
        return
    D.section("Symmetry operations", "sections 5, 30.1, 30.3 and 32.1")
    chi = D.stored["group"]["antiunitary_character"]
    gct = D.Grec["character_table"]
    sign = dict(zip([c["id"] for c in gct["classes"]],
                    next(ir["chi"] for ir in gct["irreps"] if ir["id"] == chi)))
    items = D.Grec["elements"]["items"]
    signs = D.stored["signs"]
    if [x["class"] for x in signs] != [c["id"] for c in gct["classes"]] or any(
            x["sign"] != sign[x["class"]]["v"][0] or x["elements"] != [
                it["index"] for it in items if it["class_id"] == x["class"]] for x in signs):
        raise ValueError("%s: the stored signs are not chi on the classes of G" % D.name)
    rep = D.stored["representative"]
    frame = D.stored["frame"]["matrix"]
    out = [D.define("head.class") + r"A row is a class of $%s$. "
           % D.Gsym + D.define("index.element", "element.g")
           + r"A row gives the indices $k$ of its elements, as in %s. It also gives the sign "
           r"$\theta = \chi(g)$ of the element of $%s$ over each element $g$ of the class."
           % (rotation_section(D.G, "Symmetry operations"), D.sym),
           r"An element of sign $-1$ is antiunitary, the product $\varTheta g$ of time reversal "
           r"and an element $g$ of $%s$ outside $%s$." % (D.Gsym, D.Hsym),
           r"As $%s$ is isomorphic to $%s$, its classes are these, and its elements multiply as "
           r"those of $%s$ do, with their signs multiplied." % (D.sym, D.Gsym, D.Gsym),
           r"The antiunitary representative $\elt{a}$ of the corepresentations "
           r"(\texttt{representative}) is $\varTheta\elt{%s}$, over the element of index %d."
           % (mathify(items[rep]["symbol"]), rep)]
    if identity(frame):
        out.append(r"The field \texttt{frame} is the identity, so the elements of the record of $%s$ "
                   r"are those of $%s$ with the same matrices." % (D.Hsym, D.Gsym))
    else:
        out.append(r"The field \texttt{frame} is the rotation $F = %s$, which carries the elements "
                   r"of the record of $%s$ to their images in $%s$." % (
                       D.display_matrix(frame), D.Hsym, D.Gsym))
    D.w(" ".join(out))
    display = {c["id"]: c["display"] for c in gct["classes"]}
    rows = [[r"$\cls{%s}$" % display[x["class"]], ", ".join(str(k) for k in x["elements"]),
             "$%+d$" % x["sign"]] for x in signs]
    head = ["class", "$k$", r"$\theta$"]
    D.w(r"{\small%s\begin{longtable}{@{}llr@{}}\toprule" % snake_mark(6.0, labels_width(
        [head] + rows, 6.0)))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the matrices N
def section_corep_matrices(D):
    """The matrix N of the representative in each corepresentation of the cases (a) and (b)
    (CONVENTIONS.md section 32.2)."""
    D.section("Corepresentation matrices", "sections 9 and 32.2")
    rep = (r"$\elt{a} = \varTheta$" if D.grey else r"$\elt{a} = \varTheta\elt{%s}$"
           % mathify(D.Grec["elements"]["items"][D.stored["representative"]]["symbol"]))
    D.w(r"A unitary element $h$ acts in a corepresentation $\mathcal{D}$ by the transposes "
        r"$D^{\Lambda}(h)^{\top}$ of the matrices of its irreps $\Lambda$ (%s). The "
        r"representative %s acts by a unitary matrix times the complex conjugation $K$."
        % (rotation_section(D.H, "Representation matrices"), rep))
    # magnetic type II has no case (b): a vector irrep of a point group is never pseudoreal (section 32.1)
    D.w(r"In case (a), $\mathcal{D}(\elt{a}) = NK$.%s In case (c), "
        r"$\mathcal{D}(\elt{a}) = \left(\begin{smallmatrix} 0 & "
        r"D^{\Lambda}(\elt{a}^2)^{\top} \\ 1 & 0 \end{smallmatrix}\right) K$, with no matrix $N$." % (
            "" if D.grey else r" In case (b), $\mathcal{D}(\elt{a}) = \left("
            r"\begin{smallmatrix} 0 & N \\ -N & 0 \end{smallmatrix}\right) K$."))
    D.w(COMPLEX_CONJUGATE)
    D.w(r"A row is a corepresentation, by its irreps. A row gives its case and its matrix $N$ (a "
        r"dash in case (c)).")
    D.w(CONSTANTS)
    rows, tall = [], False
    for c in D.coreps:
        if c["case"] == "c":
            cell = "---"
        else:
            E, n = n_matrix(D, c)
            tall |= len(E) > 1
            cell = D.matrix(E) if n == 1 else r"$\frac{1}{\sqrt{%s}}$%s" % (n, D.matrix(E))
        rows.append(["$%s$" % D.corep_label(c), "(%s)" % c["case"], cell])
    head = ["corep", "case", "$N$"]
    D.w(r"{\small%s\begin{longtable}{@{}lll@{}}\toprule" % snake_mark(6.0, labels_width(
        [head] + rows, 6.0)))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for i, r in enumerate(rows):
        # rows of matrices MATRIX_ROW_GAP apart, as the irrep matrices of the point groups
        D.w(" & ".join(r) + (row_end(i, len(rows)) if tall else r"\\"))
    D.w(r"\bottomrule\end{longtable}}")


def n_matrix(D, c):
    """The matrix N of a corepresentation as (E, n), N = E/sqrt(n) (CONVENTIONS.md section 32.2):
    in magnetic type III the record's matrix and N; in magnetic type II the exact matrix of the
    block of Lambda x Lambda into the trivial irrep that the record names, row (mu_1, mu_2) of the
    block as row mu_1 and column mu_2.  N is sqrt(d) times that block, whose normalization is d, so
    its entries are the block's as they stand; a block of another normalization would make N a
    value of its own, which the record would hold."""
    from fractions import Fraction
    if isinstance(c["N"], dict):
        n = c["N"]["N"]["v"]
        return c["N"]["matrix"], Fraction(n[0], n[1])
    block = follow(c["N"])
    d = D.irrep_by_id[c["irrep"]]["dim"]
    if block["N"] != {"f": "q", "v": [d, 1]}:
        raise ValueError("%s: the block of N of %s has the normalization %s, not %d"
                         % (D.name, c["irrep"], block["N"], d))
    zero = {"f": "q", "v": [0, 1]}
    E = [[zero] * d for _ in range(d)]
    (partner,) = block["partners"]
    for t in partner["terms"]:
        E[t["i"] - 1][t["k"] - 1] = t["e"]
    return E, 1


# ---------------------------------------------------------------- Representations: the powers
# The symmetrized powers of a corepresentation (CONVENTIONS.md section 34): the keys of the record
# and the heads of their columns.
POWERS = (("symmetrized_square", r"\sympow{\mathcal{D}}{2}"),
          ("antisymmetrized_square", r"\altpow{\mathcal{D}}{2}"),
          ("symmetrized_cube", r"\sympow{\mathcal{D}}{3}"))
# The space (pt) around each sum sign of a cell, which label_width does not count.
SUM_SPACE = 4.5


def sums_width(rows, tabcolsep):
    """labels_width of a table whose cells are sums of labels, with the spaces around their sum
    signs."""
    return (sum(max(label_width(r[k]) + SUM_SPACE * r[k].count(r"\oplus") for r in rows)
                for k in range(len(rows[0]))) + 2 * tabcolsep * (len(rows[0]) - 1))


def section_symmetrized_powers(D):
    """The decompositions into corepresentations of the symmetrized square, the antisymmetrized
    square and the symmetrized cube of each corepresentation, the record's (CONVENTIONS.md section
    34)."""
    D.section("Symmetrized powers", "sections 32.3 and 34")
    D.w(r"A row is a corepresentation $\mathcal{D}$ of $%s$, named by its irreps. " % D.sym
        + D.define("operator.power.symmetrized", "operator.power.antisymmetrized")
        + r"A row gives the decompositions into corepresentations of its symmetrized square "
          r"$\sympow{\mathcal{D}}{2}$, its antisymmetrized square $\altpow{\mathcal{D}}{2}$ and "
          r"its symmetrized cube $\sympow{\mathcal{D}}{3}$. A power of dimension 0 has the entry "
          r"0.")
    rows = [["corep"] + ["$%s$" % head for _, head in POWERS]]
    for x in D.stored["symmetrized_powers"]:
        rows.append(["$%s$" % D.corep_label(D.corep_of[x["corepresentation"]])] + [
            "$%s$" % (r" \oplus ".join(multiple(t["multiplicity"], D.corep_label(
                D.corep_of[t["corepresentation"]])) for t in x[key]) or "0")
            for key, _ in POWERS])
    D.w(r"{\small%s\begin{longtable}{@{}llll@{}}\toprule" % snake_mark(6.0, sums_width(
        rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for r in rows[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Representations: the products
# The order of the corepresentations in the documents, that of the rows of the corepresentation table.
COREP_ORDER = r"the order of the corepresentation table (section~\ref{s:character_table})"
# The sentence on the copy that row order selects, after those of volume I's separations
# (representations.SEPARATION_TAGS), with the rule of its tag.
ROW_ORDER_TAG = ("row order", "The copies labeled row order are selected by the projection rule, in "
                              "row order.")


def section_fusion(D):
    """The products of the corepresentations, the record's fusion (CONVENTIONS.md section 38), as
    volume I sets its products: a matrix by the line rule (representations.products_form), else the
    grid in blocks of columns of a group whose every product is one corepresentation, else the
    table of the pairs; a square with its antisymmetrized square in braces, from the record's
    symmetrized powers (section 34), which must add up to the square (corep_cells)."""
    fus = D.stored["fusion"]
    order = [c["irrep"] for c in D.coreps]
    if fus["corepresentations"] != order:
        raise ValueError("%s: the corepresentations of fusion are not those of the record" % D.name)
    D.section("Products of corepresentations", "sections 10.1, 34 and 38")

    def label(i):
        return D.corep_label(D.corep_of[i])
    cells = corep_cells(D, fus)
    # the matrix where it fits the line, its long sums on two lines where only that fits
    # (representations.products_form), else the grid in blocks of columns of a group whose every
    # product is one corepresentation, else the list
    lines, width = R.products_form(order, order, cells, label)
    if lines:
        D.w(D.define("matrix.corep.factors") + (
            R.grid_sentence(r"\mathcal{D}", "corepresentation", COREP_ORDER) if R.one_each(cells)
            else matrix_sentence(D, R.has_braces(cells), lines)))
        R.product_matrix(D, order, order, cells, label, lines, width)
        return
    if R.GRID_IN_BLOCKS and all(len(p["terms"]) == 1 and p["terms"][0]["multiplicity"] == 1
                                for p in fus["products"]):
        D.w(D.define("matrix.corep.factors")
            + R.grid_sentence(r"\mathcal{D}", "corepresentation", COREP_ORDER))
        product = {}
        for p in fus["products"]:
            product[(p["a"], p["b"])] = product[(p["b"], p["a"])] = (
                p["terms"][0]["corepresentation"])
        R.product_grid(D, order, product, label)
        return
    D.w(r"A row is a product of two corepresentations of $%s$. " % D.sym
        + D.define("matrix.corep.factors")
        + r"A row gives its factors $\mathcal{D}_1 \le \mathcal{D}_2$, in %s, and their product "
          r"$\mathcal{D}_1\irrprod\mathcal{D}_2$, a square with its antisymmetric part in braces."
        % COREP_ORDER)
    rows = [(label(a), label(b), R.parts_tex(cells[(a, b)], label))
            for a, b in ((p["a"], p["b"]) for p in fus["products"])]
    R.product_table(D, rows, r"\mathcal{D}")


def corep_cells(D, fus):
    """{(a, b): the terms of a x b (representations.square_parts)} of the record's fusion, a square
    with its antisymmetrized square apart, from the record's symmetrized powers (section 34), which
    must add up to the square; in volumes III and IV."""
    powers = {x["corepresentation"]: x for x in D.stored["symmetrized_powers"]}
    cells = {}
    for p in fus["products"]:
        terms = [(t["corepresentation"], t["multiplicity"]) for t in p["terms"]]
        anti = {}
        if p["a"] == p["b"]:
            anti = {t["corepresentation"]: t["multiplicity"]
                    for t in powers[p["a"]]["antisymmetrized_square"]}
            whole = Counter(anti)
            whole.update({t["corepresentation"]: t["multiplicity"]
                          for t in powers[p["a"]]["symmetrized_square"]})
            if dict(whole) != dict(terms):
                raise ValueError("%s: the powers of %s do not add up to its square" % (D.name,
                                                                                       p["a"]))
        cells[(p["a"], p["b"])] = R.square_parts(terms, anti)
    return cells


def matrix_sentence(D, square, lines):
    """The sentence that leads a matrix of products that are sums, in volume III: the braces of a
    square when one has an antisymmetric part, and the long sums on two lines (lines 2)."""
    return (r"Row $\mathcal{D}_1$, column $\mathcal{D}_2$ gives the product "
            r"$\mathcal{D}_1\irrprod\mathcal{D}_2$ of two corepresentations of $%s$, equal to "
            r"$\mathcal{D}_2\irrprod\mathcal{D}_1$, for $\mathcal{D}_1 \le \mathcal{D}_2$ in %s.%s%s"
            % (D.sym, COREP_ORDER, " A square has its antisymmetric part in braces." if square
               else "", R.TWO_LINES if lines == 2 else ""))


def separation_rules(c):
    """The rules that place a copy of a corepresentation: its separation's rule, as volume I's
    (representations.separation_rules), and row order where the projection rule selects it."""
    sep = c["separation"]
    if sep == "unique":
        return set()
    return ({"row order"} if sep.endswith("row order") else set()) | (
        set() if sep == "row order" else {sep.split(",")[0].rsplit("-", 1)[0]})


def section_clebsch_gordan(D):
    """The Clebsch-Gordan coefficients of the corepresentations, the record's clebsch_gordan
    (CONVENTIONS.md section 38.2): the copies that a pointer names, with the couplings of phase i
    by name, then the table of the blocks that the record stores, as volume I sets its blocks.  A
    pointer must name the copy kappa of the first irrep of D in the product of the first irreps of
    D1 and D2 in the table of H, as the sentences say."""
    cg = D.stored["clebsch_gordan"]
    if cg["corepresentations"] != [c["irrep"] for c in D.coreps]:
        raise ValueError("%s: the corepresentations of clebsch_gordan are not those of the record"
                         % D.name)
    D.section("Clebsch--Gordan coefficients", "sections 10.3, 10.4 and 38")

    def label(i):
        return D.corep_label(D.corep_of[i])
    stored, phase_i = [], []
    for p in cg["products"]:
        mult = Counter(c["c"] for c in p["couplings"])
        for c in p["couplings"]:
            if "pointer" not in c:
                stored.append((p, c))
                continue
            _, stem, tokens = target(c["pointer"])
            hp = record_of("rotation", stem)["clebsch_gordan"]["products"][int(tokens[2])]
            hc = follow(c["pointer"])
            if (stem != D.H or (hp["a"], hp["b"], hc["c"], hc["kappa"])
                    != (p["a"], p["b"], c["c"], c["kappa"]) or c["phase"] not in ("1", "i")):
                raise ValueError("%s: the pointer of %s x %s -> %s, %d names another block"
                                 % (D.name, p["a"], p["b"], c["c"], c["kappa"]))
            if c["phase"] == "i":
                phase_i.append(r"$%s\irrprod %s\to %s$" % (label(p["a"]), label(p["b"]),
                                                          label(c["c"]))
                               + (r" ($\mult = %d$)" % c["kappa"] if mult[c["c"]] > 1 else ""))
    block = (r"That block is the copy $\mult$ of the first irrep of $\mathcal{D}$ in the product of "
             r"the first irreps of $\mathcal{D}_1$ and $\mathcal{D}_2$, in %s."
             % rotation_section(D.H, "Clebsch--Gordan coefficients"))
    if not stored:
        # every copy is named by a pointer: the pointers alone, and no block is set
        D.w(CONSTANTS)
        D.w(" ".join([
            D.define("matrix.corep.factors", "index.copy")
            + r"The record names each copy $\mult$ of a corepresentation $\mathcal{D}$ in "
              r"$\mathcal{D}_1\irrprod\mathcal{D}_2$ by a pointer to a block of the table of $%s$ "
              r"and a phase (CONVENTIONS.pdf, section 38.2)." % D.Hsym, block,
            phase_sentences(phase_i, "copies") if phase_i else r"Each copy has the phase 1."]))
        return
    copy_sentences(D, "section 38")
    D.w(CONSTANTS)
    D.w(" ".join([
        r"A copy whose columns of the first irrep of $\mathcal{D}$ are a block of the table of $%s$ "
        r"times 1 or $\iunit$ is named by a pointer to that block (CONVENTIONS.pdf, section 38.2)."
        % D.Hsym, block,
        phase_sentences(phase_i, "copies named by a pointer") if phase_i
        else r"Each such copy has the phase 1.",
        r"The table below sets every other copy."]))
    blocks = blocks_of(D, [(p, (label(p["a"]), label(p["b"]), label(c["c"])), c, "")
                           for p, c in stored])
    blocks_legend(D, [c for _, c in stored], continued=R.continued(blocks))
    R.coupling_table(D, blocks, BLOCKS_HEAD)


# The words of the couplings that one sentence of phase_sentences lists, at most (a coupling is one
# word, two with its kappa), so that the sentence stays within 35 words.
PHASE_WORDS = 26


def phase_sentences(items, others):
    """The sentences that list the couplings of phase i (TeX, each with its kappa where the copy is
    one of several), and give the phase 1 to the `others`: one sentence for a short list, else the
    list in sentences of at most PHASE_WORDS words of couplings each, then one on the others."""
    def words(x):
        return 2 if r"\mult" in x else 1
    if sum(words(x) for x in items) <= PHASE_WORDS - 6:
        return r"The phase is $\iunit$ for %s, and 1 for the other %s." % (listed(items), others)
    parts, cur = [], []
    for x in items:
        if cur and sum(words(y) for y in cur) + words(x) > PHASE_WORDS:
            parts.append(cur)
            cur = []
        cur.append(x)
    parts.append(cur)
    return " ".join([r"The phase is $\iunit$ for %s." % listed(parts[0])]
                    + [r"The phase is also $\iunit$ for %s." % listed(x) for x in parts[1:]]
                    + [r"Every other copy %s has the phase 1." % (
                        "named by a pointer" if others != "copies" else "")]).replace(
                            "copy  has", "copy has")


def blocks_of(D, couplings):
    """The blocks of the table of couplings [(product, labels, coupling, condition)]: each heading
    without a trivial kappa, and a wide heading on two lines where that lets the table stand in two
    copies (representations.coupling_block): every row and every line of every heading at most
    SPLIT_HEADING characters, and rows enough for two copies of snake_plan."""
    def width(blocks):
        return max([sum(R.visible(t) + 1 for t in terms) + 4
                    for _, _, rows in blocks for _, terms in rows]
                   + [R.visible(x) for _, h, _ in blocks
                      for x in (h if isinstance(h, tuple) else (h,))])
    # an entry may carry a fifth item, the words before its condition (volume IV: the kinds of the factors)
    blocks = [R.coupling_block(D, x[0], x[1], x[2], R.SEPARATION_SHORT[x[2]["separation"]], x[3],
                               trivial=False, note=x[4] if len(x) > 4 else "") for x in couplings]
    if width(blocks) <= R.SPLIT_HEADING:
        return blocks
    split = [R.coupling_block(D, x[0], x[1], x[2], R.SEPARATION_SHORT[x[2]["separation"]], x[3],
                              split=True, trivial=False, note=x[4] if len(x) > 4 else "")
             for x in couplings]
    rows = sum(len(r) + (len(h) if isinstance(h, tuple) else 1) for _, h, r in split)
    if width(split) <= R.SPLIT_HEADING and rows >= 2 * SNAKE_MIN_ROWS:
        return split
    return blocks


# The heads of the columns of the table of the blocks.
BLOCKS_HEAD = r"$\intx$ & $\sqrt{\cgnorm}\,C$"


def copy_sentences(D, sections, where=""):
    """The sentences that lead the Clebsch-Gordan coefficients of the corepresentations, of a finite
    or a continuous group: a copy is a block C that satisfies two equations (`where` names the
    indices at which those of a family law hold), its rows and its columns."""
    D.w(D.define("matrix.corep.factors", "index.copy", "matrix.cg.stored")
        + r"A copy $\mult$ of a corepresentation $\mathcal{D}$ in $\mathcal{D}_1\irrprod\mathcal{D}_2$ "
          r"is a block $C$ of Clebsch--Gordan coefficients that satisfies two equations%s "
          r"(CONVENTIONS.pdf, %s). " % (where, sections) + D.define("index.cg")
        + r"It has a row for each pair $(\intx_1, \intx_2)$ of partners of $\mathcal{D}_1$ and "
          r"$\mathcal{D}_2$, in Kronecker order, and a column for each partner $\intx$ of "
          r"$\mathcal{D}$.")


def blocks_legend(D, couplings, condition="", continued=False):
    """The legend of the table of the blocks that a record stores, of a finite or a continuous
    group: the heading of a block (with `condition`, the sentence on the condition of a family law),
    its rows (`continued` where the table continues a row, representations.continued), then the
    rules that separate the copies of the couplings shown."""
    D.w(R.heading_sentence(r"\mathcal{D}", trivial=False) + condition + " "
        + r"Row $\intx$ gives the nonzero entries of column $\intx$ of $\sqrt{\cgnorm}\,C$, so "
          r"that their squared moduli sum to $\cgnorm$. "
        + (R.CONTINUED_ROWS + " " if continued else "") + D.define("vector.ket.product")
        + r"Each entry is written before $\prodket{\intx_1}{\intx_2}$, the product of the partners "
          r"$\intx_1$ of $\mathcal{D}_1$ and $\intx_2$ of $\mathcal{D}_2$. Only "
          r"$\mathcal{D}_1 \le \mathcal{D}_2$ is listed ($\mathcal{D}_2\irrprod\mathcal{D}_1$ "
          r"exchanges $\intx_1$ and $\intx_2$).")
    rules = set().union(*[separation_rules(c) for c in couplings])
    shown = [D.define(R.SEPARATION_RECORD[rule]) + text for rule, text in R.SEPARATION_TAGS
             if rule in rules] + ([ROW_ORDER_TAG[1]] if ROW_ORDER_TAG[0] in rules else [])
    if shown:
        D.w(r"Where $\mathcal{D}$ occurs more than once, $\mult$ is followed by the rule that "
            r"separates its copies (CONVENTIONS.pdf, sections 10.4 and 38.1). " + " ".join(shown))
    D.w(CONSTANTS)


# ---------------------------------------------------------------- Angular momentum
def section_subduction_parent(D):
    """The multiplicities of the corepresentations of M in D^(J,p) of O(3)1' for
    J <= J_SHOWN, the record's, which follow from those of the irreps of H (CONVENTIONS.md section
    33.1)."""
    so = follow(D.stored["subduction_o3"])
    D.section(r"Subduction from \texorpdfstring{$%s$}{%s}" % (PARENT, PARENT_TEXT),
              "sections 11 and 33.1")
    pars = so["parities"]
    same = pars["g"] == pars["u"]
    D.w(D.define("index.J", "index.parity")
        + r"The irrep $\irrJp{J}{p}$ of $%s$ has angular momentum $J$ and parity $p$ "
        r"($\ptag{g}$ for $p = +1$, $\ptag{u}$ for $p = -1$), and time reversal acts on it as on "
        r"its kets (CONVENTIONS.pdf, section 31.1). A row is an angular momentum $J \le %d$. A "
        r"row gives the multiplicity of each corepresentation of $%s$ in the restriction of "
        r"$\irrJp{J}{p}$ to $%s$. A corepresentation occurs as often as its first irrep occurs in "
        r"the restriction to $%s$ (%s), half as often in case (b)." % (
            PARENT, J_SHOWN, D.sym, D.sym, D.Hsym, rotation_section(D.H, r"Subduction from "
                                                                     r"$\grp{O(3)}$")))
    stored = D.stored["subduction_corepresentations"]
    if stored["J_max"] != J_SHOWN:
        raise ValueError("%s: the record holds the multiplicities to J = %d" % (D.name,
                                                                             stored["J_max"]))
    for par in ("g", "u"):
        # the record's multiplicities must be those of the subduction of H by the rule
        want = [{c["irrep"]: r.get(c["irrep"], 0) // (2 if c["case"] == "b" else 1)
                 for c in D.coreps} for r in pars[par]["table"][:J_SHOWN + 1]]
        if stored[par] != want:
            raise ValueError("%s: the stored multiplicities at parity %s are not those of %s"
                             % (D.name, par, D.H))
    for par in ("g", "u"):
        if same and par == "u":
            continue
        rows = stored[par]
        D.w(r"\paragraph{Parity %s.}" % (
            r"$\ptag{g}$ and $\ptag{u}$ ($p = \pm1$)" if same
            else r"$\ptag{%s}$ ($p = %s1$)" % (par, "+" if par == "g" else "-")))
        if same:
            D.w(r"Every element of $%s$ is a rotation, so one table gives both parities." % D.Hsym)
        cols = [c for c in D.coreps if any(r[c["irrep"]] for r in rows)]
        head = ["$J$"] + ["$%s$" % D.corep_label(c) for c in cols]
        cells = [head] + [["%d" % J] + ["%d" % r[c["irrep"]] for c in cols]
                          for J, r in enumerate(rows)]
        D.w(r"{\small%s\begin{longtable}{@{}r%s@{}}\toprule" % (
            snake_mark(6.0, labels_width(cells, 6.0)), "r" * len(cols)))
        D.w(" & ".join(head) + r"\\\midrule\endhead")
        for row in cells[1:]:
            D.w(" & ".join(row) + r"\\")
        D.w(r"\bottomrule\end{longtable}}")


# ---------------------------------------------------------------- Tensors
# The Jahn symbols of the spaces of cartesian_tensors, as the documents of the point groups name
# them (tensors.JAHN).
from .tensors import JAHN as SPACE_JAHN  # noqa: E402
JAHN = {"aV": "aV", "aeV": "aeV", "a{V2}": r"a\{V^{2}\}", "aeV2": "aeV^{2}", "aV2": "aV^{2}",
        "aeV[V2]": "aeV[V^{2}]", "ae[V2]V": "ae[V^{2}]V", "aV[V2]": "aV[V^{2}]",
        "a[V2]V": "a[V^{2}]V", "aeV3": "aeV^{3}", "aV3": "aV^{3}", "aV{V2}": r"aV\{V^{2}\}",
        "a{V2}[V2]": r"a\{V^{2}\}[V^{2}]", "aV4": "aV^{4}", "aV2[V2]": "aV^{2}[V^{2}]",
        "aV[V3]": "aV[V^{3}]"}


def section_level_operators(D):
    """The operators inside a level (magnetic type III): for each corepresentation of dimension 2 or more,
    the irreps of G over R of the Hermitian operators on its space, with their multiplicities, as the
    record's level_operators gives them (CONVENTIONS.md section 34.1), next to the splitting table."""
    stored = D.stored.get("level_operators")
    if not stored:
        return
    D.section("Operators inside a level", "section 34.1")
    D.w(r"A row is a level, a corepresentation $\mathcal{D}$ of $%s$ of dimension 2 or more, named by its irreps. "
        % D.sym
        + D.define("head.operators")
        + r"A row gives the irreps $\Gamma$ of $%s$ over $\mathbb{R}$ in the Hermitian operators on its space, "
          r"with their multiplicities (operators). Their labels are those of the rows of section~\ref{s:subduction}. "
          r"A quantity even under time reversal that transforms as $\Gamma$ acts inside the level once for each "
          r"copy of $\Gamma$, and one odd under time reversal once for each copy of $\Gamma \irrprod \chi$ "
          r"(CONVENTIONS.pdf, section 34.1). Each of these actions has one real constant, or a complex one when "
          r"$\Gamma$ is a complex pair. The trivial irrep occurs once in each row, and a quantity of another irrep of "
          r"the row can split the level in first order." % D.Gsym)
    rows = [["corep", "operators"]]
    for entry in stored:
        rows.append(["$%s$" % D.corep_label(D.corep_by_irrep(entry["corepresentation"])),
                     "$%s$" % r" \oplus ".join(multiple(t["multiplicity"], D.g_irrep(t["irrep"]))
                                                for t in entry["terms"])])
    D.w(r"{\small%s\begin{longtable}{@{}ll@{}}\toprule" % snake_mark(6.0, labels_width(rows, 6.0)))
    D.w(" & ".join(rows[0]) + r"\\\midrule\endhead")
    for row in rows[1:]:
        D.w(" & ".join(row) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_time_odd(D):
    """The tensor properties odd under time reversal that M allows (group.allowed_properties):
    each with its Jahn symbol, the spaces of G that it is the sum of and the irrep of G at which
    they are read (CONVENTIONS.md section 35)."""
    props = D.stored["group"].get("allowed_properties")
    if not props:
        return
    D.section("Tensors odd under time reversal", "sections 10, 13.2 and 35")
    D.w(D.define("head.name.property")
        + r"A row is a tensor property odd under time reversal that $%s$ allows, by its Jahn "
          r"symbol (name). " % D.sym
        + D.define("head.spaces")
        + r"A row gives the spaces of Cartesian tensors in which its components are read (spaces), "
          r"by their Jahn symbols in %s. " % rotation_section(D.G, "Isotypic components")
        + D.define("head.irrep", "head.properties")
        + r"A row also gives the irrep of $%s$ at which they are read and the properties in words. "
          r"The irrep is $\chi$ where the spaces are those of the tensor, and $\chi \irrprod \det$ "
          r"where they are those of the tensor without its axial factor e (CONVENTIONS.pdf, "
          r"section 35). The components that $%s$ allows are the copies of that irrep in those "
          r"spaces." % (D.Gsym, D.sym))
    rows = []
    for p in props:
        rows.append([r"$\jahn{%s}$" % JAHN[p["jahn"]],
                     r" $\oplus$ ".join(r"$\jahn{%s}$" % SPACE_JAHN[s] for s in p["spaces"]),
                     "$%s$" % D.g_irrep(p["irrep"]),
                     ", ".join(p["properties"])])
    head = ["name", "spaces", "irrep", "properties"]
    fill = fill_width([head] + rows, 3)
    D.w(r"{\small%s\begin{longtable}{@{}lll>{\RaggedRight\arraybackslash}p{\fillwidth}@{}}"
        r"\toprule" % fill)
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


def section_multipoles(D):
    """The multipoles of rank J <= 4 of each kind that M allows, by their multiplicities in the
    subduction of G (CONVENTIONS.md section 35.1)."""
    mp = D.stored["invariants"]["multipoles"]
    kinds = [(k, w) for k, w in MULTIPOLES if any(m["kind"] == k for m in mp)]
    D.section("Multipoles", "section 35.1")
    D.w(D.define("index.J") + r"A row is a rank $J$. "
        + D.define(*("head.multipole." + k.replace("-", ".") for k, _ in kinds))
        + r"A row gives the number of independent multipoles of each kind that $%s$ allows. It "
          r"is the multiplicity in $\irrJp{J}{p}$ of the trivial irrep of $%s$%s (%s)."
          % (D.sym, D.Gsym, "" if D.grey else r" for the electric kinds and of $\chi$ for the "
             r"magnetic kinds", rotation_section(D.G, r"Subduction from $\grp{O(3)}$")))
    value = {(m["kind"], m["J"]): follow(m["multiplicity"]) for m in mp}
    head = ["$J$"] + [w for _, w in kinds]
    rows = [["%d" % J] + ["%d" % value[(k, J)] for k, _ in kinds] for J in range(5)]
    D.w(r"{\small\begin{longtable}{@{}r%s@{}}\toprule" % ("r" * len(kinds)))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    D.w(spin_sentence(D, kinds))


def spin_sentence(D, kinds):
    """The sentence on the operators on a spin, after the table of the multipoles."""
    if any(k == "magnetic" for k, _ in kinds):
        return (r"The electric entries at even $J$ and the magnetic entries at odd $J$ count the "
                r"operators on a spin that $%s$ allows (CONVENTIONS.pdf, section 35.1)." % D.sym)
    return (r"The electric entries at even $J$ count the operators on a spin that $%s$ allows "
            r"(CONVENTIONS.pdf, section 35.1)." % D.sym)


# ---------------------------------------------------------------- Tensors: the couplings of a level
# The kinds of section 35.1 as the table of the couplings of a level heads them.
COUPLING_KINDS = (("electric", "E"), ("electric-toroidal", "ET"), ("magnetic-toroidal", "MT"), ("magnetic", "M"))
COUPLINGS_SPEC = "lrllllrrlrr"
# A table of couplings whose estimated width comes within this many points of the text width is set in two blocks.
COUPLINGS_SLACK = 12


def couplings_splits(splits):
    """The kinds and ranks up to 2 that split a level in first order, as the column splits sets them: each kind by its
    letters, followed by its ranks."""
    out = ["%s%s" % (w, ",".join("%d" % r for r in splits[k])) for k, w in COUPLING_KINDS if k in splits]
    return "~".join(out) if out else "---"


def couplings_rows(entries, label):
    """The rows of the table of the couplings of a level (CONVENTIONS.md section 35.2): the level and its dimension,
    the counts of the four kinds at the ranks 0 to 4, the two g numbers, the first-order splitters and the first
    ranks at which a quantity even and one odd under time reversal split the level."""
    rows = []
    for e in entries:
        p = e["properties"]
        first = p["first_rank_splitting"]
        rows.append([label(e), "%d" % e["dimension"]]
                    + ["~".join("%d" % c for c in e["rows"][k]["count"]) for k, _ in COUPLING_KINDS]
                    + ["%d" % p["operator_span"], "%d" % p["g_matrix_rank"], couplings_splits(p["splits_first_order"])]
                    + ["%d" % first[x] if x in first else "---" for x in ("even", "odd")])
    return rows


COUPLINGS_HEAD = (["level", "$d$"] + [w for _, w in COUPLING_KINDS]
                  + [r"\mbox{$\mathnormal{g}$ span}", r"\mbox{$\mathnormal{g}$ rank}", "splits", "even", "odd"])


# The estimated widths (pt, the \small font) of the characters of the cells of the table of couplings other than
# its levels: a digit, a space or a nonbreaking space, a comma, a dash of ---, an uppercase letter and the letters of
# the heads.
COUPLINGS_GLYPHS = {"~": 3.0, " ": 3.0, ",": 2.5, "-": 3.0}
COUPLINGS_DIGIT, COUPLINGS_UPPER, COUPLINGS_LOWER = 4.5, 7.5, 4.6


def couplings_cell_width(cell):
    """The estimated width (pt) of a cell of the table of couplings: a level by label_width, a number, a list of
    counts or of splitters, or a head by its characters, the g of the heads g span and g rank (each in an \\mbox,
    which keeps it on one line on the site) as a letter."""
    cell = re.sub(r"\\mbox\{(.*)\}\Z", r"\1", cell).replace(r"$\mathnormal{g}$", "g")
    if "$" in cell:
        return label_width(cell)
    return sum(COUPLINGS_GLYPHS.get(c, COUPLINGS_DIGIT if c.isdigit() else
                                    COUPLINGS_UPPER if c.isupper() else COUPLINGS_LOWER) for c in cell)


def couplings_width(rows, cols, tabcolsep):
    """The estimated width (pt) of the table of couplings on the columns `cols`."""
    table = [COUPLINGS_HEAD] + rows
    return (sum(max(couplings_cell_width(r[j]) for r in table) for j in cols)
            + 2 * tabcolsep * (len(cols) - 1))


def couplings_table(D, rows):
    """The table of the couplings of the levels: at its width when its estimate stays COUPLINGS_SLACK within the text
    width, and otherwise in two blocks of columns, the counts first, each with the column of the levels."""
    allcols = list(range(len(COUPLINGS_HEAD)))
    if couplings_width(rows, allcols, 6.0) <= TEXT_WIDTH - COUPLINGS_SLACK:
        parts = [allcols]
    else:
        parts = [[0, 1, 2, 3, 4, 5], [0, 6, 7, 8, 9, 10]]
    for cols in parts:
        D.w(r"{\small%s\begin{longtable}{@{}%s@{}}\toprule" % (snake_mark(6.0, couplings_width(rows, cols, 6.0)),
                                                               "".join(COUPLINGS_SPEC[j] for j in cols)))
        D.w(" & ".join(COUPLINGS_HEAD[j] for j in cols) + r"\\\midrule\endhead")
        for r in rows:
            D.w(" & ".join(r[j] for j in cols) + r"\\")
        D.w(r"\bottomrule\end{longtable}}")


def couplings_lead(D, levels, restrictions, parent, corep="corepresentation", rows=None, rank="J"):
    """The sentences before the table of the couplings of a level: what a row is, then the columns.  `levels` names
    the corepresentations of dimension 2 or more that the table lists, or is None when every `corep` of the group has
    dimension 1; a continuous group gives its sentence on the rows in `rows`, and in a spherical group the rank is K
    (`rank`).  The g of g span, g rank and g-matrix stays with its word: a tie in an \\mbox, a no-break span on the
    site, since a browser breaks a line after inline math even before a no-break space."""
    if rows is None:
        spins = r"the restrictions of $%s$ and $%s$ of $%s$" % (restrictions[0], restrictions[1], parent)
        if levels:
            rows = r"A row is a level of dimension $d$ at least 2: %s, then %s. " % (levels, spins)
        else:
            rows = r"Every %s of $%s$ has dimension 1, so the rows are %s. " % (corep, D.sym, spins)
    return (D.define("head.coupling.level") + rows
            + D.define(*("head.coupling." + k.replace("-", ".") for k, _ in COUPLING_KINDS))
            + r"A row gives the numbers of couplings of the level to a quantity of the electric (E), electric toroidal "
              r"(ET), magnetic toroidal (MT) and magnetic (M) kinds at the ranks $%s = 0$ to 4. " % rank
            + D.define("index.g.letter", "head.coupling.span", "head.coupling.rank")
            + r"It also gives the operator span (\mbox{$\mathnormal{g}$~span}) and the \mbox{$\mathnormal{g}$-matrix} "
              r"rank (\mbox{$\mathnormal{g}$~rank}) of its couplings of magnetic rank 1. "
            + D.define("head.coupling.splits")
            + r"The column splits lists the kinds and ranks $%s \le 2$ that split it in first order. " % rank
            + D.define("head.coupling.parity")
            + r"The columns even and odd give the least rank at which a quantity even or odd under time reversal splits "
              r"it (a dash for none up to rank 12). The record and its file of couplings hold every coupling and the "
              r"series (\texttt{level\symbol{95}couplings}, \texttt{vector\symbol{95}series}).")


def section_level_couplings(D):
    """The couplings of the levels of M (CONVENTIONS.md section 35.2): a row for each corepresentation of dimension 2
    or more, then for the restrictions of D^(1,+) and D^(2,+), and a line on the levels of dimension 1."""
    lc = D.stored.get("level_couplings")
    if not lc:
        return
    D.section("Couplings of a level", "section 35.2")
    levels = lc["levels"]
    spins = [e for e in levels if e["level"].startswith("D(")]
    big = [e for e in levels if e not in spins and e["dimension"] >= 2]
    small = [e for e in levels if e not in spins and e["dimension"] < 2]
    restrictions = [r"\irrJp{1}{+1}", r"\irrJp{2}{+1}"]
    spin_label = dict(zip([e["level"] for e in spins], restrictions))

    def label(e):
        if e in spins:
            return "$%s$" % spin_label[e["level"]]
        return "$%s$" % D.corep_label(D.corep_by_irrep(e["level"]))
    lead = r"the corepresentations of section~\ref{s:irreps}" if big else None
    D.w(couplings_lead(D, lead, restrictions, r"\grp{O(3)1'}"))
    couplings_table(D, couplings_rows(big + spins, label))
    if small:
        D.w(r"The %s %s of dimension 1 %s to a quantity only through the multipoles of section~\ref{s:multipoles}."
            % ("levels" if len(small) > 1 else "level", listed([label(e) for e in small]),
               "couple" if len(small) > 1 else "couples"))


def section_invariants(D):
    """The invariants of M: the rings of the four images by pointer, and the counts c(a, b) of the
    invariants of degree a in a polar vector even under time reversal and b in an axial vector odd
    under it (CONVENTIONS.md section 35.1)."""
    inv = D.stored["invariants"]
    D.section("Invariants", "sections 31.2 and 35.1")
    if D.outside_images():
        D.w(r"The invariant polynomials of $%s$ in one vector of a kind are those of its image of "
            r"that kind (section~\ref{s:identification}). The document of an image in the catalogue "
            r"sets them in its section Invariant polynomials (\texttt{rings}), and the catalogue has no "
            r"document of an image outside it." % D.sym)
    else:
        D.w(r"The invariant polynomials of $%s$ in one vector of a kind are those of its image of "
            r"that kind (section~\ref{s:identification}), in the section Invariant polynomials of the "
            r"image's document (\texttt{rings})." % D.sym)
    tv = inv["two_vectors"]
    counts = {(c["a"], c["b"]): c["count"] for c in tv["counts"]}
    top = max(a for a, _ in counts)
    D.w(D.define("index.degree.polar", "index.degree.axial")
        + r"A row is a degree $a$ in a polar vector even under time reversal. A row gives the "
          r"number of linearly independent invariants of degree $a$ in it and $b$ in an axial "
          r"vector odd under time reversal, for $a + b \le %d$." % (top + 1))
    head = ["$a$"] + ["$b = %d$" % b for b in range(1, top + 1)]
    rows = [["%d" % a] + ["%d" % counts[(a, b)] if (a, b) in counts else "" for b in
                          range(1, top + 1)] for a in range(1, top + 1)]
    D.w(r"{\small\begin{longtable}{@{}r%s@{}}\toprule" % ("r" * top))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    polynomials = tv["polynomials"]
    if not polynomials:
        return
    if any(len(p["basis"]) != counts[(p["a"], p["b"])] for p in polynomials):
        raise ValueError("%s: a basis of the invariants in two vectors is not of its count"
                         % D.name)
    D.w(D.define("local.component.polar", "local.component.axial")
        + r"The record holds their bases for $a + b \le %d$ (\texttt{polynomials}), in the "
          r"components $u_{x}$, $u_{y}$, $u_{z}$ of the polar vector and $v_{x}$, $v_{y}$, $v_{z}$ "
          r"of the axial vector. " % max(p["a"] + p["b"] for p in polynomials)
        + D.define("head.polynomial")
        + r"A row is an invariant of the reduced row echelon basis of its degrees "
          r"(CONVENTIONS.pdf, section 35.1). A row gives its degrees $a$ and $b$ and the invariant "
          r"(polynomial).")
    cells = [["$a$", "$b$", "polynomial"]]
    for p in polynomials:
        for basis in p["basis"]:
            cells.append(["%d" % p["a"], "%d" % p["b"], "$%s$" % D.polynomial(
                basis, symbol=two_vector_monomial, order=sorted(basis, key=monomial_key,
                                                                reverse=True))])
    # rows of monomials with exponents and subscripts, as tall as the rows of the table of irreps
    D.w(r"{\small\renewcommand{\arraystretch}{%g}%s\begin{longtable}{@{}rrl@{}}\toprule"
        % (POLYNOMIAL_STRETCH, snake_mark(6.0, labels_width(cells, 6.0))))
    D.w(" & ".join(cells[0]) + r"\\\midrule\endhead")
    for r in cells[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


POLYNOMIAL_STRETCH = 1.2


def monomial_key(key):
    """The exponents of a monomial key of two vectors, "1,0,0;0,1,0" -> (1, 0, 0, 0, 1, 0)
    (CONVENTIONS.md section 35.1)."""
    return tuple(int(x) for part in key.split(";") for x in part.split(","))


def two_vector_monomial(key):
    r"""The monomial of a key in the components u of the polar vector and v of the axial vector:
    "2,0,0;0,1,0" -> u_{x}^{2}v_{y}."""
    out = ""
    for letter, part in zip("uv", key.split(";")):
        for axis, e in zip("xyz", part.split(",")):
            e = int(e)
            if e:
                out += "%s_{%s}%s" % (letter, axis, "^{%d}" % e if e > 1 else "")
    return out


# ---------------------------------------------------------------- assembly
# The parts and their sections, in order: (part title, [(section key, function)]); a section
# without text is left out, and a part without sections.
PARTS = (
    ("The group", (("identification", L.section_identification),
                   ("elements", section_operations))),
    ("Representations", (("irreps", L.section_irreps),
                         ("character_table", L.section_character_table),
                         ("corep_matrices", section_corep_matrices),
                         ("symmetrized_powers", section_symmetrized_powers),
                         ("fusion", section_fusion), ("clebsch_gordan", section_clebsch_gordan))),
    ("Subgroups", (("subgroups", L.section_subgroups), ("subduction", L.section_subduction),
                   ("level_operators", section_level_operators))),
    ("Angular momentum", (("subduction_o3", section_subduction_parent),)),
    ("Tensors", (("time_odd", section_time_odd), ("multipoles", section_multipoles),
                 ("level_couplings", section_level_couplings), ("invariants", section_invariants))),
)


def sections(name, rec, on_section=None):
    """The sections of a document as [(key, text)] (latex.assemble), of a continuous group those of
    magnetic_continuous."""
    if rec["schema"] == names.MAGNETIC_CONTINUOUS_TAG:
        from . import magnetic_continuous
        return magnetic_continuous.sections(name, rec, on_section)
    return L.assemble(Doc(rec, name), PARTS, on_section)


# A reference to the conventions in a document: CONVENTIONS.pdf, section(s) <numbers>.
CONVENTIONS_REF = L.CONVENTIONS_REF


def link_conventions(text):
    """Each reference to the conventions linked: a section number below 20 to its heading in
    Rotation's file, one of 30 and up to its heading in this catalogue's (the files are numbered
    as one), the file name to this catalogue's."""
    def number(n):
        k = n.group(0)
        where = ROTATION_CONVENTIONS if int(k.split(".")[0]) < 20 else "../../CONVENTIONS.pdf"
        return r"\href{%s\#conv.%s}{%s}" % (where, k, k)

    def numbers(m):
        return r"\href{../../CONVENTIONS.pdf}{CONVENTIONS.pdf}, %s%s" % (
            m.group(1), re.sub(r"\d+(?:\.\d+)*", number, m.group(2)))
    return CONVENTIONS_REF.sub(numbers, text)


def title_text(group):
    r"""The title of a document: The $\grp{C_{3v}}(\grp{C_{3}})$ subgroup of $\grp{O(3)1'}$; for
    the parent itself, The group $\grp{O(3)1'}$."""
    if group == PARENT:
        return r"The group $%s$" % group
    return r"The $%s$ subgroup of $%s$" % (group, PARENT)


def title_lines(group):
    """The text of a document's title block and left running head."""
    return "\n".join([r"\fancyhead[L]{\small $" + group + "$}",
                      r"{\LARGE\sffamily\bfseries\color{parttitle}" + title_text(group) + "}"])


def body(name, rec, reports=None):
    """The text of magnetic/data/latex/<name>.tex between its contents list and \\end{document},
    its notation linted (lint.lint_document); its references to the conventions and its citations
    are not yet linked (render links them to the files)."""
    group = msym(rec["group"]["symbol"])
    return L.finish(name, sections(name, rec), title_lines(group), reports)


def preamble(group, name, subject):
    """The preamble, title block and table of contents of a document of this catalogue."""
    head = L.preamble(group, name, subject)
    return head.replace(L.title_text(group, name), title_text(group))


def render(name, rec, reports=None):
    """The text of magnetic/data/latex/<name>.tex."""
    group = msym(rec["group"]["symbol"])
    head = preamble(group, name, "Point Group Atlas magnetic record %s, schema %s"
                    % (name, rec["schema"]))
    from . import conventions
    text = conventions.link_citations(link_conventions(body(name, rec, reports)),
                                      r"\href{../../../REFERENCES.pdf\#ref.%s}{%s}")
    return "\n".join([head, text, r"\end{document}"]) + "\n"
