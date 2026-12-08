# Point Group Atlas

The atlas holds the point groups (volume I) in the folder `rotation/`, the double point groups (volume II) in the
folder `double/`, the magnetic point groups (volume III) in the folder `magnetic/` and the magnetic double point
groups (volume IV) in the folder `magnetic-double/`.

## Volume I: point groups

The point groups of volume I are the 91 finite groups, axial and exceptional, and the seven continuous groups:

- the axial groups C_N, S_2N, C_Nh, C_Nv, D_N, D_Nh and D_Nd (N = 1, 2, …, 12).
- the exceptional groups T, T_h, T_d, O, O_h, I and I_h.
- the continuous groups C_∞, C_∞h (also written S_∞), C_∞v, D_∞, D_∞h, SO(3) and O(3).

Every value is exact (a rational number, an element of a cyclotomic field or a signed square root of a rational
number). The irreps are irreducible over ℂ. Over ℝ, the two irreps of a complex-conjugate pair form one irrep
(CONVENTIONS.md sections 6.4 and 7).

The record of each finite group and the files that it names hold these contents, by part of its document:

- The group: elements, conjugacy classes, the center and the commutator subgroup, the rotational symmetry number,
  and a fundamental domain of the orientations G\O(3) with the volumes of G and of the domain.
- Representations: characters, irrep matrices, fusion rules and Clebsch–Gordan coefficients.
- Subgroups: the subgroup lattice with the normalizer and the centralizer of each subgroup, subduction to
  subgroups with the branching intertwiners, and the coset representatives for induction.
- Permutation representations:
  - the permutation representations on the orbits of points, with a point of each orbit, the shape of the orbit
    and the uniform polyhedra formed by the orbit.
  - the permutation of the points of each orbit by every element, and the cycle types.
  - the figure in space of every class of subgroups: a point, a line, a spin, a spinning arrow, a helix, or the
    least orbit of points of the subgroup.
  - the permutation of the copies of each figure, what their vertices form, the angles between two copies, their
    hands and their regular compounds.
  - the table of marks.
- Angular momentum: subduction from O(3) and symmetry-adapted bases.
- Tensors: Cartesian tensors (among them the elastic stiffness, piezoelectric and photoelastic tensors, the
  third-harmonic susceptibilities and the gyration tensors), the couplings of each level and of the spins 1 and 2 to
  polar and axial quantities up to rank 4, the invariant polynomials, and the invariants in two vectors, each polar
  or axial.
- Vibrational and electronic levels: for each degenerate level, the subduction from U(N), the vibrational
  overtones and the electronic terms.

The record of each continuous group and the files that it names hold these contents, by part of its document:

- The group: the class space, and a fundamental domain of G\O(3) with the volumes of G and of the domain.
- Representations: the characters, matrices and fusion rules of its irrep families, and Clebsch–Gordan coupling
  rules. The records of SO(3) and O(3) also hold the Clebsch–Gordan coefficients and the Wigner d matrices for
  J ≤ 10.
- Subgroups: for the five axial continuous groups, subduction to their closed subgroups with the intertwiners. The
  record of SO(3) holds its closed subgroups (C_∞, D_∞, C_N and D_N for N ≤ 12, T, O, I) with their normalizers
  and centralizers. The record of O(3) holds every other point group in the same way, and both hold the rules of
  the subduction to their subgroups, with the generating functions of the multiplicities for every N.
- Angular momentum: subduction from O(3) and symmetry-adapted bases.
- Tensors: Cartesian tensors, the couplings of the levels of its families, with rules for every index, the
  invariant polynomials and the invariants in two vectors.
- Vibrational and electronic levels: the degenerate levels, as for a finite group.

One more lattice holds the O(3)-conjugacy classes of the point groups.

### Files of volume I

The files of the point groups are in the folder `rotation/`, and the paths that the records hold are relative to
it.

| path | content |
|---|---|
| `rotation/data/json/<G>.json` | the record of each group (98); a finite group's record holds its subgroup lattice |
| `rotation/data/gap/<G>.g` | the record as a GAP record |
| `rotation/data/wolfram/<G>.wl` | the record as a Wolfram Language association |
| `rotation/data/sympy/<G>.py` | the record as a Python dict of SymPy values |
| `rotation/data/latex/<G>.tex` | the record typeset, with its subgroups (a finite group's subgroup lattice as a table and a Hasse diagram, and its subduction tables; a continuous group's closed subgroups) |
| `rotation/data/pdf/<G>.pdf` | the compiled `.tex` |
| `rotation/data/point_groups.json` | the lattice of the O(3)-conjugacy classes of the point groups |
| `rotation/data/symmetry_adapted_bases/<G>/J000.json.gz` … `J010.json.gz` | symmetry-adapted bases, J = 0, 1, …, 10, of T, Th, Td, O, Oh, I, Ih |
| `rotation/data/subduction_unitary/<G>/<irrep id>.json.gz`, `rotation/data/subduction_unitary/SO3/f.json.gz` | the states of the levels of dimension 4 and 5 of I and Ih, and of the terms of the f shell of SO(3) and O(3), that their records name (`subduction_unitary`) |
| `rotation/data/level_couplings/<G>.json.gz` | the coupling tensors of the levels of each group, whose counts, series and properties its record holds (`level_couplings`) |
| `rotation/schema/` | JSON Schemas of the finite and the continuous records, of the other files of the folder and of `index.json` |
| `index.json` | the size and SHA-256 digest of each file of the records, of each volume's conventions, lattice and record schemas, and of the README, the references and the license, and the records that each record names |

The bases for J = 11, 12, …, 60 are not in the repository. They are attached to the release `bases` as one
archive for each group, `<G>_J011-J060.tar`, which unpacks in the folder `rotation/` into the same folders
(`tar -xf T_J011-J060.tar -C rotation`). The stage `store --J 11-60` followed by `bases` also computes them
(section Building).

The records `rotation/data/json/SO3.json` and `rotation/data/json/O3.json` (25.9 MB and 29.2 MB) hold the
Clebsch–Gordan coefficients for J_1 ≤ J_2 ≤ 10 and the Wigner d matrices for J ≤ 10.

## Volume II: double point groups

The double point groups are the closed subgroups of Pin⁻(3) = SU(2) × {+1, −1} up to conjugacy
(double/CONVENTIONS.md, sections 20 to 29), of two kinds:

- the preimage 2G of every point group G (the double group, such as 2C3v and 2T). The preimages of SO(3) and
  O(3) are SU2 and Pinminus3.
- the sections, the subgroups that the covering map carries one to one onto C_N or S_2N with N odd (18 classes,
  such as C3, S6 and S6b).

Every value is exact, and the irreps are irreducible over ℂ, as for the point groups. Over ℝ, the two irreps of a
complex-conjugate pair form one irrep (double/CONVENTIONS.md section 23.2).

The numbering of double/CONVENTIONS.md continues that of rotation/CONVENTIONS.md. The 116 records are 98
preimages (the four N = 1 aliases among them) and 18 sections. A record holds only what no record of the point
groups holds, except its subgroup lattice, which it stores whole. It names the rest by a pointer
`"rotation/<G>#<JSON pointer>"`. A continuous record also repeats the space of its fundamental domain and the
index, normality and class size of a continuous subgroup.

The record of each preimage and the files that it names hold these contents, by part of its document:

- The group: its elements and classes.
- Representations: its spinor irreps with their matrices, and the fusion and the Clebsch–Gordan coefficients of
  every product with a spinor factor.
- Subgroups: its whole subgroup lattice, with the subduction along every embedding.
- Angular momentum: the subduction from Pin⁻(3) and the symmetry-adapted bases at half-integer J.
- Spinors and tensors: the spin–orbitals of the s, p, d and f shells, and its invariant polynomials (the binary
  forms in the spin kets with their relation and semi-invariants). The record also holds the Molien series of its
  spinor irreps and levels. The invariant polynomials of 2O and 2I also include the generators for the spinor
  irreps of dimension 4 and 6, and those of 2Td, 2Oh and 2Ih name them. The record also holds the couplings of
  each spinor level and of the spins 1/2 and 3/2 to polar and axial quantities up to rank 4.
- Electronic levels: the spin–orbit levels of its terms and the jj configurations of its spinor levels.

The record of a section holds its lift bits, its identification and its lattice.

The record of each of the seven continuous preimages and the files that it names hold these contents, by part of
its document:

- The group: the class space, and the fundamental domain of its image with the volumes of the group and of the
  domain.
- Representations: its spinor families, each with a half-integer index, and the fusion and Clebsch–Gordan coupling
  rules of the products with a spinor factor. For SU2, the Clebsch–Gordan coefficients of every product with a
  half-integer factor, J_1 ≤ J_2 ≤ 10, are in one file for each 2J_1. The record of SU2 also holds the Wigner d
  matrices for J ≤ 19/2.
- Subgroups: for the five axial continuous preimages, the restriction to their closed subgroups. The records of
  SU2 and Pinminus3 hold their closed subgroups with their normalizers and centralizers, and the rules of the
  restriction to them.
- Angular momentum: the subduction from Pin⁻(3) and the symmetry-adapted bases at half-integer J.
- Spinors and tensors: its spin–orbitals, its invariant binary forms in the spin kets and the couplings of the
  levels of its spinor families, with rules for every index. The spin–orbitals of SU2 are those of the s, p, d and
  f shells in the jj form, the states |l j m⟩ (the spinor spherical harmonics).
- Electronic levels: the spin–orbit levels of its terms and the jj configurations of its spinor levels.

### Files of volume II

The files of the double point groups are in the folder `double/`.

| path | content |
|---|---|
| `double/data/json/<K>.json` | the record of each group (116) |
| `double/data/gap/`, `wolfram/`, `sympy/`, `latex/`, `pdf/` | the record in the other formats, as for the point groups (the literal is bound to `o3d`) |
| `double/data/double_groups.json` | the lattice of the 112 Pin⁻(3)-conjugacy classes of the double point groups |
| `double/data/clebsch_gordan/SU2/<NN>.json` | the Clebsch–Gordan coefficients of SU(2) with a half-integer factor, one file for each NN = 2J_1 in two digits (00 to 19) |
| `double/data/symmetry_adapted_bases/<2G>/2J001.json.gz` … `2J021.json.gz` | symmetry-adapted bases, 2J = 1, 3, …, 21, of 2T, 2Th, 2Td, 2O, 2Oh, 2I, 2Ih |
| `double/data/level_couplings/<2G>.json.gz` | the coupling tensors of the spinor levels of each preimage, whose counts, series and properties its record holds (`level_couplings`) |
| `double/schema/` | JSON Schemas of the preimages, the sections and the continuous preimages, and of the other files of the folder |

The bases for 2J = 23, 25, …, 121 are not in the repository. They are attached to the release `double-bases` as
one archive for each group, `<2G>_2J023-2J121.tar`, which unpacks in the folder `double/`
(`tar -xf 2I_2J023-2J121.tar -C double`). The stage `store --catalogue double --twoJ 23-121` also computes them,
in about 13 h of CPU time for 2I.

## Volume III: magnetic point groups

The magnetic point groups are the closed subgroups of the parent O(3)1′ up to conjugacy, the group of the elements
of O(3) and of their products with time reversal Θ (magnetic/CONVENTIONS.md, sections 30 to 38). Over each point
group G lie groups of three magnetic types:

- G itself, of magnetic type I, the point group of volume I.
- G1′ = G × {E, Θ}, of magnetic type II, which contains time reversal (98 records, such as C3v-1p).
- G(H), of magnetic type III, for a subgroup H of index 2 in G: the elements of H and the products of time
  reversal with the other elements of G (172 records, one for each O(3)-conjugacy class of H, such as C3v-C3).

The numbering of magnetic/CONVENTIONS.md continues those of rotation/CONVENTIONS.md and double/CONVENTIONS.md.
Of the 270 records, 14 are those of the continuous groups, such as Cinfv-Cinf and O3-SO3. A record names each
value that it takes from a record of the point groups by a pointer `"rotation/<G>#<JSON pointer>"`. It stores the
values that it derives from them by a rule, such as the characters of its corepresentations.

The record of each finite group and the files that it names hold these contents, by part of its document:

- The group: the Schoenflies and magnetic Hermann–Mauguin symbols, the groups G and H, the abstract group and its
  GAP identifier, the groups by which the elements move a polar or an axial vector even or odd under time reversal,
  and the normalizer and the centralizer in O(3)1′.
- Representations: the corepresentations, each with its case (a), (b) or (c) and its matrix N, the
  corepresentation table, the symmetrized powers, and the products with their Clebsch–Gordan coefficients. A copy
  whose first columns are a block of the table of H times 1 or i is a pointer to that block with its phase.
- Subgroups: the subgroup lattice with the magnetic type of each class of subgroups, and in magnetic type III the
  restriction of each irrep of G over ℝ to the group and the irreps of G over ℝ in the Hermitian operators on each
  level of dimension 2 or more.
- Angular momentum: the restriction of each irrep of O(3)1′ to the group, for J ≤ 6.
- Tensors: the tensor properties odd under time reversal that the group allows, its multipoles, the couplings of
  each level and of the spins 1 and 2 to the quantities of the four kinds up to rank 4, the invariant polynomials
  in two vectors of every pair of the four kinds, two of one kind included, and the invariant polynomials of each
  corepresentation (its Molien series and the generators that the group fixes).

The record of each continuous group holds the same contents for its families of corepresentations, with their
indicators as Haar integrals, and its closed subgroups in place of a subgroup lattice. Each record names its
preimage in volume IV (`group.preimage`).

### Files of volume III

The files of the magnetic point groups are in the folder `magnetic/`.

| path | content |
|---|---|
| `magnetic/data/json/<M>.json` | the record of each group (270), named `<G>-1p` for G1′ and `<G>-<H>` for G(H) |
| `magnetic/data/gap/`, `wolfram/`, `sympy/`, `latex/`, `pdf/` | the record in the other formats, as for the point groups (the literal is bound to `o3m`) |
| `magnetic/data/magnetic_groups.json` | each record with its magnetic type, its symbols, G and H, and the records of one class under two names (`aliases`) |
| `magnetic/data/level_couplings/<M>.json.gz` | the coupling tensors of the levels of each group, whose counts, series and properties its record holds (`level_couplings`) |
| `magnetic/schema/` | JSON Schemas of the finite and the continuous records, and of the other files of the folder |

## Volume IV: magnetic double point groups

The magnetic double point groups are the closed subgroups of the parent Pin⁻(3)1′, the group of the elements of
Pin⁻(3) and of their products with time reversal Θ, in which Θ² is the element Ē
(magnetic-double/CONVENTIONS.md, sections 40 to 49). Over each magnetic point group M of volume III lies its
preimage 2M:

- over G1′, the preimage 2G1′ of magnetic type II (98 records, such as 2C3v-1p);
- over G(H), the preimage 2G(H) of magnetic type III (172 records, such as 2C3v-C3), whose elements are those of
  2H and the products of Θ with the other elements of 2G;
- over a point group G, of magnetic type I, the preimage 2G of volume II.

The 39 sections are the subgroups of magnetic type III that the projection onto O(3)1′ maps one to one onto their
image, one record for each class of them (such as C3v-C3 and the second class D1d-S2b). The numbering of
magnetic-double/CONVENTIONS.md continues those of the other three volumes. Of the 309 records, 14 are those of the
continuous preimages, such as 2Cinfv-Cinf and 2O3-SO3. A record names each value that it takes from a record of
volumes II and III by a pointer, as `"double/2C3v#<JSON pointer>"` and `"magnetic/C3v-C3#<JSON pointer>"`, and
stores the values that it derives from them by a rule.

The record of each finite preimage and the files that it names hold these contents, by part of its document:

- The group: the symbols, the magnetic group that it covers, the preimages 2G and 2H, the abstract group and its
  GAP identifier, the normalizer and the centralizer in Pin⁻(3)1′, the classes with their signs, and the order,
  inverse and square of the antiunitary elements under the law of Pin⁻(3)1′. In magnetic type III, `frame` and
  `monomorphism` place the elements of 2H in 2G.
- Representations: the spinor corepresentations, on which Ē acts as −1, each with its case (a), (b) or (c) and
  its matrix N, the corepresentation table, the symmetrized powers, and the products with a spinor factor with
  their Clebsch–Gordan coefficients. The corepresentations on which Ē acts as +1 are those of volume III.
- Subgroups: the subgroup lattice, the preimages and the sections of 2M, and in magnetic type III the splitting of
  the spinor corepresentations of 2G1′ and the irreps of G over ℝ in the Hermitian operators on each spinor level of
  dimension 2 or more.
- Angular momentum: the multiplicities of the spinor corepresentations in the irreps of Pin⁻(3)1′ for J ≤ 13/2.
- Spinors and tensors: the couplings of each spinor level and of the spins 1/2 and 3/2 to the quantities of the four
  kinds of volume III up to rank 4, the spin–orbitals of the s, p, d and f shells (those of volume II in magnetic
  type II), and the invariant polynomials: the binary forms in the spin kets that the group fixes, with their
  relation, real form and semi-invariants, the Molien series of the spinor corepresentations, and for the groups
  over 2O, 2Td, 2Oh, 2I, 2Ih, 2T and 2Th the invariants of the spinor levels of dimension 4 and 6.

An element of 2M acts on vectors, tensors and the functions of the directions as its image in M does, so volume
III sets those contents. A section record holds its lift bits and its identification, and points to the records of its
image M and of its preimage for the rest (magnetic-double/CONVENTIONS.md, section 47). The record of each continuous
preimage holds the same contents as a finite one for its families of spinor corepresentations, with its closed
subgroups in place of a subgroup lattice.

### Files of volume IV

The files of the magnetic double point groups are in the folder `magnetic-double/`.

| path | content |
|---|---|
| `magnetic-double/data/json/<2M>.json` | the record of each preimage (270), named `2<M>` (2C3v-1p, 2C3v-C3), and of each section (39), named as its image in volume III |
| `magnetic-double/data/gap/`, `wolfram/`, `sympy/`, `latex/`, `pdf/` | the record in the other formats, as for the point groups (the literal is bound to `o3md`) |
| `magnetic-double/data/magnetic_double_groups.json` | each record with its kind, its magnetic type, its symbols, the magnetic group that it covers and 2G |
| `magnetic-double/data/level_couplings/<2M>.json.gz` | the coupling tensors of the spinor levels of each preimage, whose counts, series and properties its record holds (`level_couplings`) |
| `magnetic-double/schema/` | JSON Schemas of the finite, the continuous and the section records, and of the other files of the folder |

## Groups

A point group is named by its Schoenflies symbol without underscores and parentheses:

- C1 … C12, S2, S4, …, S24, C1h … C12h, C1v … C12v, D1 … D12, D1h … D12h, D1d … D12d.
- T, Th, Td, O, Oh, I, Ih.
- Cinf, Cinfh (also written S_inf), Cinfv, Dinf, Dinfh, SO3 (SO(3), also written K), O3 (O(3), also
  written K_h).

The N = 1 groups keep their systematic names, and their usual names are C1 = C_1, C1h = C1v = C_s, D1 = C_2,
D1h = C_2v, D1d = C_2h and S2 = C_i. The records of one O(3)-conjugacy class name each other in
`group.o3_conjugates`, and each lists the other names of the class in `group.alternative_names`.

A preimage takes the name of its image with the prefix 2 (2C3v), except SU2 and Pinminus3, the preimages of SO3
and O3. A section keeps the name of its image (C3), with b appended in the second class over an S_2N with N odd
(S6b).

A magnetic point group takes the names of its point groups: `<G>-1p` for G1′ (C3v-1p) and `<G>-<H>` for G(H)
(C3v-C3, O3-SO3). A magnetic double point group takes the name of the magnetic point group M that it covers with
the prefix 2 (2C3v-1p, 2C3v-C3, 2O3-SO3), and a section takes the name of its image (C3v-C3), with b appended in the
second class (D1d-S2b).

## Formats

- JSON: the records, from which every other format is generated.
- GAP, Wolfram Language, SymPy: each record as one literal bound to `o3t`, to `o3d` in volume II, to `o3m` in
  volume III and to `o3md` in volume IV (`Read("rotation/data/gap/T.g");`, `Get["rotation/data/wolfram/T.wl"]`,
  `runpy.run_path("rotation/data/sympy/T.py")`).
- LaTeX and PDF: each record typeset with its subgroups (the subgroup lattice of a finite group as a table and a
  Hasse diagram, and the closed subgroups of a continuous group).
- gzipped JSON: the symmetry-adapted bases.

CONVENTIONS.md section 18 gives the details.

## Conventions

The definitions the data need are in rotation/CONVENTIONS.md (sections 0 to 19, the point groups),
double/CONVENTIONS.md (sections 20 to 29, the double point groups), magnetic/CONVENTIONS.md (sections 30 to 38,
the magnetic point groups) and magnetic-double/CONVENTIONS.md (sections 40 to 49, the magnetic double point groups),
each also typeset as a PDF. Section 0 holds the common notation of the documents. The index of notation at the end
of rotation/CONVENTIONS.md lists this notation and selected symbols of the sections, each with the section that
defines it. Volumes II to IV have their own indexes of notation, at the ends of double/CONVENTIONS.md,
magnetic/CONVENTIONS.md and magnetic-double/CONVENTIONS.md.

A program or an AI agent that reads the records needs these ten conventions first, each with its sections in
CONVENTIONS.md:

1. Points are rows: an element g moves the point r to r P(g), and `multiplication_table[g][h]` is the element that
   applies g first, then h. On column vectors the matrices are P(g)ᵀ, with every product in the reverse order
   (sections 4.1 and 4.3).
2. An element acts on a function at the moved point, (g f)(r) = f(r P(g)). On the kets |J m⟩ it acts by U(g⁻¹) of
   section 9, so R_z(φ)|J m⟩ = e^(imφ)|J m⟩ (sections 4.1 and 9).
3. Irrep matrices multiply as D(g) D(h) = D(gh). Where a function moves with the points, the same kets carry D(g)†
   and the characters χ(g)*, so the two rows of a complex pair exchange (section 4.3). The residues of m distinguish
   the two irreps of a pair whose kets have unequal residues (sections 4.3 and 14).
4. Where a function moves with the points, the zyz Euler angles of an element are (γ, β, α) of its `euler`, in this
   order (section 4.3).
5. In volume II, `matrix` is the transpose of the SU(2) part, and (U, ε) acts on the spinor kets by D^J(U)†, times
   p when ε = −1 (sections 21.2 and 26.1).
6. Time reversal Θ is the complex conjugation of a function in all four volumes. On the kets Θ|J m⟩ =
   (−1)^m |J −m⟩, and (−1)^(J−m) |J −m⟩ on the spinor kets, where Θ² = Ē. Every block of the symmetry-adapted
   bases is adapted to it (sections 14, 26.1, 31 and 41.1).
7. Every value is exact, a q, sqrt or cyc value (section 8). The power-basis sum of a cyc value can cancel up to 17
   digits, so a program evaluates it in high precision.
8. The copies of an irrep follow the echelon rule from m = −J and are exact in the files. In floating point that
   step is ill-conditioned, with a condition number of about 10⁸ for O at J = 60, so a program reads the files
   (section 14.2).
9. In a work that lets a function move with the points, the functions with the `bethe` or `bilbao` symbol of a
   complex irrep are those of its conjugate (section 6.5).
10. A program takes its numbers from the records in JSON, GAP, Wolfram Language or SymPy. The PDFs and the site set
    only part of each record, in typeset form.

The records keep one convention throughout, while many works and programs write a point as a column and let a
function move with the points. Section 4.3 of rotation/CONVENTIONS.md gives the dictionary between the two, which
changes no stored value. In SymPy, this function reads the tables of a record in that convention:

```python
def common(rec):
    """The element-level tables of a record where a function moves with the points (CONVENTIONS.md, section 4.3)."""
    els = rec["elements"]["items"]; mt = rec["elements"]["multiplication_table"]
    S = [Matrix(e["matrix"]).T for e in els]                      # the matrix of g on a column
    after = lambda g, h: mt[h][g]                                 # the element that applies h first, then g
    D = {i["id"]: [Matrix(m).H for m in i["matrices"]["by_element"]] for i in rec["character_table"]["irreps"]}
    chi = {i["id"]: [conjugate(c) for c in i["chi"]] for i in rec["character_table"]["irreps"]}
    euler = [(e["euler"]["gamma"], e["euler"]["beta"], e["euler"]["alpha"]) for e in els]
    return S, after, D, chi, euler
```

It needs `from sympy import Matrix, conjugate` and a record of the point groups, such as
`runpy.run_path("rotation/data/sympy/T.py")["o3t"]`.

Element names (E, i, C_2, 2C_3, S_24^7, σ_h, C_∞(φ)) are set in one font. The LaTeX writes them through the
commands `\cls`, `\comp` and `\elt`, which all print `\eltfont`. In `generator/formats/notation.py`,
`ELEMENT_FONT` picks the font among these values:

- `"sans-oblique"`: Computer Modern Sans slanted, with the σ of sansmathfonts.
- `"regular"`: the math italic of the variables.
- `"text-italic"`: the italic of the text.

Changing the font means setting `ELEMENT_FONT`, rewording the clause on the element font in section 0.2 of
CONVENTIONS.md and running the stages `formats` and `pdf`. Another font is one more entry of `ELEMENT_FONTS`,
whose preamble lines end with the definition of `\eltfont`.

In `"sans-oblique"` the letters that stand for elements (g, h, Q, R and ξ, listed in `ELEMENT_LETTERS`) are
math symbols of the same font, so the LaTeX writes them as letters. In a symbol that stands for no element, such
a letter is written `\mathnormal{h}`, and the registry refuses the symbol otherwise (`check_letters`).

CONVENTIONS.md marks each element name and each of these letters with `\mathsfit{...}`, which GitHub sets in a
sans-serif italic and CONVENTIONS.pdf sets in the font of `ELEMENT_FONT`. The generated blocks, the lint and
the width estimates read this mark from `ELEMENT_MD` in `generator/formats/notation.py`. Changing the mark for
GitHub means changing `ELEMENT_MD` and replacing the marks in the prose of CONVENTIONS.md (one substitution).

## Building

The build has these requirements (`requirements.txt`):

- Python ≥ 3.12, with the standard library only.
- for the web stage (the site), also fontTools ≥ 4.52, which removes hints from the fonts that the site serves.
- for the PDF stage, `pdflatex` (TeX Live 2025) with the packages cmap, geometry, amsmath, amssymb, booktabs,
  longtable, array, ragged2e, multicol, multirow, xcolor, fancyhdr, tikz and hyperref. The documents of
  volume II also need nicefrac, and the volume stage also needs accsupp.
- for the PDF stage, also the fonts of sansmathfonts (for the element font `"sans-oblique"`).

Loading `rotation/data/sympy/*.py` needs SymPy.

The stages run from the repository root, and the table gives their approximate times on one workstation. Every
stage writes in the folder of the catalogue that `--catalogue` names, `rotation` by default, except `index`, the
volume stage and the file `REFERENCES.pdf` of `pdf`, which write at the repository root, and `widths`, which writes
in `generator/data/`:

| command | writes | time |
|---|---|---|
| `python3 -B -m generator.build records` | `rotation/data/json/` (the finite records with their subgroup lattices) and `rotation/data/point_groups.json` | 7 min |
| `python3 -B -m generator.build bases [--jobs N]` | the bases of Th, Td, Oh, Ih (from those of T, O, I), for every J present | 1 min with 4 jobs (J ≤ 10) |
| `python3 -B -m generator.build formats` | `rotation/data/gap/`, `rotation/data/wolfram/`, `rotation/data/sympy/`, `rotation/data/latex/`, and in CONVENTIONS.md section 0.1 and the index of notation (from the notation's registry) | 20 s |
| `python3 -B -m generator.build pdf [--jobs N]` | `rotation/data/pdf/`, `rotation/CONVENTIONS.pdf` and `REFERENCES.pdf` | 2 min, 40 s with 4 jobs |
| `python3 -B -m generator.build schema` | `rotation/schema/` | 1 s |
| `python3 -B -m generator.build index` | `index.json` | 2 s |
| `python3 -B -m generator.build widths` | `generator/data/label_widths.json`, TeX's widths of the labels of the matrices of products of the four catalogues (not a stage of `all`) | 6 s |
| `python3 -B -m generator.build all [--jobs N]` | all of the above, in this order | 8 min with 4 jobs |
| `python3 -B -m generator.build volume [--out PATH]` | `point-group-atlas.pdf`, the volume (below) | 1 min |

A document sets its products as a matrix when the matrix fits the width of the text (CONVENTIONS.md section 18).
That width comes from TeX's widths of the labels, which the stage `widths` measures for the four catalogues in one
pdflatex run and writes to `generator/data/label_widths.json`. The stage `formats` reads this file and stops on a
label without a width.

The volume stage sets the conventions, the 98 documents, the references that the volume cites and the index of
notation in one PDF. Each volume lists only the works that it cites, each with its label in REFERENCES.pdf. The
volume opens on a title sheet and a pictorial contents. The title sheet shows the title on a grid of three rows and
the commit that the volume is built from. The contents gives every group's symbol and sheet number, with its figure
where it has one (CONVENTIONS.md section 18). The groups come as on the site: the families C_N, S_2N, C_Nh, C_Nv,
D_N, D_Nh and D_Nd, each by increasing N, then T, T_h, T_d, O, O_h, I and I_h, then the seven continuous groups.

The records of the seven exceptional groups read the bases of T, O and I for J ≤ 10 in
`rotation/data/symmetry_adapted_bases/{T,O,I}/`. The stage `bases` derives the other groups' bases from every J
of T, O and I that is present. The stage `store` computes the files of T, O and I:

    python3 -B -m generator.build store [--jobs N] [--groups T,O,I] [--J 0-60]
    python3 -B -m generator.build all --with-store [--jobs N]

The command `all --with-store` builds everything from scratch for J = 0, 1, …, 60, in this order: records,
store, records again, then the other stages. The store is the costly stage: about 10 min of CPU time for T
and O together and about 14 h for I, of which J = 60 alone takes about 55 min. The adaptation of the copies to time
reversal (CONVENTIONS.md section 14.2) is about 1 h of the time of I and 4 min of that of J = 60. A job of I at high J
needs about 1.2 GB of memory, and 4 jobs take about 3.8 h. The stage `store --J 11-60` followed by `bases` reproduces
the release archives.

Without the bases of T, O and I for J ≤ 10, the stage `records` writes the seven exceptional records without
`subduction_basis` and exits with status 3. In that case the command `all` (without `--with-store`) writes
nothing and exits with status 3.

With `--catalogue double` the stages write in `double/`:

- `records`: all 116 records and `double/data/double_groups.json` (about an hour, most of it 2Ih and 2I).
- `store [--jobs N] [--twoJ 1-121]`: the bases of the exceptional preimages (2J ≤ 21 in about 6 min).
- `formats`, `pdf` and `schema`: as above.

The couplings of a level of volume I read the records of volume II, so on a clean tree the stage `records` stops at
them: run `records --catalogue double` after it, then `records` again.

The stage `volume --catalogue double` writes `point-group-atlas-double.pdf`, with the conventions of the point
groups before those of the double point groups and a contents without figures. Its groups come as on the site:
the preimages family by family, then the exceptional preimages, the continuous preimages and the sections.

With `--catalogue magnetic` the stages write in `magnetic/`, from the records of the point groups:

- `records`: all 270 records and `magnetic/data/magnetic_groups.json` (about 5 min).
- `formats`, `pdf` and `schema`: as above.

The stage `volume --catalogue magnetic` writes `point-group-atlas-magnetic.pdf`, with the conventions of the point
groups before those of the magnetic point groups and a contents without figures. Its groups come as on the site,
by their point group G in the order of volume I, each G1′ before the groups G(H).

With `--catalogue magnetic-double` the stages write in `magnetic-double/`, from the records of volumes II and III:

- `records`: all 309 records and `magnetic-double/data/magnetic_double_groups.json` (about 50 min, most of it
  2Ih-1p and 2Ih-I).
- `formats`, `pdf` and `schema`: as above.

The stage `volume --catalogue magnetic-double` writes `point-group-atlas-magnetic-double.pdf`, with the conventions
of the point groups before those of the magnetic double point groups and a contents without figures. Its groups
come as on the site, as in volume II: the preimages family by family in the order of volume III, then the exceptional
preimages, the continuous preimages and the sections, in the order of their images.

## References

REFERENCES.pdf (typeset from REFERENCES.md) lists every reference of the atlas, and references.bib gives them in
BibTeX. Each volume lists the references that it cites, with the labels of REFERENCES.pdf. On the site, `references/`
lists every reference, and the folder `references/` of each volume, such as `double/references/`, those that it cites.

## License

All rights reserved (`LICENSE`), with one permission: anyone may download the files, keep copies and test
software, tables or calculations against them. A test may read the files or quote individual values from them,
citing the atlas and the commit. The repository is shared for community review: comments, corrections and
suggestions are welcome through GitHub Issues. An error has its own form
([Report an error](https://github.com/valbert4/point-group-atlas/issues/new?template=error.yml),
linked at the foot of the site with the address filled in). The file `generator/web/OFL.txt` is the SIL Open
Font License 1.1 of the STIX Two fonts, which the site serves beside them.
