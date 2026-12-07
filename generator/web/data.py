r"""The data of the site: the files of each group, as index.json lists them, linked on GitHub at the
commit the site is built from; the Data box of a group's contents; the Data line under the title
of each section, which names the keys of the record that the section reads, noted while
latex.sections writes it.

A link names a file by its path in the repository (rotation/data/json/C3v.json) at the commit
(Files.ref: POINT_GROUP_ATLAS_COMMIT, as the volumes' builds set it, else the checkout's HEAD),
so that a file and its size and digest in index.json are those of the same commit; a build stops
on a file that index.json lists and the repository lacks.  A group's PDF (GROUP_PDF) opens in a
tab of its own from jsDelivr (CDN), which serves the repository's files at the commit as PDFs;
any other file of a group downloads in the background (site.js fetches it from GitHub's raw host,
RAW), its link followed when that fails.  The other PDFs, the conventions and the references, are
files of the site, copied under files/ at their repository paths (PDF_FOLDER), so that their links
to one another hold; each opens in a tab of its own."""
import copy
import hashlib
import os
import posixpath
import re
import subprocess

from .. import names
from ..formats import volume
from ..index import pointers
from .tex import attr, esc

DATA = (("json", "JSON"), ("gap", "GAP"), ("wolfram", "Wolfram Language"), ("sympy", "SymPy"))
FORMATS = {"pdf": "PDF", "markdown": "Markdown", "json": "JSON"}
# The rows of a group's Data box: the PDF first, then the record in each format, then the LaTeX.
BOX = (("pdf", "PDF"),) + DATA + (("latex", "LaTeX"),)
# The file of the subgroups of O(3) that a continuous group's document reads in place of a
# lattice of its own.
POINT_GROUPS = "point_groups"
# The folder of the site that holds the PDFs other than a group's, each at its repository path
# (files/rotation/CONVENTIONS.pdf, files/REFERENCES.pdf)
PDF_FOLDER = "files"
# A group's PDF (rotation/data/pdf/C3v.pdf), which the site links on jsDelivr at the commit (CDN),
# and does not copy.
GROUP_PDF = re.compile(r"(?:%s)/%s/[^/]+\.pdf" % ("|".join(re.escape(c) for c in names.CATALOGUES),
                                                  re.escape(names.PDF_DIR)))
# GitHub's host of the files themselves, which the site's script may fetch (site.js)
RAW = volume.REPOSITORY.replace("https://github.com/", "https://raw.githubusercontent.com/")
# jsDelivr's copy of the repository, which serves a file at a commit, <CDN>@<commit>/<path>, with
# the media type of its name: a group's PDF opens in the browser, which GitHub's raw host sends as
# a download
CDN = volume.REPOSITORY.replace("https://github.com/", "https://cdn.jsdelivr.net/gh/")
LEVELS_APART = "subduction_unitary"
BASES = "symmetry_adapted_bases"
CLEBSCH_GORDAN = "clebsch_gordan"
# The release of each catalogue that holds the bases too large for the repository (README).
RELEASES = {"rotation": ("bases", "<i>J</i> = 11, 12, \u2026, 60"),
            "double": ("double-bases", "2<i>J</i> = 23, 25, \u2026, 121")}
# The classes of groups that the lattice of each catalogue orders (README), in the Data section of
# a volume.
LATTICES = {"rotation": 'the <span class="grp">O(3)</span>-conjugacy classes of the point groups',
            "double": 'the 112 <span class="grp">Pin<sup>\u2212</sup>(3)</span>-conjugacy classes '
                      'of the double point groups'}
# What index.json gives besides the records that each record names (README, conventions
# section 18), in the Data sections and llms.txt.
INDEX_JSON = ("the size and SHA-256 digest of each file of the records, of each volume's "
              "conventions, lattice and record schemas, and of the README, the references and the "
              "license")


class Reading(dict):
    """A record, or the lattice of a document, that notes in keys[section] each top-level key
    read from it while the section current[0] is written (`label` in place of the key when
    given: the lattice)."""

    def __init__(self, data, keys, current, label=None):
        super().__init__(data)
        self.keys, self.current, self.label = keys, current, label

    def note(self, key):
        if self.current[0] is not None:
            self.keys.setdefault(self.current[0], set()).add(self.label or key)

    def __getitem__(self, key):
        self.note(key)
        return dict.__getitem__(self, key)

    def get(self, key, default=None):
        self.note(key)
        return dict.get(self, key, default)

    def __contains__(self, key):
        self.note(key)
        return dict.__contains__(self, key)

    def __deepcopy__(self, memo):
        """A deep copy that notes into the same keys: Double's documents read a copy of the
        record with its pointers written in (double_latex.resolve)."""
        copied = Reading({k: copy.deepcopy(v, memo) for k, v in dict.items(self)}, self.keys,
                         self.current, self.label)
        memo[id(self)] = copied
        return copied


def size(n):
    """A size in bytes as the Data box writes it: kB below a megabyte, else MB."""
    if n < 1000:
        return "%d B" % n
    if n < 10 ** 6:
        return "%d kB" % round(n / 1000)
    return "%.1f MB" % (n / 10 ** 6)


def schema_path(catalogue, rec):
    """The repository path of the JSON Schema of a record, from its field schema
    (point-group-atlas/group/1 for rotation/schema/group.schema.json,
    point-group-atlas/double/section/1 for double/schema/section.schema.json)."""
    return "%s/schema/%s.schema.json" % (catalogue, rec["schema"].split("/")[-2])


def commit():
    """The commit that the links name: POINT_GROUP_ATLAS_COMMIT, else the checkout's HEAD,
    else main."""
    ref = os.environ.get("POINT_GROUP_ATLAS_COMMIT")
    if ref:
        return ref
    run = subprocess.run(["git", "-C", names.ROOT, "rev-parse", "HEAD"], capture_output=True,
                         text=True)
    return run.stdout.strip() if run.returncode == 0 else "main"


def changed(ref, paths):
    """The paths, of files that the repository tracks, that differ in the checkout from the
    commit `ref` (none when git cannot tell)."""
    out = []
    for k in range(0, len(paths), 400):
        run = subprocess.run(["git", "-C", names.ROOT, "diff", "--name-only", ref, "--"]
                             + paths[k:k + 400], capture_output=True, text=True)
        if run.returncode:
            return []
        out += run.stdout.split()
    return sorted(out)


class Files:
    """The files of the groups of a build, from index.json: files[stem] = [{path, format, bytes,
    sha256}] and requires[stem], the other records that a record names; url(path), a file on
    GitHub at the commit."""

    def __init__(self, index, catalogue, stems, ref=None):
        self.cat = catalogue
        self.ref = ref or commit()
        self.files, self.requires = {}, {}
        for entry in index["records"]:
            if entry["catalogue"] == catalogue and entry["stem"] in stems:
                self.files[entry["stem"]] = entry["files"]
                self.requires[entry["stem"]] = entry["requires"]
        missing = sorted(set(stems) - set(self.files))
        if missing:
            raise SystemExit("web: index.json lists no files of %s; run the index stage"
                             % ", ".join(missing))
        # the catalogue's own files (its conventions, its lattice, its schemas), which the Data
        # section of the volume lists; index.json, point_groups.json and the schemas, which the
        # Data box of a group links
        self.catalogue = [f for c in index["catalogues"] if c["catalogue"] == catalogue
                          for f in c["files"]]
        self.extra = {"index.json", "rotation/data/%s.json" % POINT_GROUPS} | {
            f["path"] for f in self.catalogue}
        # every file of index.json with its size and digest; every PDF of the repository
        self.indexed = {f["path"]: f for f in index["files"]}
        self.indexed.update({f["path"]: f for c in index["catalogues"] for f in c["files"]})
        self.indexed.update({f["path"]: f for entry in index["records"] for f in entry["files"]})
        self.all_pdfs = sorted(p for p in self.indexed if p.endswith(".pdf"))
        self.changed = changed(self.ref, sorted(self.linked() - {"index.json"}))

    def url(self, path):
        return "%s/raw/%s/%s" % (volume.REPOSITORY, self.ref, path)

    def at(self):
        """"at commit X" of the Data sections (preview gives the sentence of a preview)."""
        return "at commit <code>%s</code>" % esc(self.ref[:8])

    def preview(self):
        """The sentence of the Data sections that says so in a preview, a build with changes that
        the commit lacks, with its leading space; "" otherwise."""
        return (" In this preview, the files have changes not yet committed, so a file from GitHub "
                "or jsDelivr may differ from the version on this site." if self.changed else "")

    @staticmethod
    def copied(path):
        """Whether the site holds a copy of the file at `path`: a PDF that is not a group's."""
        return path.endswith(".pdf") and not GROUP_PDF.fullmatch(path)

    def cdn(self, path):
        """A group's PDF on jsDelivr at the commit."""
        return "%s@%s/%s" % (CDN, self.ref, path)

    def link(self, path, label, here=None):
        """The link to the file at `path`: a PDF that the site copies, its copy, from the site
        path `here`, and a group's PDF, on jsDelivr, each in a tab of its own; any other file to
        download in the background, from the raw host."""
        if self.copied(path):
            if here is None:
                raise ValueError("web: a link to %s with no site path to start from" % path)
            href = posixpath.relpath("/" + self.address(path), "/" + here)
            return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (attr(href), label)
        if GROUP_PDF.fullmatch(path):
            return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (attr(self.cdn(path)),
                                                                            label)
        return '<a class="dl" href="%s" data-raw="%s/%s/%s" download="%s">%s</a>' % (
            self.url(path), RAW, self.ref, path, esc(path.rsplit("/", 1)[-1]), label)

    def address(self, path):
        """A file as the site names it: a PDF that the site copies by its site path, a group's PDF
        by its URL on jsDelivr, any other file by its URL on GitHub."""
        if self.copied(path):
            return "%s/%s" % (PDF_FOLDER, path)
        return self.cdn(path) if GROUP_PDF.fullmatch(path) else self.url(path)

    def pdfs(self):
        """The repository paths of the PDFs that the build copies into the site: every PDF of
        index.json but the groups' (the conventions and the references, whose links reach one
        another), whatever groups the build holds."""
        return [p for p in self.all_pdfs if self.copied(p)]

    def stale(self):
        """The linked files whose size or SHA-256 digest is not that of index.json: data
        exported, or a record changed, after the index stage ran."""
        out = []
        for path in sorted(self.linked() - {"index.json"}):
            entry = self.indexed.get(path)
            full = os.path.join(names.ROOT, *path.split("/"))
            if entry is None or not os.path.isfile(full) or "sha256" not in entry:
                continue
            with open(full, "rb") as fh:
                body = fh.read()
            if len(body) != entry["bytes"] or hashlib.sha256(body).hexdigest() != entry["sha256"]:
                out.append(path)
        return out

    def of(self, stem, fmt):
        return next(f for f in self.files[stem] if f["format"] == fmt)

    def linked(self):
        """The repository paths of every file the build links."""
        out = set(self.extra)
        for entries in self.files.values():
            out.update(f["path"] for f in entries)
        return out

    def missing(self):
        """The linked files that the repository lacks."""
        return sorted(p for p in self.linked()
                      if not os.path.isfile(os.path.join(names.ROOT, *p.split("/"))))


def keys_read(reads, key, rec):
    """The record's keys that the section `key` reads, in the record's order (its schema left
    out), and whether it reads the subgroups of O(3) of point_groups.json."""
    seen = reads.get(key, set())
    return [k for k in rec if k in seen and k != "schema"], POINT_GROUPS in seen


def data_line(files, stem, keys, point_groups):
    """The Data line of a section: the keys it reads, then the four files that hold them."""
    if not keys and not point_groups:
        return ""
    links = " · ".join(files.link(files.of(stem, fmt)["path"], label) for fmt, label in DATA)
    parts = []
    if keys:
        parts.append("%s in %s" % (", ".join("<code>%s</code>" % esc(k) for k in keys), links))
    if point_groups:
        path = "rotation/data/%s.json" % POINT_GROUPS
        parts.append('the subgroups of <span class="grp">O(3)</span> in %s'
                     % files.link(path, "%s.json" % POINT_GROUPS))
    return '<p class="data">Data: %s</p>\n' % ", and ".join(parts)


def index_text(name):
    """The sentences on index.json, the file named as `name` (its link, or its name and where it
    is)."""
    return ("The file %s gives %s. For each record it also lists the records that the record "
            "names." % (name, INDEX_JSON))


def index_sentence(files):
    """The sentences on index.json that end the Data box of a group and the Data section of a
    volume."""
    return index_text(files.link("index.json", "index.json"))


def data_box(files, stem, rec, group_link, here):
    """The Data box of a group's contents, the site path `here`: its files with their sizes, the
    files kept apart from the record, the schema, the records that it names, and index.json."""
    rows = []
    for fmt, label in BOX:
        f = files.of(stem, fmt)
        rows.append('<tr><td>%s</td><td>%s</td><td class="c-r">%s</td></tr>' % (
            label, files.link(f["path"], esc(f["path"].rsplit("/", 1)[1]), here),
            size(f["bytes"])))
    out = ['<h2 id="data">Data</h2>',
           "<p>The files are those of the repository %s: the PDF opens from jsDelivr in a tab of "
           "its own, and any other file downloads from GitHub.%s The GAP, Wolfram Language and "
           "SymPy files hold the record as one literal bound to <code>%s</code>, under the same "
           "keys as the JSON file. Under the title of each section, a line names the fields that "
           "the section reads and the files that hold them.</p>" % (
               files.at(), files.preview(), names.LITERAL[files.cat]),
           '<div class="scroll"><table class="files"><thead><tr><th>Format</th><th>File</th>'
           '<th class="c-r">Size</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(rows)]
    apart = {}
    for f in files.files[stem]:
        folder = f["path"].split("/")[-3]
        if f["format"] == "json.gz" or folder == CLEBSCH_GORDAN:
            apart.setdefault(folder, []).append(f)
    if BASES in apart:
        twice = [re.search(r"/(2?)J(\d+)\.json\.gz$", f["path"]) for f in apart[BASES]]
        what = "2<i>J</i>" if twice[0].group(1) else "<i>J</i>"
        out.append("<p>Symmetry-adapted bases for %s = %s (gzipped JSON, %s in all).</p>" % (
            what, ", ".join(files.link(f["path"], "%d" % int(m.group(2)))
                            for f, m in zip(apart[BASES], twice)),
            size(sum(f["bytes"] for f in apart[BASES]))))
    if LEVELS_APART in apart:
        out.append("<p>The states that <code>%s</code> names, kept apart from the record (gzipped "
                   "JSON): %s.</p>" % (LEVELS_APART, ", ".join(
                       '%s (%s)' % (files.link(f["path"],
                                               esc(f["path"].rsplit("/", 1)[1].split(".")[0])),
                                    size(f["bytes"]))
                       for f in apart[LEVELS_APART])))
    if CLEBSCH_GORDAN in apart:
        twice = [int(f["path"].rsplit("/", 1)[1].split(".")[0]) for f in apart[CLEBSCH_GORDAN]]
        out.append("<p>The Clebsch–Gordan coefficients are kept apart from the record (JSON, %s "
                   "in all). One file holds the coefficients of each 2<i>J</i><sub>1</sub> = "
                   "%s.</p>" % (
                       size(sum(f["bytes"] for f in apart[CLEBSCH_GORDAN])),
                       ", ".join(files.link(f["path"], "%d" % n)
                                 for f, n in zip(apart[CLEBSCH_GORDAN], twice))))
    from ..formats.latex import listed
    schema = "The schema of the record is %s" % files.link(
        schema_path(files.cat, rec), esc(schema_path(files.cat, rec).rsplit("/", 1)[1]))
    # the list leaves out the groups of a subgroup lattice, or the closed subgroups of a continuous
    # group: the records of volumes I and II name them by their classes, a magnetic record by
    # pointers, which its requires also holds
    key, what = (("subgroup_classes", "closed subgroups")
                 if rec["schema"] in (names.MAGNETIC_CONTINUOUS_TAG, names.MAGNETIC_DOUBLE_CONTINUOUS_TAG)
                 else ("subgroup_lattice", "subgroup lattice"))
    of_lattice = set(pointers(rec.get(key)))
    if of_lattice:
        of_lattice -= set(pointers([v for k, v in rec.items() if k != key]))
    requires = files.requires.get(stem, [])
    named = [r for r in requires if r not in of_lattice]
    if named:
        schema += ", and %sthe record names %s" % (
            "outside its %s " % what if len(named) < len(requires) else "",
            listed([group_link(r) for r in named]))
    out.append("<p>%s. %s</p>" % (schema, index_sentence(files)))
    return "\n".join(out)


def volume_box(files, here, pdf=None):
    """The Data section of a volume's file, the site path `here`, set as a group's Data box is:
    the volume as one PDF, a file of the site (pdf: its link, name, size in bytes and sheets;
    None in a build without it), then the catalogue's files in index.json (its conventions, its
    lattice and its schemas), the release of its larger bases, and index.json."""
    rows = []
    if pdf:
        href, name, n, _ = pdf
        rows.append('<tr><td>PDF</td><td><a href="%s" target="_blank" rel="noopener">%s</a></td>'
                    '<td class="c-r">%s</td></tr>' % (esc(href), esc(name), size(n)))
    # the PDFs first, as in a group's Data box, then the other files in the order of index.json
    for f in sorted(files.catalogue, key=lambda f: f["format"] != "pdf"):
        label = "JSON Schema" if f["path"].endswith(".schema.json") else FORMATS[f["format"]]
        rows.append('<tr><td>%s</td><td>%s</td><td class="c-r">%s</td></tr>' % (
            label, files.link(f["path"], esc(f["path"].rsplit("/", 1)[1]), here),
            size(f["bytes"])))
    lattice = next(f["path"].rsplit("/", 1)[1] for f in files.catalogue
                   if f["path"].endswith(".json") and not f["path"].endswith(".schema.json"))
    out = ['<h2 id="data">Data</h2>',
           "<p>%s those of the repository %s: a PDF is a copy on this site and opens in a tab of "
           "its own, and any other file downloads from GitHub.%s</p>" % (
               "The volume as one PDF is a file of this site. The other files are" if pdf else
               "The files are", files.at(), files.preview()),
           '<div class="scroll"><table class="files"><thead><tr><th>Format</th><th>File</th>'
           '<th class="c-r">Size</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(rows)]
    notes = []
    if pdf:
        notes.append("The volume as one PDF%s holds the conventions, the documents of its groups, "
                     "the references that it cites and the index of notation." % (
                         " (%d sheets)" % pdf[3] if pdf[3] else ""))
    if files.cat in LATTICES:
        notes.append("CONVENTIONS.pdf is CONVENTIONS.md typeset, the file <code>%s</code> holds "
                     "the lattice of %s, and the schemas are those of this volume's records."
                     % (esc(lattice), LATTICES[files.cat]))
    else:
        notes.append("CONVENTIONS.pdf is CONVENTIONS.md typeset, the file <code>%s</code> lists "
                     "the groups of this volume with their magnetic types and symbols, and the "
                     "schemas are those of this volume's records." % esc(lattice))
    notes.append("The Data section of each group lists the group's own files.")
    out.append("<p>%s</p>" % " ".join(notes))
    if files.cat not in RELEASES:
        # a magnetic catalogue holds no bases of its own: its records name those of volume I
        out.append("<p>%s</p>" % index_sentence(files))
        return "\n".join(out)
    tag, which = RELEASES[files.cat]
    out.append('<p>The symmetry-adapted bases for %s, too large for the repository, are attached '
               'to its release <a href="%s/releases/tag/%s">%s</a>, one archive for each group. '
               '%s</p>' % (which, volume.REPOSITORY, tag, tag, index_sentence(files)))
    return "\n".join(out)
