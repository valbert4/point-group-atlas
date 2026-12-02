"""The abstract_type of a finite group (rotation/CONVENTIONS.md section 2.2): GAP's StructureDescription of the group
SmallGroup(o, n) of its identifier [o, n] (gap_smallgroup_id), in the atlas's letters.

The names are read from generator/data/abstract_types.json (names.ABSTRACT_TYPES_TABLE), which a GAP run outside the
repository writes once for every identifier of the finite records of the four volumes, with the version of GAP, the
command and the letters, so that no build needs GAP.  The letters: GAP's Cm, Dm (the dihedral group of order m), Qm,
QDm, Am, Sm and 1 are written Z_m, Dih(m), Q_m, QD_m, A_m, S_m and Z_1; the products x, : and ., the sign = between two
descriptions of one group, the parentheses, SL(2,q) and GL(2,q) are kept, and so is GAP's order of the factors.  A
description is not unique to its group, and the identifier is the key: abstract_type fails on an identifier that the
table lacks, and on a name with a token that the documents do not set."""
import re

from . import names, serialize

# the tokens of a name, which the documents set (formats.typeset, double_latex, magnetic_double_latex)
TOKEN = re.compile(r"Z_\d+|Dih\(\d+\)|QD_\d+|Q_\d+|A_\d+|S_\d+|[SG]L\(2,\d+\)| x | : | \. | = |\(|\)")
_TABLE = {}


def abstract_type(gap_id):
    """The abstract_type of the finite group whose identifier is gap_id = [o, n]."""
    if not _TABLE:
        table = serialize.read_json(names.repository_path(names.ABSTRACT_TYPES_TABLE))
        for row in table["abstract_types"]:
            name = row["abstract_type"]
            if "".join(TOKEN.findall(name)) != name:
                raise ValueError("the name %r of %s has a token that the documents do not set"
                                 % (name, row["gap_smallgroup_id"]))
            _TABLE[tuple(row["gap_smallgroup_id"])] = name
    key = tuple(gap_id)
    if key not in _TABLE:
        raise KeyError("the identifier %s has no name in %s" % (list(key), names.ABSTRACT_TYPES_TABLE))
    return _TABLE[key]
