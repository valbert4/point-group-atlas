r"""The notation of the Magnetic catalogue: the records of Rotation's registry (notation.py), and
the records of the catalogue, added through notation.extend().  records() is the registry of a
build of the catalogue magnetic; the formats stage makes it the registry (notation.activate)
before it renders the catalogue's conventions, so that Rotation's build keeps Rotation's registry.

MAGNETIC: the records of this catalogue, each defined in a section of magnetic/CONVENTIONS.md.  A
record whose glyph Rotation's registry gives another meaning (the sign theta, the character chi, the
representative a, the matrices N and K) is local to this catalogue's sections of the conventions.
REPLACE: the records of Rotation that this catalogue writes otherwise, time reversal as \varTheta.
USED: the records of Rotation that the documents of this catalogue, its conventions or the
references use; the index of notation of the catalogue has no other (lint rule L5).
"""
from . import notation as N

S = N.entry
# The sections of the conventions of this catalogue, 30 to 39 (the files are numbered as one).
SECTIONS = tuple("conventions|conv:%d|" % n for n in range(30, 40))
# The parts of the documents of this catalogue (magnetic_latex.PARTS), where its records that
# Rotation's registry gives another meaning hold too.
PARTS = ("identification", "elements", "class_space", "irreps", "families", "character_table",
         "corep_matrices", "symmetrized_powers", "fusion", "clebsch_gordan", "subgroups",
         "subduction", "level_operators", "subduction_o3", "bases", "time_odd", "multipoles", "level_couplings",
         "invariants", "corep_invariants")
DOCUMENTS = tuple("*|%s|" % k for k in ("title",) + PARTS)
LOCAL = SECTIONS + DOCUMENTS
H = N.entry

MAGNETIC = (
    # the invariants of a corepresentation (section 35.3)
    S("local.partner.corep", "local", r"x_i",
      r"the partners $x_1, \dots, x_d$ of a copy of a corepresentation, the variables of its invariant polynomials, "
      r"with $x = x_1$ in dimension 1", "x_{#}", "x_{#}^{#}", "x", "x^{#}", "x_{*}",
      scope=("conventions|conv:35.3|", "*|corep_invariants|"), defined=("conv:35.3", "part:corep_invariants")),
    S("function.molien.corep", "function", "H(t)",
      r"the Molien series of a corepresentation: the series in $t$ whose coefficient of $t^n$ is the number of its "
      r"independent invariant polynomials of degree $n$", "H(.)", "t", "t^{#}",
      scope=("conventions|conv:35.3|", "*|corep_invariants|"), defined=("conv:35.3", "part:corep_invariants")),
    S("local.generator.image", "local", "f_k",
      r"the $k$-th generator of the invariant polynomials of the image record of a level of volume I", "f_{#}",
      "f_{*}", "f", "f(.)", scope=("conventions|conv:35.3|", "*|corep_invariants|"),
      defined=("conv:35.3", "part:corep_invariants")),
    S("matrix.conjugator.level", "matrix", "u",
      r"the conjugator of the chain of a level of volume I, which carries its matrices onto those of its image record",
      "u", "u^{-#}", scope=("conventions|conv:35.3|", "*|corep_invariants|"),
      defined=("conv:35.3", "part:corep_invariants")),
    H("head.generators.corep", "head", "generators",
      "the generators of the invariant polynomials of a corepresentation that the group fixes, or their degrees",
      "generators", defined=("part:corep_invariants", "conv:35.3")),
    # the parent and the groups (section 30.1)
    S("group.magnetic", "group", r"\grp{M}",
      r"a magnetic point group, a closed subgroup of the parent $\grp{O(3)1'}$", r"\grp{M}",
      defined="conv:30.1"),
    S("group.magnetic.gray", "group", r"\grp{G1'}",
      r"the group $\grp{G} \times \{\elt{E}, \varTheta\}$ of magnetic type II, with "
      r"$\grp{O(3)1'}$ the parent", r"\grp{*#'}", defined="conv:30.1"),
    S("group.magnetic.blackwhite", "group", r"\grp{G}(\grp{H})",
      r"the group $\grp{H} \cup \varTheta(\grp{G} \setminus \grp{H})$ of magnetic type III",
      r"\grp{*}(.)", scope=LOCAL, defined="conv:30.1", index=True),
    S("set.antiunitary", "set", r"\varTheta(\grp{G} \setminus \grp{H})",
      r"the products of time reversal with the elements of a set", r"\varTheta(.)",
      scope=LOCAL, defined="conv:30.1"),
    S("index.timereversal.sign", "index", r"\theta",
      r"the sign of an element of the parent: $+1$ when it is unitary, $-1$ when it is "
      r"antiunitary", r"\theta", scope=LOCAL, defined="conv:30.1", index=True),
    S("irrep.antiunitary", "irrep", r"\chi",
      r"the one-dimensional real irrep of $\grp{G}$ with kernel $\grp{H}$, of value $\theta$",
      r"\chi", r"\chi(.)", scope=LOCAL, defined="conv:30.1", index=True),
    # names (section 30.2)
    S("group.timereversal", "group", r"\grp{Z_{2}^{T}}",
      r"the group $\{\elt{E}, \varTheta\}$ of time reversal, in the name "
      r"$\grp{G} \dirprod \grp{Z_{2}^{T}}$ of $\grp{G1'}$ in condensed-matter physics",
      r"\grp{Z_{#}^{T}}", defined=("part:identification", "conv:30.2")),
    S("mark.hm.prime", "mark", r"'",
      r"the prime of a symbol of an axis or a mirror whose element lies in "
      r"$\grp{G} \setminus \grp{H}$, in a magnetic Hermann–Mauguin symbol, and $1'$ in magnetic "
      r"type II", r"#'", r"m'", scope=LOCAL, defined="conv:30.2"),
    # the frame (section 30.3)
    S("matrix.frame", "matrix", "F",
      r"the exact rotation of the field `frame`, which carries the elements of the record "
      r"of $\grp{H}$ to their images in $\grp{G}$", "F", "F^{-#}", scope=LOCAL,
      defined="conv:30.3", index=True),
    # the four images (section 31.2)
    S("vector.any", "vector", r"\mathbf{x}",
      r"a vector of one of the four kinds, polar or axial, even or odd under time reversal",
      r"\mathbf{x}", scope=LOCAL, defined="conv:31.2"),
    S("vector.moment", "vector", r"\mathbf{m}",
      r"a magnetic moment, an axial vector odd under time reversal", r"\mathbf{m}",
      defined="conv:31.2"),
    # corepresentations (section 32)
    S("element.antiunitary", "element", r"\elt{a}",
      r"the antiunitary representative of the record: $\varTheta$ in magnetic type II, and in "
      r"magnetic type III the antiunitary element over the element of least index of "
      r"$\grp{G} \setminus \grp{H}$", "a", "a^{#}", "a^{-#}",
      scope=SECTIONS + ("*|elements|", "*|class_space|", "*|irreps|", "*|families|",
                        "*|character_table|", "*|corep_matrices|"),
      defined="conv:32.1", index=True),
    S("irrep.conjugate.antiunitary", "irrep", r"\Lambda^{\elt{a}}",
      r"the conjugate irrep of $\Lambda$, of matrices "
      r"$D^{\Lambda}(\elt{a}\elt{h}\elt{a}^{-1})^{*}$",
      r"\Lambda^{\elt{a}}", scope=LOCAL, defined="conv:32.1", index=True),
    S("index.indicator.magnetic", "index", r"\iota",
      r"the indicator of an irrep of $\grp{H}$: $+1$, $-1$ or $0$ in the cases (a), (b) and (c)",
      r"\iota", defined="conv:32.1"),
    S("set.quaternion", "set", r"\mathbb{H}", "the quaternions", r"\mathbb{H}",
      defined="standard"),
    S("matrix.corep", "matrix", r"\mathcal{D}",
      r"a corepresentation, in the order of operators, with $\mathcal{D}'$ its conjugate", r"\mathcal{D}",
      r"\mathcal{D}(.)", r"\mathcal{D}'", scope=LOCAL, defined="conv:32.2", index=True),
    S("operator.conjugation", "operator", "K", "the complex conjugation", "K",
      scope=LOCAL, defined="conv:32.2", index=True),
    # the heads of the tables of the documents
    H("head.case.corep", "head", "case",
      r"the case (a), (b) or (c) of an irrep or of a corepresentation", "case",
      defined=("part:irreps", "part:families", "part:corep_matrices", "conv:32.1")),
    H("head.corep", "head", "corep",
      r"a corepresentation, named by its irreps, or the one that contains an irrep", "corep",
      defined=("part:irreps", "part:families", "part:corep_matrices", "conv:32.3")),
    H("head.from", "head", "from",
      r"the block of $\grp{G}$ that a copy of a corepresentation comes from, by its irrep and its copy index",
      "from", defined=("part:bases", "conv:32.4")),
    H("head.magnetic.type", "head", "type",
      r"the magnetic type of a subgroup, I, II or III", "type",
      defined=("part:subgroups", "conv:36")),
    H("head.normalizer", "head", "normalizer",
      "the normalizer of a subgroup in the group, by its class", "normalizer",
      defined=("part:subgroups", "conv:36")),
    H("head.centralizer", "head", "centralizer",
      "the centralizer of a subgroup in the group, by its class", "centralizer",
      defined=("part:subgroups", "conv:36")),
    H("head.operators", "head", "operators",
      r"the irreps of $\grp{G}$ over $\mathbb{R}$ in the Hermitian operators on the space of a level, with "
      r"their multiplicities", "operators", defined=("part:level_operators", "conv:34.1")),
    H("head.name.property", "head", "name",
      "a tensor property odd under time reversal, by its Jahn symbol", "name",
      defined=("part:time_odd", "conv:35")),
    H("head.spaces", "head", "spaces",
      "the spaces of Cartesian tensors whose sum is the tensor of a property", "spaces",
      defined=("part:time_odd", "conv:35")),
    H("head.properties", "head", "properties",
      "the tensor properties that a row names, in words", "properties",
      defined=("part:time_odd", "conv:35")),
    H("head.multipole.electric", "head", "electric",
      "the electric multipoles of a rank, by their number", "electric",
      defined=("part:multipoles", "conv:35.1")),
    H("head.multipole.electric.toroidal", "head", "electric toroidal",
      "the electric toroidal multipoles of a rank, by their number", "electric toroidal",
      defined=("part:multipoles", "conv:35.1")),
    H("head.multipole.magnetic.toroidal", "head", "magnetic toroidal",
      "the magnetic toroidal multipoles of a rank, by their number", "magnetic toroidal",
      defined=("part:multipoles", "conv:35.1")),
    H("head.multipole.magnetic", "head", "magnetic",
      "the magnetic multipoles of a rank, by their number", "magnetic",
      defined=("part:multipoles", "conv:35.1")),
    # the couplings of a level (section 35.2): the heads of the table of a document and the symbols of the section
    H("head.coupling.level", "head", "level",
      r"a level of the group: a corepresentation of dimension at least 2, or the restriction of $\irrJp{J}{p}$",
      "level", defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.electric", "head", "E",
      "the couplings of a level to an electric quantity at the ranks 0 to 4, by their number", "E",
      defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.electric.toroidal", "head", "ET",
      "the couplings of a level to an electric toroidal quantity at the ranks 0 to 4, by their number", "ET",
      defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.magnetic.toroidal", "head", "MT",
      "the couplings of a level to a magnetic toroidal quantity at the ranks 0 to 4, by their number", "MT",
      defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.magnetic", "head", "M",
      "the couplings of a level to a magnetic quantity at the ranks 0 to 4, by their number", "M",
      defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.span", "head", r"$\mathnormal{g}$ span",
      "the operator span of a level, the dimension of the real span of the operators of its couplings of magnetic "
      "rank 1", "span", defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.rank", "head", r"$\mathnormal{g}$ rank",
      r"the $\mathnormal{g}$-matrix rank of a level, the rank of a generic combination of its couplings of magnetic "
      r"rank 1", "rank", defined=("part:level_couplings", "conv:35.2")),
    S("index.g.letter", "index", r"\mathnormal{g}",
      r"the letter of the $\mathnormal{g}$ span and the $\mathnormal{g}$ rank of a level, as in its "
      r"$\mathnormal{g}$-matrix", r"\mathnormal{g}", scope=("*|level_couplings|", "conventions|conv:35.2|"),
      defined=("part:level_couplings", "conv:35.2"), index=True),
    H("head.coupling.splits", "head", "splits",
      "the kinds and the ranks up to 2 that split a level in first order, each kind by its letters and its ranks",
      "splits", defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.parity", "head", "even, odd",
      "the least rank at which a quantity even or odd under time reversal splits a level", "even", "odd",
      defined=("part:level_couplings", "conv:35.2")),
    H("head.coupling.kind", "head", "kind",
      "the kind of a quantity by its letters, E, ET, MT or M, in the rules of a continuous group", "kind",
      defined=("part:level_couplings", "conv:37.8")),
    H("head.coupling.rule", "head", "rule",
      "the number of couplings of each member of a family to a quantity of a kind at every index and rank, by "
      "its conditions", "rule", defined=("part:level_couplings", "conv:37.8")),
    S("operator.coupling", "operator", "H",
      r"a coupling of a level to a quantity, an invariant Hermitian operator", "H",
      scope=("conventions|conv:35|",), defined="conv:35.2", index=True),
    S("operator.quantity.component", "operator", r"T^{(\ell)}_{q}",
      r"the spherical component $q$ of a quantity of rank $\ell$, which transforms as the ket "
      r"$\bigl\lvert{}^{\ell}_{\,q}\bigr\rangle$", r"T^{(*)}_{*}",
      scope=("conventions|conv:35|",), defined="conv:35.2", index=True),
    # the rank l of a multipole (section 35.1) and of a quantity coupled to a level (section 35.2), also in the rules of
    # the continuous groups (sections 37.6 and 37.8) and in the documents' sections Multipoles and Couplings of a level;
    # the components q of a quantity (section 35.2)
    S("index.coupling.rank", "index", r"\ell",
      r"the rank of a multipole or of a quantity in the couplings of a level", r"\ell",
      scope=("conventions|conv:35.1|", "conventions|conv:35.2|", "conventions|conv:37.6|", "conventions|conv:37.8|",
             "*|multipoles|", "*|level_couplings|"),
      defined=("part:multipoles", "part:level_couplings", "conv:35.1", "conv:35.2"), index=True),
    S("index.coupling.component", "index", "q",
      r"a spherical component of a quantity of rank $\ell$, from $\ell$ down to $-\ell$", "q",
      scope=("conventions|conv:35.2|",), defined="conv:35.2", index=False),
    S("index.coupling.coefficient", "index", r"c_{\mu\nu q}",
      r"the coefficient of $\lvert\mu\rangle\langle\nu\rvert \otimes T^{(\ell)}_{q}$ in a coupling",
      r"c_{*}", r"c_{*}^{*}", scope=("conventions|conv:35|",), defined="conv:35.2", index=True),
    S("index.coupling.value", "index", r"e\sqrt{r}",
      r"the stored value of a coefficient of a coupling, $e$ an exact value and $r = w/\mathcal{N}$, with $w$ its "
      r"weight", "e", "r", "w", r"e_{*}", r"e_{*}^{*}", scope=("conventions|conv:35|",), defined="conv:35.2",
      index=True),
    S("local.coupling.operator", "local", "X",
      r"an operator on the space of a level, or the sum of the products of the partners of two copies of a complex "
      r"pair", "X", "X^{*}", r"X^{\dagger}", scope=("conventions|conv:35|",), defined="conv:35.2"),
    S("local.coupling.partners", "local", r"A_{\mu}, B_{\mu}",
      r"the partners of a copy of a corepresentation in the operators on a level and in a quantity", r"A_{*}",
      r"B_{*}", r"B_{*}^{\dagger}", scope=("conventions|conv:35|",), defined="conv:35.2"),
    S("local.coupling.bar", "local", "Z",
      r"the matrix that carries the complex conjugate of the matrices of a corepresentation onto those of its "
      r"conjugate", "Z", "Z^{-#}", "Z^{*}", scope=("conventions|conv:35|",), defined="conv:35.2"),
    S("local.splitting.reversal", "local", "W",
      r"the matrix of time reversal on a copy of a corepresentation of $\grp{G1'}$", "W",
      scope=("conventions|conv:33|",), defined="conv:33.1"),
    S("local.coupling.rank", "local", "k",
      r"the rank of a unit tensor operator on the space of a restriction", "k", scope=("conventions|conv:35|",),
      defined="conv:35.2"),
    S("matrix.corep.n", "matrix", "N",
      r"the unitary matrix of the representative in the cases (a) and (b), with "
      r"$D^{\Lambda}(\elt{h})^{\top} N = N\, D^{\Lambda^{\elt{a}}}(\elt{h})^{\top}$",
      "N", "N^{*}", "N_{*}", "N^{-#}", "N^{*}_{*}", scope=SECTIONS + ("*|corep_matrices|",),
      defined="conv:32.2", index=True),
    # the invariants in two vectors (section 35.1, which writes the degrees as field names): the first and the second
    # vector of a pair, the polar vector even under time reversal and the axial vector odd under it in two_vectors
    S("index.degree.polar", "index", "a",
      r"the degree of an invariant in the first vector of a pair", "a",
      scope="*|invariants|", defined="part:invariants"),
    S("index.degree.axial", "index", "b",
      r"the degree of an invariant in the second vector of a pair", "b",
      scope="*|invariants|", defined="part:invariants"),
    S("local.component.polar", "local", r"u_x",
      r"a component $u_x$, $u_y$ or $u_z$ of the first vector of a pair, in the invariants in two vectors",
      "u_{x}", "u_{y}", "u_{z}", "u_{x}^{#}", "u_{y}^{#}",
      "u_{z}^{#}", scope=("*|invariants|",), defined=("part:invariants",)),
    S("local.component.axial", "local", r"v_x",
      r"a component $v_x$, $v_y$ or $v_z$ of the second vector of a pair, in the invariants in two vectors",
      "v_{x}", "v_{y}", "v_{z}", "v_{x}^{#}", "v_{y}^{#}",
      "v_{z}^{#}", scope=("*|invariants|",), defined=("part:invariants",)),
    # the subgroup lattices (section 36)
    S("group.subgroup.point", "group", r"\grp{K}",
      r"a (closed) subgroup of $\grp{G}$, with $\grp{K}'$ a (closed) subgroup of index 2 in it",
      r"\grp{K}", r"\grp{K}'", scope=("conventions|conv:36|", "conventions|conv:37|",
                                     "continuous|subgroups|"), defined=("part:subgroups", "conv:36")),
    # the symmetrized powers (section 34)
    S("operator.power.symmetrized", "operator", r"[#1^{#2}]",
      r"the symmetrized square of a corepresentation $\mathcal{D}$, with "
      r"$\sympow{\mathcal{D}}{3}$ its symmetrized cube",
      command=r"\sympow[2]{[#1^{#2}]}", defined=("part:symmetrized_powers", "conv:34"),
      pattern=r"\sympow{<matrix:\mathcal{D}>}{<integer:2>}"),
    S("operator.power.antisymmetrized", "operator", r"\{#1^{#2}\}",
      r"the antisymmetrized square of a corepresentation $\mathcal{D}$",
      command=r"\altpow[2]{\{#1^{#2}\}}", defined=("part:symmetrized_powers", "conv:34"),
      pattern=r"\altpow{<matrix:\mathcal{D}>}{<integer:2>}"),
    # the band of a cited title, whose letter Rotation's registry gives the second partner index
    S("local.references.band", "local", r"\nu", "the band of a cited title", r"\nu",
      scope="references|refs|", defined="standard"),
    # the cubes of the corepresentations of the spherical groups (section 37.4)
    S("index.cube", "index", r"c_K",
      r"the multiplicity of $\irrJ{K}$ in the symmetrized cube of $\irrJ{J}$", r"c_{K}",
      scope=SECTIONS + ("continuous|symmetrized_powers|",),
      defined=("part:symmetrized_powers", "conv:37.4")),
    # the products and their Clebsch-Gordan coefficients (sections 37.7 and 38)
    S("matrix.corep.factors", "matrix", r"\mathcal{D}_1, \mathcal{D}_2",
      r"the two factors of a product of corepresentations", r"\mathcal{D}_{#}",
      r"\mathcal{D}_{#}(.)", scope=LOCAL, index=True,
      defined=("part:fusion", "part:clebsch_gordan", "conv:38")),
    S("matrix.corep.unitary", "matrix", "U",
      r"the unitary part of the matrix of the representative in a corepresentation, "
      r"$\mathcal{D}(\elt{a}) = UK$, with $U_1$ and $U_2$ those of two factors", "U", "U_{#}", "U^{*}", r"U^{\top}",
      "U^{*}_{*}",
      scope=SECTIONS, index=True, defined="conv:38"),
    S("matrix.cg.first", "matrix", r"C_{\Lambda}",
      r"the first $d_{\Lambda}$ columns of a Clebsch–Gordan block $C$ of a corepresentation, "
      r"those of its first irrep $\Lambda$", r"C_{\Lambda}", scope=SECTIONS, index=True,
      defined="conv:38"),
    S("function.multiplicity.corep", "function", r"b_{\mathcal{D}}",
      r"the multiplicity of the corepresentation $\mathcal{D}$ in a representation of $\grp{M}$",
      r"b_{\mathcal{D}}", defined="conv:34"),
)


# Time reversal is written \varTheta, slanted as the elements of a group are, in every catalogue (the
# record of Rotation's registry, section 7); this catalogue gives it its first use, section 30.1.
REPLACE = {"function.timereversal": {"glyph": r"\varTheta", "forms": (r"\varTheta", r"\varTheta^{#}",
                                                                      r"\varTheta^{-#}"),
                                     "defined": ("conv:30.1",)},
           # an irrep of the unitary half H, whose irreps a document lists with their
           # corepresentations
           "irrep.Delta": {"defined": ("part:irreps", "part:families", "part:subduction", "conv:12",
                                       "conv:32.1")},
           # the angle of a character of a corepresentation, in a document without a class space
           "angle.phi": {"defined": ("part:class_space", "part:character_table", "conv:0.2")},
           # SU(2) of section 19, also in the symbols SU(2)1' and Pin^-(3)(SU(2)) of the preimages of
           # SO(3)1' and O(3)(SO(3)) in volume IV, which the field preimage names (section 30.4)
           "group.su2": {"defined": ("conv:19", "conv:30.4")},
           # the variable of the generating function of the cubes (section 37.4)
           "index.generating.variable": {"defined": ("e:gf", "part:subduction",
                                                     "part:symmetrized_powers", "conv:14")},
           # the columns of the residues of m in the corepresentation table, for the rows whose
           # character is not real (rotation CONVENTIONS.md section 4.3)
           "head.parity": {"defined": ("part:multiplicities", "part:character_table", "conv:0.1")},
           # the irreps of the table of tensors, the first of a continuous document's tables to name
           # irreps and not families
           "head.irrep": {"defined": ("part:irreps", "part:bases", "part:time_odd", "conv:0.1")},
           # the members of the families of closed subgroups too (section 37.5)
           "group.schoenflies.cn": {"forms": (r"\grp{C_{#}}", r"\grp{C_{\mathnormal{N}}}",
                                              r"\grp{C_{#\mathnormal{N}}}")},
           "group.schoenflies.cnh": {"forms": (r"\grp{C_{#h}}", r"\grp{C_{\mathnormal{N}h}}",
                                               r"\grp{C_{#\mathnormal{N}h}}")},
           # the complex conjugate of a block too, in the equation of a copy of a corepresentation
           # (section 38)
           "matrix.cg.stored": {"forms": ("C", "C^{*}")},
           # the copies of a corepresentation in a product too (section 38)
           "index.copy": {"meaning": "the copy index of an irrep or of a corepresentation"},
           # the separations of the copies of a corepresentation too (sections 10.4 and 38.1)
           "abbreviation.exchange": {"meaning": "symmetric and antisymmetric under the exchange of "
                                                "the two factors: the rule that distinguishes two "
                                                "copies of an irrep or of a corepresentation in a "
                                                "square"},
           "abbreviation.crossing": {"meaning": "symmetric and antisymmetric under the crossing: the "
                                                "rule that distinguishes two copies of an irrep or "
                                                "of a corepresentation in a product"},
           # a power of an element of the unitary half too (section 34)
           "element.power": {"forms": ("g^{#}", "g^{k}", "h^{#}")},
           # the common factor of a vector of the bases adapted to the representative too (section 32.4)
           "index.factor.c": {"scope": ("exceptional|multiplicities|", "exceptional|bases|", "*|bases|")},
           # the splitting matrices of the corepresentations of G1' too (sections 32.4 and 33.1)
           "matrix.intertwiner": {"meaning": r"an intertwiner: from a parent block to an irrep of a derived record, "
                                             r"or the splitting matrix of a corepresentation of $\grp{G1'}$ into "
                                             r"the copies of the terms of its restriction",
                                  "forms": ("S", "S_{*}", "S^{\\dagger}", "S^{*}"),
                                  "defined": ("part:bases", "conv:14", "conv:33.1")},
           # the weight of a component q of a quantity too (section 35.2)
           "index.ketweight": {"forms": ("F_{m}", "F_{q}")},
           # the column k.p of the couplings of a level, in a wave vector odd under time reversal (section 35.2)
           "operator.kp": {"meaning": r"the $\mathbf{k}\cdot\mathbf{p}$ Hamiltonian of a level, a series in the wave "
                                      r"vector $\mathbf{k}$, odd under time reversal, with $\mathbf{p}$ the momentum",
                           "defined": ("part:level_couplings", "conv:35.2")},
           # the polynomial of an invariant in two vectors too (section 35.1)
           "head.polynomial": {"meaning": r"the polynomial in $x$, $y$, $z$ of a function or of an "
                                          r"invariant, or in the components of two vectors",
                               "defined": ("part:orbitals", "part:invariants", "conv:0.1")}}


# The records of Rotation that the documents of the 270 groups, the conventions of this catalogue or
# the references use (lint rule L5 over the whole catalogue), in the order of Rotation's registry.
USED = (
    "typography.group", "typography.irrep", "irrep.pair", "typography.class",
    "typography.component", "typography.element", "typography.hm", "typography.orbifold",
    "index.parity.tag", "mark.conjugates", "mark.letter", "operator.restriction", "vector.axis",
    "constant.imaginary", "constant.euler", "constant.golden", "constant.root", "irrep.so3",
    "irrep.o3", "matrix.irrep", "function.character", "index.frobenius", "accent.conjugate.star",
    "relation.product", "relation.direct", "group.abstract.cyclic", "group.abstract.dihedral",
    "group.abstract.alternating", "group.abstract.symmetric", "index.partner",
    "index.normalisation", "vector.ket", "number",
    "delimiter.parenthesis", "delimiter.bracket", "delimiter.brace", "delimiter.lvert",
    "delimiter.angle", "punctuation.comma", "punctuation.period", "arithmetic.plus",
    "arithmetic.minus", "arithmetic.plusminus", "arithmetic.times", "arithmetic.solidus",
    "arithmetic.fraction", "arithmetic.root", "arithmetic.sum", "arithmetic.directsum",
    "relation.equal", "relation.lessequal", "relation.greater", "relation.greaterequal",
    "operator.modulo", "relation.in", "relation.supset", "operator.intersection",
    "operator.union", "operator.setminus", "relation.mapsto", "operator.directsum", "dots", "constant.pi",
    "constant.infinity", "operator.determinant", "operator.cosine", "operator.sine", "set.complex",
    "set.real", "mark.transpose", "mark.adjoint", "matrix.display", "function.delta", "word.formula",
    "group.G", "group.H", "group.schoenflies.cn", "group.schoenflies.cnh", "group.schoenflies.cnv",
    "group.schoenflies.dn", "group.schoenflies.dnh", "group.schoenflies.dnd",
    "group.schoenflies.s2n", "group.schoenflies.cs", "group.schoenflies.ci", "group.schoenflies.t",
    "group.schoenflies.th", "group.schoenflies.td", "group.schoenflies.o", "group.schoenflies.oh",
    "group.schoenflies.i", "group.schoenflies.ih", "group.schoenflies.cinf",
    "group.schoenflies.cinfh", "group.schoenflies.cinfv", "group.schoenflies.dinf",
    "group.schoenflies.dinfh", "group.so3", "group.o3", "group.su2", "element.identity", "element.inversion",
    "class.size", "element.inversion.class", "element.rotation", "element.rotation.binary",
    "element.rotation.axis", "element.rotation.z", "element.binary.angle", "class.rotation.angle",
    "element.rotoreflection", "element.mirror.h", "element.mirror.v", "element.mirror.d",
    "element.mirror.angle", "element.mirror.icosahedral", "mark.atom", "element.g", "element.h",
    "element.inverse", "element.power", "index.element", "matrix.element", "angle.omega",
    "angle.phi", "angle.psi", "vector.coordinates", "irrep.letter.a", "irrep.letter.b",
    "irrep.letter.e", "irrep.letter.t", "irrep.letter.g", "irrep.letter.h", "irrep.Gamma",
    "irrep.Delta", "irrep.alias.gamma", "index.dimension", "index.parity", "function.timereversal",
    "index.cg", "index.copy", "matrix.cg.stored", "matrix.cg.exact", "index.J12", "index.family",
    "vector.ket.product", "relation.to", "relation.less", "relation.unequal",
    "abbreviation.exchange", "abbreviation.crossing", "index.generating.variable", "index.J",
    "index.m", "label.jahn", "hm.order", "hm.slash", "hm.mirror", "hm.bar", "orbifold.order",
    "orbifold.mirror", "orbifold.cross", "local.references.groups", "index.family.N",
    "index.rule.k", "index.conjugates.c", "index.root.order", "local.dummy.m", "local.dummy.g",
    "local.dummy.h", "local.dummy.n", "head.class", "head.irrep", "head.bilbao", "head.reality",
    "head.conjugate", "head.subgroup", "head.order", "head.conjugates", "head.normal",
    "head.index.family", "head.parity", "head.polynomial", "head.component", "head.element",
    "head.family.irreps", "set.cell", "index.partner.summed",
    "matrix.operator", "matrix.rotation", "index.ketweight",
    # the bases adapted to the representative (section 32.4)
    "index.ketcoefficient", "index.total", "index.factor.c", "index.multiplicity.copies", "head.vector", "head.case",
    "matrix.intertwiner", "arithmetic.factorial", "delimiter.bar", "vector.basis.symmetry",
    # the column k.p of the couplings of a level (section 35.2)
    "operator.kp", "arithmetic.dot",
)


def records():
    """The registry of this catalogue."""
    out, _ = N.extend(MAGNETIC, drop=tuple(r.id for r in N.BASE_RECORDS if r.id not in USED),
                      replace=REPLACE)
    return out
