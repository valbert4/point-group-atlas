"""data/magnetic_double_groups.json: the records of the catalogue magnetic-double (magnetic-double/CONVENTIONS.md section
40.6), as data/magnetic_groups.json lists those of Magnetic.

One entry for each record, in the catalogue's order: its id (the record's name), its kind (preimage or section), its
magnetic type, its symbols and the record of Magnetic that it covers or that is its image (M); a preimage also has the
records of 2G and 2H of Double and, for a finite group, the node of 2H in the lattice of 2G, and a section the preimage it
lies in.  The preimages of the groups of magnetic type I are the double point groups, named by a pointer to their list.  A
preimage or a section whose M is an alias of data/magnetic_groups.json has the class of another record, and `aliases`
maps it to that record (a section of the second class to the second class, b kept).  The counts give the records, the
classes (the records that are no alias), the preimages of each magnetic type and the sections, as the file of Magnetic
counts its records and classes."""
from .. import names, serialize
from . import pointer

PATH = "data/magnetic_double_groups.json"


def stem(p):
    return p.split("#")[0].split("/")[1]


def build():
    mag = serialize.read_json(names.catalogue_path("magnetic", "data/magnetic_groups.json"))
    alias = mag["aliases"]
    entries, aliases = [], {}
    counts = {"records": 0, "magnetic_type_II": 0, "magnetic_type_III": 0, "sections": 0}
    for s in names.catalogue_names():
        rec = serialize.read_json(names.record_path(s))
        g = rec["group"]
        if rec["schema"] == names.MAGNETIC_DOUBLE_SECTION_TAG:
            e = {"id": s, "kind": "section", "magnetic_type": g["magnetic_type"], "symbol": g["symbol"],
                 "hermann_mauguin": g["hermann_mauguin"], "M": stem(g["image"]), "section_of": stem(g["section_of"])}
            counts["sections"] += 1
            m = stem(g["image"])
            if m in alias:
                aliases[s] = alias[m] + s[len(m):]
        else:
            e = {"id": s, "kind": "preimage", "magnetic_type": g["magnetic_type"], "symbol": g["symbol"],
                 "hermann_mauguin": g["hermann_mauguin"], "M": stem(g["cover_of"]), "G": stem(g["G"])}
            if "H" in g:
                e["H"] = stem(g["H"])
                if "node" in g:
                    e["node"] = g["node"]
            counts["magnetic_type_" + g["magnetic_type"]] += 1
            m = stem(g["cover_of"])
            if m in alias:
                aliases[s] = "2" + alias[m]
        counts["records"] += 1
        entries.append(e)
    counts["classes"] = len({aliases.get(e["id"], e["id"]) for e in entries})
    for a, b in aliases.items():
        if b not in names.catalogue_names() or b in aliases:
            raise AssertionError("the alias %s names %s, which is no record of a class" % (a, b))
    return {"schema": names.MAGNETIC_DOUBLE_GROUPS_TAG, "records": entries,
            "magnetic_type_I": pointer("double", "double_groups", ""), "aliases": aliases, "counts": counts}


def write():
    serialize.write_json(names.path(PATH), build())
