r"""The invariants in two vectors in the documents.  Volume III's section Invariants sets those of each of the ten pairs
of the four kinds of vectors (magnetic/CONVENTIONS.md section 35.1: two_vectors and vector_pairs), and volume I's
section Invariants in two vectors those of its three pairs, polar and axial (rotation/CONVENTIONS.md section 13.5).
One lead paragraph says what the tables are.  Then each pair is a paragraph headed by the Jahn symbols of its kinds,
with a sentence that names the kinds and an example quantity of each.  It holds the table of the counts by the degrees
a and b and the table of the reduced row echelon bases for a + b <= 4, as volume III set its one pair before.

A pair whose two tables are those of a pair set earlier for another group, in volume I or before in the same volume,
is set as one line that names that pair and links to the document that sets it (the maintainer's ruling: a table
identical to one set earlier is a one-line pointer to it).  Earlier is in the order of the volumes:
volume I in the order of its volume (volume.order), then volume III in the order of its catalogue, and in a document
its pairs in their order; the first setting of each pair of tables is first_printings'.  The records of volume III point to volume I's equal values (magnetic/invariants.py,
point_to_volume_one): the tables follow the pointers (resolved)."""
import hashlib
import json

from .. import names, serialize
from .typeset import grp, labels_width, rotation_linked, snake_mark

# The kinds of vectors: the Jahn symbol, the kind's words, its time parity (None without time reversal), an example
# quantity and its plural.
KINDS = {
    "polar": ("V", "polar", None, "an electric field", "electric fields"),
    "axial": ("eV", "axial", None, "a magnetic field", "magnetic fields"),
    "polar_even": ("V", "polar", "even", "an electric field", "electric fields"),
    "polar_odd": ("aV", "polar", "odd", "a wave vector", "wave vectors"),
    "axial_even": ("eV", "axial", "even", "a ferroaxial rotation", "ferroaxial rotations"),
    "axial_odd": ("aeV", "axial", "odd", "a magnetic field", "magnetic fields"),
}
# The rows of a table of polynomials, of monomials with exponents and subscripts, as tall as the rows of the table of
# irreps.
POLYNOMIAL_STRETCH = 1.2


def monomial_key(key):
    """The exponents of a monomial key of two vectors, "1,0,0;0,1,0" -> (1, 0, 0, 0, 1, 0) (CONVENTIONS.md section
    35.1)."""
    return tuple(int(x) for part in key.split(";") for x in part.split(","))


def two_vector_monomial(key):
    r"""The monomial of a key in the components u of the first vector and v of the second: "2,0,0;0,1,0" ->
    u_{x}^{2}v_{y}."""
    out = ""
    for letter, part in zip("uv", key.split(";")):
        for axis, e in zip("xyz", part.split(",")):
            e = int(e)
            if e:
                out += "%s_{%s}%s" % (letter, axis, "^{%d}" % e if e > 1 else "")
    return out


def heading(kinds):
    """The run-in heading of a pair: the Jahn symbols of its kinds."""
    return r"\paragraph{$\jahn{%s}$ and $\jahn{%s}$.}" % (KINDS[kinds[0]][0], KINDS[kinds[1]][0])


def legend(kinds):
    """The sentence that names the two kinds of a pair, with an example quantity of each."""
    (_, w1, t1, ex1, pl1), (_, w2, t2, ex2, _) = KINDS[kinds[0]], KINDS[kinds[1]]
    if kinds[0] == kinds[1]:
        what = "two %s vectors%s, such as two %s" % (w1, " %s under time reversal" % t1 if t1 else "", pl1)
    else:
        first = "a%s %s vector%s, such as %s" % ("n" if w1[0] in "aeiou" else "", w1,
                                                " %s under time reversal" % t1 if t1 else "", ex1)
        second = "a%s %s vector%s, such as %s" % ("n" if w2[0] in "aeiou" else "", w2,
                                                 " %s under it" % t2 if t2 else "", ex2)
        what = "%s, and %s" % (first, second)
    return "The vectors are %s." % what


# The records of the degrees and of the components (the registries of volume III, magnetic_notation, and of volume I,
# notation): those of a document's section of the pairs.
SYMBOLS = {"invariants": ("index.degree.polar", "index.degree.axial", "local.component.polar", "local.component.axial"),
           "vector_pairs": ("index.degree.first", "index.degree.second", "local.component.first",
                            "local.component.second")}


# The sentence of the lead of a document with a pair whose tables were set for another group (pairs), by volume.
REPRINTS = {"rotation": r"A pair with the tables of a pair set earlier for another group names that pair in their "
                        r"place.",
            "magnetic": r"A pair with the tables of a pair set earlier for another group, in volume I or before in this "
                        r"volume, names that pair in their place."}


def lead(D, what, fields, entries):
    """The paragraph before the pairs: `what` pairs follow (the section's Conventions line cites the sections that
    define them), then what the two tables of a pair are, `fields` the record's fields of the pairs, and, when a pair
    of `entries` prints as a pointer to another group's tables, that it does."""
    degrees, components = SYMBOLS[D.key][:2], SYMBOLS[D.key][2:]
    # a document of volume III names its group by its symbol, one of volume I as G, which the document's own symbol
    # replaces (latex.own_symbol)
    group = getattr(D, "sym", None) or r"\grp{G}"
    return (r"The invariants of $%s$ in two vectors follow for each of %s, two vectors of one kind included. A pair is "
            r"headed by the Jahn symbols of its kinds, that of the first vector first. " % (group, what)
            + D.define(*degrees)
            + r"A row of its first table is a degree $a$ in the first vector. A row gives the number of linearly "
              r"independent invariants of degree $a$ in it and $b$ in the second vector, for $a + b \le 6$. "
            + D.define(*components)
            + r"The record holds their bases for $a + b \le 4$ (%s), in the components $u_{x}$, $u_{y}$, $u_{z}$ of "
              r"the first vector and $v_{x}$, $v_{y}$, $v_{z}$ of the second. " % fields
            + D.define("head.polynomial")
            + r"A row of the second table is an invariant of the reduced row echelon basis of its degrees. A row gives "
              r"its degrees $a$ and $b$ and the invariant (polynomial)."
            + (" " + REPRINTS[D.catalogue] if reprinted(D, entries) else ""))


def counts_table(D, block):
    """The counts c(a, b) of a pair, a row for each a and a column for each b, for a + b <= 6."""
    counts = {(c["a"], c["b"]): c["count"] for c in block["counts"]}
    top = max(a for a, _ in counts)
    head = ["$a$"] + ["$b = %d$" % b for b in range(1, top + 1)]
    rows = [["%d" % a] + ["%d" % counts[(a, b)] if (a, b) in counts else "" for b in range(1, top + 1)]
            for a in range(1, top + 1)]
    D.w(r"{\small\begin{longtable}{@{}r%s@{}}\toprule" % ("r" * top))
    D.w(" & ".join(head) + r"\\\midrule\endhead")
    for r in rows:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")
    return counts


def polynomials_table(D, block, counts):
    """The reduced row echelon bases of a pair for a + b <= 4, a row for each invariant."""
    polynomials = block["polynomials"]
    if any(len(p["basis"]) != counts[(p["a"], p["b"])] for p in polynomials):
        raise ValueError("%s: a basis of the invariants in two vectors is not of its count" % D.name)
    cells = [["$a$", "$b$", "polynomial"]]
    for p in polynomials:
        for basis in p["basis"]:
            cells.append(["%d" % p["a"], "%d" % p["b"], "$%s$" % D.polynomial(
                basis, symbol=two_vector_monomial, order=sorted(basis, key=monomial_key, reverse=True))])
    if len(cells) == 1:
        return
    D.w(r"{\small\renewcommand{\arraystretch}{%g}%s\begin{longtable}{@{}rrl@{}}\toprule"
        % (POLYNOMIAL_STRETCH, snake_mark(6.0, labels_width(cells, 6.0))))
    D.w(" & ".join(cells[0]) + r"\\\midrule\endhead")
    for r in cells[1:]:
        D.w(" & ".join(r) + r"\\")
    D.w(r"\bottomrule\end{longtable}}")


# The title of the section that prints the pairs in a document of each volume.
SECTION = {"rotation": "Invariants in two vectors", "magnetic": "Invariants"}


def pairs(D, entries):
    """The paragraphs of the pairs, in order: `entries` are (kinds, block), the blocks with their pointers followed.  A
    pair whose tables were set first for another group names them (pointer_line) in their place."""
    first = first_printings(D.catalogue)
    for kinds, block in entries:
        D.w(heading(kinds))
        owner = first.get(key(block))
        if owner and owner[:2] != (D.catalogue, D.name):
            D.w(legend(kinds) + " " + pointer_line(D, owner))
            continue
        D.w(legend(kinds))
        polynomials_table(D, block, counts_table(D, block))


def reprinted(D, entries):
    """Whether a pair of the document prints as a pointer to the tables of another group (pairs)."""
    first = first_printings(D.catalogue)
    return any((first.get(key(b)) or (D.catalogue, D.name))[:2] != (D.catalogue, D.name) for _, b in entries)


def pointer_line(D, owner):
    """The line of a pair whose tables were set first for the pair `owner` (first_printings) of another group: that
    pair by the Jahn symbols of its kinds, its group linked to its document, and the section that prints it."""
    cat, stem, kinds, symbol = owner
    if cat == D.catalogue:
        group = r"\href{%s.pdf}{$%s$}" % (stem, symbol)
    else:
        group = rotation_linked(stem) + " in volume I"
    return (r"The tables of the pair are those of the pair $\jahn{%s}$ and $\jahn{%s}$ of %s, in the section %s of its "
            r"document." % (KINDS[kinds[0]][0], KINDS[kinds[1]][0], group, SECTION[cat]))


def magnetic_entries(inv):
    """The ten pairs of a record of volume III in the order of invariants.PAIRS: two_vectors in its place among those
    of vector_pairs, each with its pointers followed (resolved)."""
    from ..magnetic import invariants as INV
    have = {tuple(b["kinds"]): b for b in [inv["two_vectors"]] + inv["vector_pairs"]}
    if sorted(have) != sorted(INV.PAIRS) or len(inv["vector_pairs"]) != len(INV.OTHER_PAIRS):
        raise ValueError("the pairs of the record are not the ten pairs of kinds")
    return [(p, resolved(have[p])) for p in INV.PAIRS]


def point_entries(inv):
    """The three pairs of a record of volume I, in their order."""
    return [(tuple(b["kinds"]), b) for b in inv["vector_pairs"]]


# ---------------------------------------------------------------- pointers and first printings
def follow(pointer):
    """The value that a pointer of the two-vector fields of volume III names in a record of volume I,
    "rotation/<G>#/invariants/vector_pairs/<i>/..." (magnetic/invariants.py, point_group_pairs)."""
    from ..magnetic import invariants as INV
    head, path = pointer.split("#", 1)
    catalogue, stem = head.split("/")
    if catalogue != "rotation" or not path.startswith("/invariants/vector_pairs/"):
        raise ValueError("a pointer of the two-vector fields to %s" % pointer)
    v = INV.point_group_pairs(stem)
    for t in path.split("/")[1:]:
        v = v[int(t)] if isinstance(v, list) else v[t]
    return v


def resolved(block):
    """A pair with its pointers followed."""
    from ..magnetic import invariants as INV
    return INV.resolved(block, follow)


def key(block):
    """The identity of a pair's two tables: its counts and its polynomials, the pointers followed."""
    return hashlib.sha256(json.dumps([block["counts"], block["polynomials"]], sort_keys=True).encode()).hexdigest()


_FIRST = {}


def first_printings(catalogue):
    """{key of a pair's tables: (catalogue, stem, kinds, the group's symbol in math)}: the first printing of each pair
    of tables, in volume I (catalogue "rotation") or in volumes I and III ("magnetic"): volume I in the order of its
    volume, then volume III in the order of its catalogue, the pairs of a record in their order."""
    if catalogue not in _FIRST:
        from ..magnetic import invariants as INV
        from . import volume
        if catalogue == "rotation":
            out = {}
            for stem in volume.order():
                for kinds, block in point_entries(INV.point_group_pairs(stem)["invariants"]):
                    out.setdefault(key(block), ("rotation", stem, kinds, grp(names.schoenflies_of(stem))))
        elif catalogue == "magnetic":
            from .magnetic_latex import msym
            out = dict(first_printings("rotation"))
            for stem in names.MAGNETIC_NAMES:
                rec = serialize.read_json(names.catalogue_path("magnetic", "%s/%s.json" % (names.RECORDS_DIR, stem)))
                for kinds, block in magnetic_entries(rec["invariants"]):
                    out.setdefault(key(block), ("magnetic", stem, kinds, msym(rec["group"]["symbol"])))
        else:
            raise ValueError("no pairs in the catalogue %s" % catalogue)
        _FIRST[catalogue] = out
    return _FIRST[catalogue]
