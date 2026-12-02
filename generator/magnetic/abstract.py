"""The abstract group of a magnetic record (magnetic/CONVENTIONS.md section 30.4): its abstract_type
in the notation of rotation/CONVENTIONS.md section 2.2 and its gap_smallgroup_id, and in magnetic
type II its name of condensed-matter physics in alternative_names.

The identifiers of the finite groups are GAP's IdGroup of each group built from its record, the
pairs (g, theta) of its elements multiplied as G's table and the signs multiply, computed once
(generator/data/magnetic_identification.json), and the abstract_type of a finite group is GAP's
description of its identifier (generator.abstract_types).  In magnetic type III the map that fixes
H and takes g in G \\ H to Theta g is an isomorphism of G onto M, so M has the identifier and the
type of G.  In magnetic type II, M = G x Z_2: a continuous M is written as the type of G followed
by " x Z_2".  A value equal to that of G's record is named by a pointer to it (magnetic/CONVENTIONS.md
section 30.3): both fields in magnetic type III, and the null gap_smallgroup_id of a continuous grey
group."""
from .. import abstract_types, names, serialize
from . import pointer

# The key in references.bib of the work whose name G x Z_2^T a grey group G1' also has.
SOURCE = "ChenGuLiuWen2013"
_IDS = {}


def _null(reason):
    return {"reason": reason, "value": None}


def identification(stem, grey, G_stem, G_group, table):
    """The fields abstract_type, gap_smallgroup_id and, in magnetic type II, alternative_names of
    the record `stem` over the point group G (its record's name, group block and multiplication
    table, None for a continuous G), each value equal to G's a pointer to it."""
    if table is None:
        out = {"abstract_type": G_group["abstract_type"] + (" x Z_2" if grey else ""),
               "gap_smallgroup_id": _null("continuous-group")}
    else:
        if not _IDS:
            _IDS.update(serialize.read_json(names.repository_path(
                names.MAGNETIC_IDENTIFICATION_TABLE)))
        ident = _IDS[stem]["gap_smallgroup_id"]
        if not grey and ident != G_group["gap_smallgroup_id"]:
            raise ValueError("%s: GAP's identifier %s is not that of G, %s"
                             % (stem, ident, G_group["gap_smallgroup_id"]))
        if ident[0] != len(table) * (2 if grey else 1):
            raise ValueError("%s: GAP's identifier %s is not of the order of the group"
                             % (stem, ident))
        out = {"abstract_type": abstract_types.abstract_type(ident), "gap_smallgroup_id": list(ident)}
        if not grey and out["abstract_type"] != G_group["abstract_type"]:
            raise ValueError("%s: the abstract_type %r is not that of G's record, %r"
                             % (stem, out["abstract_type"], G_group["abstract_type"]))
    for k in ("abstract_type", "gap_smallgroup_id"):
        if out[k] == G_group[k]:
            out[k] = pointer("rotation", G_stem, "/group/" + k)
    if grey:
        out["alternative_names"] = [{"source": SOURCE,
                                     "symbol": G_group["schoenflies"] + " x Z_2^T"}]
    return out
