"""The line on the home: the bank quotes.json, of which one line stands under the volumes, chosen in
the reader's browser and never by the build, so that two builds give the same files.

The home holds every line of the bank that is not held, in the bank's order, each a figure of the
block div.lines (block).  The stylesheet shows the first (site.css, RULES), which is what a reader
without scripts sees; the script after the block (SCRIPT) shows in its place a line chosen at
random, each with the same chance and never the one shown last in the same tab (sessionStorage), or
the line that the address names, #line=<id>.  Print shows none.

Under a quotation stands the label of its work, linked to the references, and the group it is
about (about); under an epigraph of a kingdom of the Error Correction Zoo the Zoo's attribution and
a link to the kingdom; under a line of the atlas itself the section of the conventions that it
restates (to).  The lines of a verse, separated by slashes in the bank, are set one to a row.

faults() holds the bank and the home of a build to condition 8."""
import html
import json
import os
import re
import subprocess

from .. import names
from ..formats import conventions

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, "quotes.json")
TAG = "point-group-atlas/web/quotes/1"
KINDS = ("quotation", "epigraph", "atlas")
TONES = ("useful", "light")
FIELDS = ("id", "kind", "tone", "text", "ref", "at", "about", "to", "hold", "by", "via", "place")
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)+")
# plain words: no markup, no symbol of TeX, no tab or line break, no double space
NOT_PLAIN = re.compile(r"[<>$\\\n\t_^{}]|  ")
VIA = re.compile(r"(?:kingdom|domain)/[A-Za-z0-9_-]+")
TO = re.compile(r"conventions (\d+)((?:\.\d+)?)")
HEADING = re.compile(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", re.M)
ZOO = "https://errorcorrectionzoo.org/"
REFERENCES_LINK = '<p class="refs"><a href="references/">References</a></p>'
# the block in the home, its figures and its script, right above the link to the references
BLOCK = re.compile(r'<div class="lines">\n(.*?)\n</div>\n<script>\n(.*?)</script>\n'
                   + re.escape(REFERENCES_LINK), re.S)
FIGURE = re.compile(r'<figure class="(line|line own)" id="line\.([^"]*)">(.*?)</figure>', re.S)

# The script after the block: the line that #line=<id> names, else one chosen at random among the
# lines other than the one shown last in this tab, each with the same chance; that line gets the
# class on and the block the class js, which the stylesheet reads.  A script that stops before the
# block has the class js leaves the first line shown.
SCRIPT = """<script>
(function () {
  var box = document.currentScript.previousElementSibling, all = box.children, n = all.length;
  var asked = /^#line=(.+)$/.exec(location.hash), last = null, k = -1, skip = -1, i;
  try { last = sessionStorage.getItem("atlas-line"); } catch (e) {}
  for (i = 0; i < n; i++) {
    if (asked && all[i].id === "line." + asked[1]) k = i;
    if (all[i].id === last && n > 1) skip = i;
  }
  if (k < 0 && n > 0) {
    k = Math.floor(Math.random() * (skip < 0 ? n : n - 1));
    if (skip >= 0 && k >= skip) k++;
  }
  if (k < 0) return;
  all[k].className += " on"; box.className += " js";
  try { sessionStorage.setItem("atlas-line", all[k].id); } catch (e) {}
})();
</script>"""

# The rules of site.css that show one line: none of the block's figures but the first while the
# block lacks the class js, and then the figure of the class on; none in print.
RULES = (".lines > .line { display: none; margin: 0; }",
         ".lines:not(.js) > .line:first-child, .lines.js > .line.on { display: block; }",
         "@media print { .lines { display: none; } }")

# The script of the block run under node on stubs of the document, the address, sessionStorage and
# Math.random, once for each case of the job read from the standard input; for each case it writes
# the ids of the figures of the class on, whether the block has the class js, and what
# sessionStorage keeps.
RUNNER = """
const job = JSON.parse(require("fs").readFileSync(0, "utf8"));
const runs = job.cases.map((c) => {
  const all = job.ids.map((id) => ({id: "line." + id, className: "line"}));
  const box = {className: "lines", children: all};
  const kept = c.last === null ? {} : {"atlas-line": c.last};
  const storage = {getItem: (k) => (k in kept ? kept[k] : null),
                   setItem: (k, v) => { kept[k] = String(v); }};
  const math = Object.create(Math);
  math.random = () => c.random;
  new Function("document", "location", "sessionStorage", "Math", job.script)(
    {currentScript: {previousElementSibling: box}}, {hash: c.hash}, storage, math);
  return {on: all.filter((x) => x.className.split(" ").indexOf("on") >= 0).map((x) => x.id),
          js: box.className.split(" ").indexOf("js") >= 0, kept: kept["atlas-line"] || null};
});
process.stdout.write(JSON.stringify(runs));
"""


def esc(text):
    return html.escape(text, quote=False)


def bank():
    with open(BANK, encoding="utf-8") as fh:
        return json.load(fh)


def shown(data):
    """The lines of the bank that the home holds: those not held, in the bank's order."""
    return [x for x in data["lines"] if "hold" not in x]


def about_path(x):
    """The site path of the group that a quotation is about ("rotation/Ih": rotation/Ih/), None
    when no record has that name."""
    cat, _, stem = x["about"].partition("/")
    if (cat not in names.CATALOGUES or not re.fullmatch(r"[A-Za-z0-9-]+", stem)
            or not os.path.isfile(names.catalogue_path(cat, "%s/%s.json" % (names.RECORDS_DIR,
                                                                              stem)))):
        return None
    return "%s/%s/" % (cat, stem)


def to_target(x):
    """The section of the conventions that a line of the atlas restates ("conventions 4.1"): the
    site path of its file, its anchor and its number (rotation/conventions/4/, conv.4.1, 4.1), in
    the volume whose file of conventions holds it; None when that file has no such section."""
    from .site import conventions_catalogue
    m = TO.fullmatch(x["to"])
    if m is None:
        return None
    top, number = m.group(1), m.group(1) + m.group(2)
    cat = conventions_catalogue(top, names.CATALOGUES[-1])
    with open(names.catalogue_path(cat, "CONVENTIONS.md"), encoding="utf-8") as fh:
        if number not in HEADING.findall(fh.read()):
            return None
    return "%s/conventions/%s/" % (cat, top), "conv." + number, number


def caption(x, exists):
    """The caption of a line ("" for a line of the atlas without `to`); a group or a section of the
    conventions is linked where DIR holds its file (`exists`), else named in plain text."""
    from .site import symbol_of
    if x["kind"] == "quotation":
        cap = '<a href="references/#ref.%s">[%s]</a>' % (html.escape(x["ref"]), esc(x["ref"]))
        if "about" in x:
            path = about_path(x)
            if path is None:
                return cap + ", on " + esc(x["about"])
            cat, _, stem = x["about"].partition("/")
            name = symbol_of(stem, cat)
            cap += ", on " + ('<a href="%s">%s</a>' % (path, name) if exists(path) else name)
        return cap
    if x["kind"] == "epigraph":
        cap = '<a href="%s%s">Error Correction Zoo, %s</a>' % (ZOO, html.escape(x["via"]),
                                                               esc(x["place"]))
        return (esc(x["by"]) + " &middot; " + cap) if "by" in x else cap
    if "to" not in x:
        return ""
    target = to_target(x)
    if target is None:
        return esc(x["to"])
    path, anchor, number = target
    words = "Conventions, section %s" % number
    return '<a href="%s#%s">%s</a>' % (path, anchor, words) if exists(path) else words


def block(exists):
    """The block of the home with the script after it, and a line break; "" when the bank shows no
    line.  `exists` (Site.exists) tells whether DIR holds the file of a site path."""
    out = []
    for x in shown(bank()):
        text, cap = esc(x["text"]), caption(x, exists)
        if x["kind"] == "atlas":
            out.append('<figure class="line own" id="line.%s"><p>%s</p>%s</figure>' % (
                x["id"], text, "<figcaption>%s</figcaption>" % cap if cap else ""))
            continue
        if x["kind"] == "epigraph":
            # a verse: one line to a row
            text = text.replace(" / ", "<br>")
        out.append('<figure class="line" id="line.%s"><blockquote><p>%s</p></blockquote>'
                   '<figcaption>%s</figcaption></figure>' % (x["id"], text, cap))
    if not out:
        return ""
    return '<div class="lines">\n%s\n</div>\n%s\n' % ("\n".join(out), SCRIPT)


# ---------------------------------------------------------------- condition 8
def faults(out, node="node"):
    """Condition 8, the line on the home: the bank is well formed (well_formed); the home of DIR
    holds the block once, under the volumes and above the link to the references, with every line
    that is not held, in order, linking the group of `about` and the section of `to` where DIR
    holds their files (in_home; unresolved() follows the links, and an epigraph's link leaves the
    site); the stylesheet shows the first line while no script has run (RULES); and the script, as
    the home holds it, shows exactly one line, the one that #line=<id> names, and else each line
    but the one shown last with the same chance (by_script, under node).  Gives a line for each
    fault."""
    try:
        data = bank()
    except (OSError, ValueError) as e:
        return ["quotes.json cannot be read: %s" % e]
    found = well_formed(data)
    if found:
        return found
    path = os.path.join(out, "index.html")
    if not os.path.isfile(path):
        return ["index.html: no home"]
    with open(path, encoding="utf-8") as fh:
        home = fh.read()
    m = BLOCK.search(home)
    if (m is None or home.count('<div class="lines">') != 1
            or not 0 <= home.find('<div class="square">') < m.start()):
        return ["index.html: the block of the line on the home is not there once, with its "
                "script, under the volumes and above the link to the references"]
    lines = shown(data)
    found = in_home(out, lines, m.group(1))
    with open(os.path.join(out, "static", "site.css"), encoding="utf-8") as fh:
        css = fh.read()
    found += ["static/site.css: no rule %s" % rule for rule in RULES if rule not in css]
    if found:
        return found
    return by_script(m.group(2), [x["id"] for x in lines], node)


def well_formed(data):
    """The faults of the bank: its schema and note; each line's id (well formed, not repeated),
    fields, kind and tone; its text, plain words of 20 to 320 characters; a quotation's ref, a label
    of REFERENCES.md (conventions.citation_labels, the labels of the build's references), and its
    sheet (at); an epigraph's kingdom (via) and its name (place); and that `about` names a record
    and `to` a section of the conventions."""
    found = []
    if data.get("schema") != TAG:
        found.append("quotes.json: the schema is not %s" % TAG)
    if not isinstance(data.get("note"), str) or not data["note"].strip():
        found.append("quotes.json: no note")
    lines = data.get("lines")
    if not isinstance(lines, list) or not lines:
        return found + ["quotes.json: no lines"]
    labels = set(conventions.citation_labels())
    ids = set()
    for x in lines:
        if not isinstance(x, dict) or not all(isinstance(v, str) for v in x.values()):
            found.append("quotes.json: a line that is not an object of strings: %r" % (x,))
            continue
        i = x.get("id", "")
        where = "quotes.json, %s" % (i or "a line without id")
        if not ID.fullmatch(i) or i in ids:
            found.append("%s: the id is not well formed, or repeats" % where)
        ids.add(i)
        kind, text = x.get("kind"), x.get("text", "")
        extra = sorted(set(x) - set(FIELDS))
        if extra:
            found.append("%s: fields of no line: %s" % (where, ", ".join(extra)))
        if kind not in KINDS or x.get("tone") not in TONES:
            found.append("%s: the kind or the tone is none of the bank's" % where)
        if not 20 <= len(text) <= 320:
            found.append("%s: a text of %d characters" % (where, len(text)))
        if NOT_PLAIN.search(text) or text != text.strip():
            found.append("%s: markup or a stray space in the text" % where)
        if kind == "quotation":
            if not x.get("ref") or not x.get("at"):
                found.append("%s: a quotation without ref or at" % where)
            elif x["ref"] not in labels:
                found.append("%s: the label [%s] is not in REFERENCES.md" % (where, x["ref"]))
        elif "ref" in x or "at" in x:
            found.append("%s: ref or at outside a quotation" % where)
        if kind == "epigraph":
            if not VIA.fullmatch(x.get("via", "")) or not x.get("place"):
                found.append("%s: an epigraph without via or place" % where)
        elif {"by", "via", "place"} & set(x):
            found.append("%s: by, via or place outside an epigraph" % where)
        if "about" in x and (kind != "quotation" or about_path(x) is None):
            found.append("%s: about %s is no record of a quotation" % (where, x["about"]))
        if "to" in x and (kind != "atlas" or to_target(x) is None):
            found.append("%s: to %s is no section of the conventions" % (where, x["to"]))
    return found


def in_home(out, lines, figures_html):
    """The faults of the figures of the block in the home of DIR against the lines of the bank:
    their ids in order, their texts, the form of their kind, and their captions with the links that
    DIR holds."""
    figures = FIGURE.findall(figures_html)
    if len(figures) != figures_html.count("<figure"):
        return ["index.html: a figure of the block of another form"]
    found = []
    ids, home_ids = [x["id"] for x in lines], [f[1] for f in figures]
    found += ["index.html: the line %s of the bank is missing" % i
              for i in ids if i not in home_ids]
    found += ["index.html: the line %s is no line of the bank that is shown" % i
              for i in home_ids if i not in ids]
    if not found and home_ids != ids:
        found.append("index.html: the lines are not in the bank's order")
    if found:
        return found

    def exists(site_path):
        return os.path.isfile(os.path.join(out, *site_path.split("/"), "index.html"))
    for x, (cls, i, inner) in zip(lines, figures):
        body, _, cap = inner.partition("<figcaption>")
        words = html.unescape(re.sub(r"<[^>]*>", "", body.replace("<br>", " / ")))
        if words != x["text"]:
            found.append("index.html: the text of the line %s is not the bank's" % i)
        if ((cls == "line own") != (x["kind"] == "atlas")
                or (x["kind"] != "atlas") != body.startswith("<blockquote><p>")):
            found.append("index.html: the line %s is not set as a line of its kind" % i)
        wanted = []
        if x["kind"] == "quotation":
            wanted.append('<a href="references/#ref.%s">[%s]</a>' % (html.escape(x["ref"]),
                                                                    esc(x["ref"])))
            if "about" in x and exists(about_path(x)):
                wanted.append(', on <a href="%s">' % about_path(x))
        elif x["kind"] == "epigraph":
            wanted.append('<a href="%s%s">Error Correction Zoo, %s</a>' % (
                ZOO, html.escape(x["via"]), esc(x["place"])))
            if "by" in x:
                wanted.append(esc(x["by"]) + " &middot; ")
        elif "to" in x:
            target, anchor, number = to_target(x)
            wanted.append("Conventions, section %s" % number)
            if exists(target):
                wanted.append('<a href="%s#%s">' % (target, anchor))
        missing = [w for w in wanted if w not in cap]
        if missing:
            found.append("index.html: the caption of the line %s lacks %s" % (
                i, " and ".join(missing)))
        elif cap and not wanted:
            found.append("index.html: the line %s has a caption that the bank does not give" % i)
    return found


def by_script(script, ids, node="node"):
    """Run the block's script under node (RUNNER) on stubs: for each id, #line=<id> with that line
    shown last; with no hash and no line shown before, Math.random at the middle of each of n equal
    parts of [0, 1); and with no hash after the first, a middle and the last line, at the middle of
    each of n - 1 equal parts.  Each run must show exactly one line, give the block the class js
    and keep that line in sessionStorage; #line=<id> must show that line; with no line shown
    before, the n parts must show the n lines, and after a line, the n - 1 parts the n - 1
    others."""
    n = len(ids)
    cases = [{"hash": "#line=" + i, "last": "line." + i, "random": 0.5} for i in ids]
    cases += [{"hash": "", "last": None, "random": (j + 0.5) / n} for j in range(n)]
    after = sorted({0, n // 2, n - 1}) if n > 1 else []
    for p in after:
        cases += [{"hash": "", "last": "line." + ids[p], "random": (j + 0.5) / (n - 1)}
                  for j in range(n - 1)]
    try:
        run = subprocess.run([node, "-e", RUNNER], input=json.dumps(
            {"script": script, "ids": ids, "cases": cases}), capture_output=True, text=True,
            timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        return ["the script of the block could not be run under %s: %s" % (node, e)]
    if run.returncode != 0:
        said = run.stderr.strip().splitlines() or ["no message"]
        return ["the script of the block stops under node: %s"
                % next((x for x in said if "Error" in x), said[-1]).strip()]
    runs = json.loads(run.stdout)
    found = []
    for c, r in zip(cases, runs):
        what = ("#line=%s" % c["hash"][6:] if c["hash"] else "no hash, Math.random %.4f%s" % (
            c["random"], ", %s shown last" % c["last"][5:] if c["last"] else ""))
        if len(r["on"]) != 1 or not r["js"] or r["kept"] != r["on"][0]:
            found.append("the script shows %d lines (%s)" % (len(r["on"]), what))
        elif c["hash"] and r["on"][0] != "line." + c["hash"][6:]:
            found.append("the script shows %s for %s" % (r["on"][0][5:], what))
    if found:
        return found
    if sorted(r["on"][0] for r in runs[n:2 * n]) != sorted("line." + i for i in ids):
        found.append("with no line shown before, the script does not show each line with the "
                     "same chance")
    for k, p in enumerate(after):
        part = runs[2 * n + k * (n - 1):2 * n + (k + 1) * (n - 1)]
        if sorted(r["on"][0] for r in part) != sorted("line." + i for i in ids if i != ids[p]):
            found.append("after the line %s, the script does not show each other line with the "
                         "same chance, and never that one" % ids[p])
    return found
