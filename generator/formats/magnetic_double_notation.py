r"""The notation of the Magnetic double catalogue: the records of Rotation's registry (notation.py) that the Magnetic
catalogue uses, the records of the Magnetic catalogue (magnetic_notation.MAGNETIC), the records of the Double catalogue
that the spinor corepresentations need (the parent Pin^-(3), the preimages, the bar of an element, the spinor irreps, the
bits of a section), and the records of this catalogue, added through notation.extend().  records() is the registry of a
build of the catalogue magnetic-double; the formats stage makes it the registry (notation.activate) before it renders the
catalogue's conventions.

The files of conventions are numbered as one, so a record keeps the section of the conventions that defines it, in
whichever file: a record of Magnetic defined in section 32.1 is defined there for this catalogue too.  The records whose
scope is the sections of the conventions of Magnetic or of Double hold in this catalogue's sections (40 to 49) as well,
and those local to the parts of a document hold in the parts of this catalogue's documents, which have the same keys.
"""
from . import double_notation as DN
from . import magnetic_notation as MN
from . import notation as N

S = N.entry
H = N.entry
# The sections of the conventions of this catalogue, 40 to 49.
SECTIONS = tuple("conventions|conv:%d|" % n for n in range(40, 50))
# The parts of the documents of this catalogue (magnetic_double_latex.PARTS).
PARTS = ("identification", "elements", "irreps", "character_table", "corep_matrices", "symmetrized_powers", "fusion",
         "clebsch_gordan", "subgroups", "subduction", "level_operators", "subduction_parent", "bases", "classes",
         "spin_orbitals", "invariants")
DOCUMENTS = tuple("*|%s|" % k for k in ("title",) + PARTS)
LOCAL = SECTIONS + DOCUMENTS

# The records of Double that the documents and conventions of this catalogue use.
FROM_DOUBLE = ("group.pin.minus", "group.preimage", "mark.bar", "mark.section.second", "mark.double", "mark.lift",
               "irrep.spinor.a", "irrep.spinor.e", "irrep.spinor.g", "irrep.spinor.i", "function.section",
               "group.abstract.quaternion", "group.abstract.sl", "group.su2", "matrix.wigner",
               "abbreviation.parent.su2", "matrix.lift.su2", "local.pin.sign", "matrix.element.pin", "local.euler.sign",
               "matrix.pauli",
               # the part Spinors and tensors (sections 45.3 and 45.4): volume II's spin-orbitals and invariants
               "local.spinor.uv", "index.orbital.l", "local.function.f", "local.binary.form", "function.hilbert",
               "local.ket.X", "head.state", "head.form", "head.generators")
# Forms that this catalogue's text adds to a record of Double: the conjugation of 2H's matrices by a lift of the frame.
MORE_FORMS = {"matrix.lift.su2": (r"V^{\dagger}",), "local.binary.form": ("f(.)", "f_{*}")}
# The records of Rotation that this catalogue uses beyond those of Magnetic.
USED_MORE = ("group.su2", "matrix.wigner", "group.abstract.dihedral", "group.abstract.cyclic", "relation.semidirect",
             "group.abstract.symmetric", "group.abstract.quasidihedral",
             "angle.euler.alpha", "angle.euler.beta", "angle.euler.gamma", "head.sym", "head.size",
             "head.classof", "index.element.inverse", "vector.pole", "head.degree", "typography.orbital",
             "function.character.plain")

MAGNETIC_DOUBLE = (
    S("group.parent.md", "group", r"\grp{Pin^{-}(3)1'}",
      r"the parent: the elements of $\grp{Pin^{-}(3)}$ and their products with time reversal $\varTheta$, of "
      r"square $\elt{\barred{E}}$", r"\grp{Pin^{-}(3)1'}", r"\grp{Pin^{-}(#)#'}", defined=("conv:40.1",)),
    S("matrix.reversal.kets", "matrix", r"U_{\varTheta}",
      r"the matrix of time reversal on the kets $m = J, \dots, -J$", r"U_{\varTheta}", r"U_{\varTheta}^{*}",
      r"U_{\varTheta}^{-#}", scope=SECTIONS + ("*|corep_matrices|",), defined=("conv:41.1", "part:corep_matrices")),
    N.entry("relation.central", "relation", r"\circ",
            r"the central product of two groups, in which their elements $\elt{\barred{E}}$ are identified",
            command=r"\centprod{\circ}", defined=("conv:49.1", "part:identification"),
            pattern=r"<group:\grp{H_{1}}> \centprod <group:\grp{H_{2}}>"),
    S("local.spin.alphabeta", "local", r"\alpha, \beta",
      r"the two spin kets of a cited work", r"\alpha", r"\beta", r"\alpha^{*}", r"\beta^{*}",
      scope=("conventions|conv:41|",), defined=("conv:41.1",)),
    S("element.label", "element", r"\elt{x}",
      r"an element of $\grp{Pin^{-}(3)}$, the label of an element $(\elt{x}, t)$ of the parent, with $\elt{y}$ a "
      r"second one", "x", "y", "x^{#}", "x^{-#}", scope=LOCAL, defined=("conv:40.2", "part:elements")),
    S("element.antiunitary.any", "element", r"\elt{b}",
      r"an antiunitary element of the group, in the sum of the indicator", "b", "b^{#}",
      scope=SECTIONS + ("continuous|irreps|",), defined=("conv:42.1", "part:irreps")),
    N.entry("group.abstract.gl", "group", r"\grp{GL}(2, #1)",
            r"the group of the invertible $2 \times 2$ matrices over the field of 3 elements",
            command=r"\GL[1]{\grp{GL}(2,#1)}", defined="conv:2", data_field="group.abstract_type",
            pattern=r"\GL{<integer:3>}"),
    H("head.order.element", "head", "ord", "the order of an element", "ord", defined=("part:elements", "conv:40.2")),
    H("head.inverse.class", "head", "inverse", "the class of the inverses of the elements of a class (of a continuous "
      "group, the inverse of each antiunitary element of a component)", "inverse",
      defined=("part:elements", "conv:40.2")),
    H("head.preimage", "head", "preimage", "the preimage of a closed subgroup of the magnetic group, by its record",
      "preimage", scope=("continuous|subgroups|",), defined=("part:subgroups", "conv:49.6")),
    H("head.sections", "head", "sections", "the section records over a closed subgroup of the magnetic group",
      "sections", scope=("continuous|subgroups|",), defined=("part:subgroups", "conv:49.6")),
    H("head.square.class", "head", "square", "the class of the squares of the elements of a class (of a continuous "
      "group, the square of each antiunitary element of a component)", "square",
      defined=("part:elements", "conv:40.2")),
    H("head.ambivalent", "head", "ambivalent", "whether each element of a class is conjugate to its inverse",
      "ambivalent", defined=("part:elements", "conv:40.2")),
    S("index.label.t", "index", "t",
      r"the label of an element $(\elt{x}, t)$ of the parent: 0 for a unitary element, 1 for an antiunitary one, with "
      r"$u$ a second one", "t", "u",
      scope=tuple(x for x in LOCAL if x not in ("*|spin_orbitals|", "*|invariants|", "conventions|conv:45|")) + (
          "conventions|conv:45.1|", "conventions|conv:45.2|"),
      defined=("conv:40.2", "part:elements"), index=True),
    H("head.fixed", "head", "fixed",
      "how the antiunitary map fixes the generators of a ring of the unitary half: as they are, times "
      r"$\mathrm{i}$, or as combinations", "fixed", defined=("part:invariants", "conv:45.4")),
    S("local.binary.real", "local", r"\mathnormal{g}_k",
      r"the generators of the binary forms that a magnetic double group leaves invariant, real combinations of the "
      r"generators $f_k$ of the forms of its unitary half", r"\mathnormal{g}_{#}", r"\mathnormal{g}_{#}^{#}",
      r"\mathnormal{g}_{*}",
      scope=("*|invariants|", "conventions|conv:45|"), defined=("part:invariants", "conv:45.4")),
    S("angle.psi.half", "index", r"\psi",
      r"the variable of the characters on an arc of the class space, half the angle $\omega$ of the lift", r"\psi",
      scope=("conventions|conv:49|",),
      defined=("conv:49.2",), index=True),
)


# The places of the conventions of Double and Magnetic that this catalogue's sections take up: a record of theirs that
# this catalogue uses is defined where its own sections define the object again (the lint reads only the headings of
# the conventions of the point groups and of this catalogue).
PLACES = {"conv:20": "conv:40.1", "conv:20.1": "conv:40.1", "conv:20.2": "conv:40.3", "conv:20.4": "conv:40.5",
          "conv:21": "conv:40.1", "conv:21.2": "conv:40.2", "conv:22": "conv:40.2", "conv:23": "conv:42.3",
          "conv:23.1": "conv:42.1", "conv:23.2": "conv:42.3", "conv:23.3": "conv:42.2", "conv:24": "conv:46",
          "conv:25": "conv:44.2", "conv:25.1": "conv:44.2", "conv:26": "conv:41.1", "conv:26.1": "conv:41.1",
          "conv:27": "conv:47", "conv:28": "conv:48", "conv:28.1": "conv:48",
          "conv:30": "conv:40", "conv:30.1": "conv:40.1", "conv:30.2": "conv:40.3", "conv:30.4": "conv:40.5",
          "conv:31.1": "conv:41.1", "conv:32": "conv:42", "conv:32.1": "conv:42.1", "conv:32.2": "conv:42.2",
          "conv:32.3": "conv:42.3", "conv:32.4": "conv:42.4", "conv:33": "conv:43", "conv:33.1": "conv:44.1",
          "conv:34": "conv:45",
          "conv:34.1": "conv:45.1", "conv:35.2": "conv:45.2", "conv:37.8": "conv:49.7",
          "conv:36": "conv:48", "conv:38": "conv:46", "conv:38.1": "conv:46", "conv:38.2": "conv:46",
          "conv:25.4": "conv:45.3", "conv:26.4": "conv:45.4"}
# The records of Magnetic and Double read with this catalogue's meaning.
MEANING = {
    "local.splitting.reversal": r"the matrix of time reversal on a copy of a corepresentation of $\grp{2G1'}$, on a "
                                r"spinor copy that of $\varTheta$, of square $-1$",
    "group.magnetic": r"a magnetic point group, a closed subgroup of the parent $\grp{O(3)1'}$, whose preimage a record "
                      r"of this catalogue holds",
    "group.magnetic.gray": r"the preimage $\grp{2G} \cup \varTheta\,\grp{2G}$ of a group $\grp{G1'}$ of magnetic type "
                           r"II",
    "group.magnetic.blackwhite": r"the preimage $\grp{2H} \cup \varTheta(\grp{2G} \setminus \grp{2H})$ of a group "
                                 r"$\grp{G}(\grp{H})$ of magnetic type III",
    "group.pin.minus": r"$\grp{SU(2)} \times \{+1, -1\}$: the double cover of $\grp{O(3)}$ in which the lift of the "
                       r"inversion is central of order 2",
    "mark.bar": r"the barred partner: $\elt{\barred{E}}$, the element of the kernel other than $\elt{E}$, and "
                r"$\elt{\barred{X}}$, the lift of $\elt{X}$ of the other sign, or the class that contains it",
    "element.antiunitary": r"the antiunitary representative of the record: $\varTheta$ in magnetic type II, and in "
                           r"magnetic type III the antiunitary element whose label is the canonical lift of the "
                           r"representative of $\grp{M}$",
    "irrep.conjugate.antiunitary": r"the conjugate irrep of a spinor irrep $\Lambda$, of matrices "
                                   r"$D^{\Lambda}(\elt{a}\elt{h}\elt{a}^{-1})^{*}$",
    "index.indicator.magnetic": r"the indicator of a spinor irrep of $\grp{2H}$: $+1$, $-1$ or $0$ in the cases (a), (b) "
                                r"and (c)",
    "mark.section.second": r"the second class of sections over a group of magnetic type III, after its symbol, such as "
                           r"$\grp{D_{3d}}(\grp{S_{6}})\secondclass$",
    "matrix.element.pin": r"the $2\times2$ matrix of the element of index $k$ of a section, the transpose of the "
                          r"$\grp{SU(2)}$ part of its label, so that $M(k)\,M(k') = (-1)^{tu}\,M(kk')$",
    # the rank l in this catalogue's documents, whose section Couplings of a level alone writes it
    "index.coupling.rank": r"the rank of a quantity in the couplings of a level",
}
# The patterns that this catalogue shows in the index in place of a record's own: the mark b after a magnetic group, as
# section 40.3 names the section records.
PATTERN = {"mark.section.second": r"<group:\grp{D_{3d}}(\grp{S_{6}})>\secondclass"}


# The records whose place in the conventions is set here: the mark ^d of section 40.3, and the lift U(g) and D^(J),
# D^(J,p) where volume II defines them (the files are numbered as one); the bits b(g) of a section and the matrix
# M(k) of its element, which the section Symmetry operations of a section's document defines (section 47).
DEFINED = {"function.section": ("conv:47", "part:elements"), "group.su2": ("conv:40.4",),
           "matrix.lift.su2": ("conv:21.1",), "local.pin.sign": ("conv:40.4",),
           "matrix.frame": ("conv:40.4", "part:elements"), "matrix.element.pin": ("conv:40.2", "part:elements"),
           "mark.double": ("conv:40.3", "part:identification"), "local.splitting.reversal": ("conv:44.1",)}
# The places of records of Rotation that this catalogue reads with volume II's meaning, outside PLACES.
BASE_DEFINED = {"irrep.o3": ("conv:25.1", "part:subduction_parent"), "irrep.so3": ("conv:25.1",),
                "head.degree": ("part:invariants", "conv:0.1"),
                "function.character.plain": ("part:invariants", "part:subduction", "conv:6")}
# The notation that this catalogue shows in place of a record's own: its groups are preimages.
GLYPH = {"group.magnetic.gray": r"\grp{2G1'}", "group.magnetic.blackwhite": r"\grp{2G}(\grp{H})"}


def _placed(r):
    """A record of Double or Magnetic defined at this catalogue's places (PLACES); places of a document stay."""
    defined = tuple(dict.fromkeys(PLACES.get(d, d) if d.startswith("conv:") and int(d[5:].split(".")[0]) >= 20 else d
                                  for d in r.defined
                                  if not (d.startswith("conv:") and int(d[5:].split(".")[0]) >= 20 and d not in PLACES)))
    out = r._replace(defined=DEFINED.get(r.id, defined or r.defined), forms=r.forms + MORE_FORMS.get(r.id, ()))
    if r.id in MEANING:
        out = out._replace(meaning=MEANING[r.id])
    if r.id in GLYPH:
        out = out._replace(glyph=GLYPH[r.id])
    if r.id in PATTERN:
        out = out._replace(pattern=PATTERN[r.id])
    return out


# The records of Magnetic whose scope in this catalogue's conventions is narrower than all its sections: the unitary
# part U of the matrix of the representative, which section 42.4 names (section 40.4 writes U for an SU(2) matrix).
NARROWED = {"matrix.corep.unitary": tuple("conventions|conv:%d|" % n for n in range(30, 40)) + (
    "conventions|conv:42|", "conventions|conv:46|"),
    # volume II's symbols of its part Spinors and tensors, in this catalogue's sections Spin--orbitals and Invariant
    # polynomials and in section 45 alone
    "local.spinor.uv": ("*|spin_orbitals|", "*|invariants|", "conventions|conv:45|"),
    "index.orbital.l": ("*|spin_orbitals|", "conventions|conv:45|"),
    "local.function.f": ("*|spin_orbitals|", "conventions|conv:45.3|"),
    "local.binary.form": ("*|invariants|", "conventions|conv:45|"),
    "function.hilbert": ("*|invariants|", "conventions|conv:45|"),
    "local.ket.X": ("*|invariants|", "conventions|conv:45|"),
    # the matrix W of time reversal of section 33.1, which section 44.1 reads for spinors
    "local.splitting.reversal": ("conventions|conv:44|",),
    # the rank l of a quantity in the documents' section Couplings of a level alone: this catalogue's conventions name
    # the rank in words, and its documents have no section Multipoles
    "index.coupling.rank": ("*|level_couplings|",)}


def _widened(r):
    """A record of Magnetic or Double whose scope names the sections of their conventions or the parts of their
    documents, with this catalogue's sections and parts added."""
    if r.id in NARROWED:
        return r._replace(scope=NARROWED[r.id])
    if not isinstance(r.scope, tuple):
        return r
    scope = r.scope
    if any(s.startswith("conventions|conv:") for s in scope):
        scope = scope + SECTIONS
    if any(s.startswith("*|") for s in scope):
        scope = scope + DOCUMENTS
    return r._replace(scope=tuple(dict.fromkeys(scope)))


# The records that no document or conventions of this catalogue uses (lint rule L5), of Rotation's registry and of the
# catalogues above, left out of its registry and of its index of notation (found over the whole finite catalogue,
# pilot/vol4/scripts/unused_records.py).
DROP_UNUSED = (
    'angle.phi', 'class.rotation.angle', 'delimiter.bracket', 'element.binary.angle', 'element.mirror.angle',
    'element.rotation.axis', 'element.rotation.z', 'function.multiplicity.corep', 'group.abstract.alternating',
    'group.timereversal', 'head.multipole.electric',
    'head.multipole.electric.toroidal', 'head.multipole.magnetic', 'head.multipole.magnetic.toroidal',
    'head.name.property', 'head.properties', 'head.spaces', 'index.family.N', 'index.rule.k', 'irrep.antiunitary',
    'label.jahn', 'local.dummy.g', 'local.dummy.h', 'matrix.cg.first', 'matrix.element',
    'matrix.wigner', 'operator.intersection', 'set.cell', 'set.complex', 'set.quaternion', 'vector.any',
    'vector.moment', 'operator.coupling', 'operator.quantity.component', 'index.coupling.coefficient',
    'index.coupling.value', 'local.coupling.operator', 'local.coupling.partners', 'local.coupling.rank',
    'operator.real', 'operator.imaginary', 'index.partner.summed', 'matrix.operator', 'matrix.rotation',
    'index.coupling.component',
    # the symbols of the bases and the copy rule of magnetic type III that only volume III's conventions write
    'operator.diagonal', 'vector.basis.symmetry', 'local.coupling.bar',
    # the polynomials in two vectors and the parity of J of the residues of m, which the sections' documents name by
    # one line since round 14
    'head.polynomial', 'local.component.polar', 'local.component.axial', 'head.parity',
    # the degrees a and b of an invariant in two vectors, whose part Invariants volume III's documents alone have: the
    # part Invariant polynomials of this catalogue (round 16) is no place of theirs
    'index.degree.polar', 'index.degree.axial',
    # the invariants of the corepresentations of volume III (section 35.3), which volume IV names by pointers
    'local.partner.corep', 'function.molien.corep', 'local.generator.image', 'matrix.conjugator.level',
    'head.generators.corep',)


def records():
    """The registry of this catalogue."""
    double = {r.id: r for r in DN.DOUBLE + DN.CONVENTIONS_ONLY}
    drop = set(DROP_UNUSED)
    extra = tuple(_placed(_widened(r)) for r in MN.MAGNETIC if r.id not in drop) + tuple(
        _placed(_widened(double[i])) for i in FROM_DOUBLE if i in double and i not in drop) + tuple(
        r for r in MAGNETIC_DOUBLE if r.id not in drop)
    used = (set(MN.USED) | set(USED_MORE)) - drop
    replace = dict(MN.REPLACE)
    for key in ("index.J", "index.parity", "irrep.o3", "irrep.so3", "vector.ket", "matrix.wigner", "group.su2",
                "arithmetic.fraction", "index.element"):
        replace[key] = DN.REPLACE[key]
    base = {r.id: r for r in N.BASE_RECORDS}
    for key in list(replace):
        if key in base and "defined" in replace[key]:
            replace[key] = dict(replace[key], defined=_placed(base[key]._replace(
                defined=tuple(replace[key]["defined"]))).defined)
    for key, defined in BASE_DEFINED.items():
        replace[key] = dict(replace.get(key, {}), defined=defined)
    # a record of Rotation whose id a record of Double taken here holds (Q_n, set by Double's \Quat) is Double's
    taken = {i for i in FROM_DOUBLE if i in double} - drop
    out, _ = N.extend(extra, drop=tuple(r.id for r in N.BASE_RECORDS
                                        if (r.id not in used and r.id not in double) or r.id in taken),
                      replace={k: v for k, v in replace.items() if k in base and k in used})
    return out
