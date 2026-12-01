"""The square of the four related groups at the right end of the bar of every file of a group (its contents and each
section): the group of volume I, its double cover in volume II, and the group with time reversal of volume III with its
double cover in volume IV, laid out as the home's square of volumes (I and II above, III and IV below).

The quartet is read from the records, so there is no table to keep:

- a point group X of volume I: X, 2X (the record of volume II whose group.cover_of is X), the grey group X1' (the record
  of volume III of magnetic type II whose group.G is X) and 2X1' (its group.preimage);
- a record of volume II, or a grey group of volume III or IV: the quartet of the X it covers or holds;
- a group X(H) of volume III of magnetic type III: X (its group.G), 2X, X(H) and 2X(H) (its group.preimage); its double
  cover in volume IV (group.cover_of names it) has the same quartet;
- a section of volume II or IV (group.section_of): the quartet of the group it is a section of.

The cell of the file's own group is filled and is not a link (aria-current="true", the current one of the set); a section
fills none.  Every other
cell links the same section of its group when that group has a file of that name, else its contents; a cell whose group
has no file in the build (another volume not built yet, a build of some --groups) is left as its symbol."""
import os
import re

from .. import names, serialize
from .tex import attr, esc

ORDER = ("rotation", "double", "magnetic", "magnetic-double")
NUMERAL = {"rotation": "I", "double": "II", "magnetic": "III", "magnetic-double": "IV"}
_GROUPS = {}
_INDEX = {}


def group(cat, stem):
    """The field group of the record `stem` of the catalogue `cat`."""
    key = (cat, stem)
    if key not in _GROUPS:
        path = names.catalogue_path(cat, "%s/%s.json" % (names.RECORDS_DIR, stem))
        _GROUPS[key] = serialize.read_json(path)["group"]
    return _GROUPS[key]


def pointer(ref):
    """("rotation", "D3h") of a pointer "rotation/D3h#" of a record."""
    cat, _, rest = ref.partition("/")
    return cat, rest.split("#", 1)[0]


def index():
    """The records of volume II by the point group they cover, and the grey groups of volume III by their G."""
    if not _INDEX:
        covers, greys = {}, {}
        for stem in names.catalogue_names("double"):
            g = group("double", stem)
            if "cover_of" in g:
                covers[pointer(g["cover_of"])[1]] = stem
        for stem in names.catalogue_names("magnetic"):
            g = group("magnetic", stem)
            if g.get("magnetic_type") == "II":
                greys[pointer(g["G"])[1]] = stem
        _INDEX["covers"], _INDEX["greys"] = covers, greys
    return _INDEX["covers"], _INDEX["greys"]


def quartet(cat, stem):
    """The four related groups of the record (cat, stem), as [(catalogue, stem)] in the order I, II, III, IV, and
    whether the record is a section (whose square fills no cell).  Raises KeyError or ValueError where the records
    give no full quartet."""
    g = group(cat, stem)
    section = "section_of" in g
    if section:
        cat, stem = pointer(g["section_of"])
        g = group(cat, stem)
    covers, greys = index()
    if cat == "magnetic-double":
        cat, stem = pointer(g["cover_of"])
        g = group(cat, stem)
    if cat == "double":
        cat, stem = pointer(g["cover_of"])
    if cat == "rotation":
        x, m = stem, greys[stem]
    elif cat == "magnetic":
        x, m = pointer(g["G"])[1], stem
    else:
        raise ValueError("no quartet for %s/%s" % (cat, stem))
    p = pointer(group("magnetic", m)["preimage"])
    cells = [("rotation", x), ("double", covers[x]), ("magnetic", m), p]
    if p[0] != "magnetic-double" or pointer(group(*p)["cover_of"]) != ("magnetic", m):
        raise ValueError("%s/%s: the preimage of magnetic/%s does not cover it" % (cat, stem, m))
    return cells, section


def square(site, cat, stem, key, symbol_of, plain, rel):
    """The square of the file of the group `stem` of the site's catalogue at section `key` (None: its contents), its
    links relative to that file: a nav.related of four cells, each in its volume's class."""
    here = "%s/%s/%s" % (cat, stem, key + "/" if key else "")
    cells, section = quartet(cat, stem)
    out = []
    for c, s in cells:
        sym = symbol_of(s, c)
        label = "Volume %s: %s" % (NUMERAL[c], plain(sym))
        if (c, s) == (cat, stem):
            out.append('<span class="cell volume-%s on" aria-current="true"><span class="vh">Volume %s: </span>%s'
                       '</span>' % (c, NUMERAL[c], sym))
            continue
        target = target_of(site, c, s, key)
        if target is None:
            site.unlinked_cells += 1
            out.append('<span class="cell volume-%s" title="%s">%s</span>' % (c, attr(label), sym))
        else:
            out.append('<a class="cell volume-%s" href="%s" aria-label="%s">%s</a>'
                       % (c, attr(rel(here, target)), attr(label), sym))
    return '<nav class="related" aria-label="related groups">%s</nav>' % "".join(out)


def target_of(site, c, s, key):
    """The site path that the cell of the group (c, s) opens: its section `key` when it has a file of that name, else
    its contents; None when the build holds neither."""
    contents = "%s/%s/" % (c, s)
    if c == site.cat:
        if s not in site.built:
            return None
        return contents + key + "/" if key and key in site.keys.get(s, ()) else contents
    if key and site.exists(contents + key + "/"):
        return contents + key + "/"
    return contents if site.exists(contents) else None


# ---------------------------------------------------------------- the condition of a build
NAV = re.compile(r'<nav class="related" aria-label="related groups">(.*?)</nav>', re.S)
CELL = re.compile(r'<(a|span) class="cell volume-([a-z-]+)( on)?"')


def faults(out, files, catalogue, built, file_of):
    """Every file of a group of the build (its contents and each section) has one square, of four cells in the order of
    the volumes, exactly one filled (the file's own group, in its volume's class, not a link) and none on a section;
    every other file has none.  unresolved() follows the links."""
    found = []
    for path in files:
        parts = path.strip("/").split("/")
        own = (len(parts) in (2, 3) and parts[0] == catalogue and parts[1] in built and path.endswith("/"))
        with open(file_of(out, path), encoding="utf-8") as fh:
            text = fh.read()
        navs = NAV.findall(text)
        where = path or "index.html"
        if not own:
            if navs:
                found.append("%s: a square of related groups on a file of no group" % where)
            continue
        if len(navs) != 1:
            found.append("%s: %d squares of related groups" % (where, len(navs)))
            continue
        cells = CELL.findall(navs[0])
        if [c for _, c, _ in cells] != list(ORDER):
            found.append("%s: the cells of the square are %s" % (where, [c for _, c, _ in cells]))
            continue
        filled = [(tag, c) for tag, c, on in cells if on]
        section = "section_of" in group(catalogue, parts[1])
        if section and filled:
            found.append("%s: a section with a filled cell" % where)
        if not section and filled != [("span", catalogue)]:
            found.append("%s: the filled cells are %s" % (where, filled))
        if navs[0].count('aria-current="true"') != len(filled):
            found.append("%s: aria-current on %d cells" % (where, navs[0].count('aria-current="true"')))
    return found


def census():
    """The quartet of every record of the four volumes: {(catalogue, stem): cells or the error}."""
    out = {}
    for cat in ORDER:
        for stem in names.catalogue_names(cat):
            try:
                out[(cat, stem)] = quartet(cat, stem)
            except (KeyError, ValueError, OSError) as e:
                out[(cat, stem)] = e
    return out


if __name__ == "__main__":
    import collections
    result = census()
    kinds = collections.Counter()
    for (cat, stem), q in result.items():
        if isinstance(q, Exception):
            print("NO QUARTET %s/%s: %r" % (cat, stem, q))
            kinds[cat, "none"] += 1
            continue
        cells, section = q
        missing = [c for c in cells if not os.path.isfile(names.catalogue_path(
            c[0], "%s/%s.json" % (names.RECORDS_DIR, c[1])))]
        if missing:
            print("MISSING %s/%s: %s" % (cat, stem, missing))
        if not section and (cat, stem) not in cells:
            print("NOT ITS OWN %s/%s: %s" % (cat, stem, cells))
        kinds[cat, "section" if section else "full"] += 1
    for k in sorted(kinds):
        print(k, kinds[k])
    quartets = {tuple(q[0]) for q in result.values() if not isinstance(q, Exception)}
    print("distinct quartets", len(quartets))
