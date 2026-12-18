# Conventions

This document defines the conventions of the records of the magnetic double point groups, the closed subgroups of the
parent $`\mathsf{Pin^{-}(3)1'}`$ that contain $`\bar{\mathsfit{E}}`$, up to conjugacy, and of the sections over them
(section 40.1). It continues the conventions of the point groups (`rotation/CONVENTIONS.md`), of the double point
groups (`double/CONVENTIONS.md`) and of the magnetic point groups (`magnetic/CONVENTIONS.md`). The files of conventions
are numbered as one: sections 0 to 19, 20 to 29 and 30 to 38 are in those files, in that order, and sections 40 to 49 in
this one. It cites their sections by number and uses their notation, adding the law of the elements (section 40.2) and
the spinor corepresentations (section 42). A record of this catalogue names each value that it takes from a record of
those catalogues by a pointer (section 40.4). It stores the values that it derives from them by a rule, such as the
characters of its corepresentations (section 43).

## 40. The parent and the records

### 40.1 The parent

The parent $`\mathsf{Pin^{-}(3)1'}`$ is the group of the elements of $`\mathsf{Pin^{-}(3)}`$ (section 20.1) and of
their products with time reversal $`\varTheta`$. Time reversal commutes with every element of
$`\mathsf{Pin^{-}(3)}`$, and its square is $`\varTheta^2 = \bar{\mathsfit{E}}`$, the element that multiplies a ket of
half-integer $`J`$ by $`-1`$ (section 26.1). The covering map of section 20.1, which carries $`\varTheta`$ to
$`\varTheta`$, carries the parent onto $`\mathsf{O(3)1'}`$ (section 30.1), with the kernel
$`\{\mathsfit{E}, \bar{\mathsfit{E}}\}`$. An element of $`\mathsf{Pin^{-}(3)}`$ is unitary, and its product with
$`\varTheta`$ is antiunitary.

A closed subgroup of the parent that contains $`\bar{\mathsfit{E}}`$ is the preimage of its image, a magnetic point
group $`\mathsf{M}`$ (section 30.1). The other closed subgroups are the sections of section 47. The preimage of a group
$`\mathsf{G}`$ of magnetic type I is the preimage $`\mathsf{2G}`$ of section 20.2, and the records of the double point
groups hold it. This catalogue holds the preimages of the groups of magnetic types II and III:

- Magnetic type II: $`\mathsf{2G1'} = \mathsf{2G} \cup \varTheta\,\mathsf{2G}`$, the preimage of $`\mathsf{G1'}`$.
- Magnetic type III: $`\mathsf{2G}(\mathsf{H}) = \mathsf{2H} \cup \varTheta(\mathsf{2G} \setminus \mathsf{2H})`$, the
  preimage of $`\mathsf{G}(\mathsf{H})`$.

### 40.2 Elements and classes

An element of the parent is a pair $`(\mathsfit{x}, t)`$ of an element $`\mathsfit{x}`$ of $`\mathsf{Pin^{-}(3)}`$ and
$`t = 0`$ or 1, the element $`\mathsfit{x}`$ itself for $`t = 0`$ and its product with $`\varTheta`$ for $`t = 1`$.
Since $`\varTheta`$ and $`\bar{\mathsfit{E}}`$ are central, two elements multiply by the law

```math
(\mathsfit{x}, t)(\mathsfit{y}, u) = (\bar{\mathsfit{E}}^{\,tu}\,\mathsfit{x}\mathsfit{y},\ t + u \bmod 2),
```

where $`\mathsfit{x}\mathsfit{y}`$ is the product of the table of a preimage (section 21.2). In magnetic type III,
$`t = 1`$ exactly when the image of $`\mathsfit{x}`$ lies outside $`\mathsf{H}`$, so the element $`\mathsfit{x}`$ of
$`\mathsf{2G}`$ labels one element of $`\mathsf{2G}(\mathsf{H})`$. The product of two labels of antiunitary elements is
then $`\bar{\mathsfit{E}}`$ times their product in the table of $`\mathsf{2G}`$. In magnetic type II both values of
$`t`$ occur over every element of $`\mathsf{2G}`$. An antiunitary element of label $`\mathsfit{x}`$ thus has the square
$`\bar{\mathsfit{E}}\mathsfit{x}^2`$ and the inverse of label $`\bar{\mathsfit{E}}\mathsfit{x}^{-1}`$.

An element of the group conjugates as its label does in $`\mathsf{2G}`$. Thus a class of the group is a class of
$`\mathsf{2G}`$ inside $`\mathsf{2H}`$, of unitary elements, or the products of $`\varTheta`$ with a class of
$`\mathsf{2G}`$ outside $`\mathsf{2H}`$. In magnetic type II every class of $`\mathsf{2G}`$ gives both. The order of an
antiunitary element, the classes of its inverse and of its square, and whether it is conjugate to its inverse follow
from the law. They can differ from those of its label in $`\mathsf{2G}`$. In
$`\mathsf{2C_{2}}(\mathsf{C_{1}})`$ every element but $`\mathsfit{E}`$ has the order 2, whereas the preimage
$`\mathsf{2C_{2}}`$ is cyclic of order 4.

The field `antiunitary_classes` has one entry for each class of $`\mathsf{2G}`$ whose elements label antiunitary
elements, in the order of the record of $`\mathsf{2G}`$. These classes are those outside $`\mathsf{2H}`$ in magnetic
type III, and every class in magnetic type II. Each entry has these fields:

- `class`: the id of the class of $`\mathsf{2G}`$.
- `element_order`: the order of the antiunitary elements over the class.
- `inverse_class`: the id of the class of $`\mathsf{2G}`$ that labels their inverses.
- `power_map`: the id of the class of $`\mathsf{2G}`$ that holds their squares.
- `ambivalent`: whether each of them is conjugate to its inverse.

In magnetic type III the field `signs` lists the classes of $`\mathsf{2G}`$ in the order of its record, as in
section 30.1. Each entry has its `class`, its `elements` and the `sign` $`\theta`$ of the elements of the group over
them.

### 40.3 Names

The record of a preimage is named `2M`, the prefix 2 followed by the name of the record of $`\mathsf{M}`$
(section 30.2), such as `2C3v-C3` and `2C3v-1p`. A section record takes the name of the record
of its image, with `b` appended in its second class (section 47), such as `C2h-S2b`. The Schoenflies symbol of a
preimage is that of $`\mathsf{M}`$ with the prefix 2, such as $`\mathsf{2C_{3v}}(\mathsf{C_{3}})`$ and
$`\mathsf{2C_{3v}1'}`$, except for the preimages of $`\mathsf{SO(3)1'}`$, $`\mathsf{O(3)1'}`$ and
$`\mathsf{O(3)}(\mathsf{SO(3)})`$ (section 40.5). Its magnetic Hermann–Mauguin symbol is that of $`\mathsf{M}`$
(section 30.2) with the prefix `^d`, the mark of a double group in [EBW+17], such as `^d3m'`.

### 40.4 Pointers

Pointers are as in section 18.1. A record of this catalogue names each value that it takes from a record of the point
groups, of the double point groups or of the magnetic point groups by a pointer, such as
`"double/2C3#/character_table/irreps"`. A pointer to a record of this catalogue has the name of that record, such as
`"magnetic-double/2C3v-C3#"`. The pointer fields, named for what they replace, name these values:

- `cover_of` (in `group`): the record of $`\mathsf{M}`$ among the magnetic point groups.
- `G` and `H` (in `group`): the records of $`\mathsf{2G}`$ and $`\mathsf{2H}`$ among the double point groups.
- `unitary_irreps`: the irreps of $`\mathsf{2H}`$, those of $`\mathsf{2G}`$ in magnetic type II.
- `vector_corepresentations` and `vector_products`: the corepresentations of $`\mathsf{M}`$ and their products
  (sections 32.1 and 38).
- `N` (magnetic type II): a block of the table of $`\mathsf{2G}`$ (section 42.2).
- `frame` (magnetic type III): the frame $`F`$ of the record of $`\mathsf{M}`$ (section 30.3).
- `two_vectors` and `vector_pairs` (in `invariants`): the invariants of $`\mathsf{M}`$ in two vectors (section 35.1).
- `pointer` (in `clebsch_gordan`): a coupling of the table of $`\mathsf{2H}`$ (section 46).
- `lattice` and `record` (in `subgroup_lattice`): the values of section 48.
- `image`, `section_of` and the other pointers of a section record: the values of section 47.

The field `node` (in `group`, magnetic type III) is the id of the node of $`\mathsf{2H}`$ in the subgroup lattice of
$`\mathsf{2G}`$ (section 28.1). Its representative is the preimage of the representative of the node of
$`\mathsf{H}`$ that the record of $`\mathsf{M}`$ names (section 30.4). The frame carries the record of
$`\mathsf{2H}`$ onto that node. The element $`(U, \varepsilon)`$ of the record of $`\mathsf{2H}`$ (section 21.2) is
the element $`(V U V^{\dagger}, \varepsilon)`$ of $`\mathsf{2G}`$. Here $`V`$ is either lift of $`F`$ to the group
$`\mathsf{SU(2)}`$ of the unitary $`2 \times 2`$ matrices of determinant 1 (section 20.1). This monomorphism covers
the monomorphism of the node of $`\mathsf{H}`$. Where $`F`$ is not the identity, it can differ from the monomorphism of
the node of $`\mathsf{2H}`$ (section 12.1) by the factor $`\bar{\mathsfit{E}}`$, such as on the reflections in
$`\mathsf{2D_{3d}}(\mathsf{C_{3v}})`$. The field `monomorphism` (magnetic type III) holds it: entry $`k`$ of its `map` is
the index in $`\mathsf{2G}`$ of the element of index $`k`$ of the record of $`\mathsf{2H}`$.

### 40.5 The `group` block

The `group` block of a record of a preimage has these fields:

- `symbol` and `hermann_mauguin`: the symbols of section 40.3.
- `alternative_names` (the preimages of $`\mathsf{SO(3)1'}`$, $`\mathsf{O(3)1'}`$ and
  $`\mathsf{O(3)}(\mathsf{SO(3)})`$): a list of one object with the `symbol` of $`\mathsf{M}`$ with the prefix 2, such
  as `"2O(3)1'"`, and the `source` null (section 20.4).
- `magnetic_type`: `"II"` or `"III"`, that of $`\mathsf{M}`$.
- `cover_of`, `G` and, in magnetic type III, `H` and `node`: the pointers and the node of section 40.4.
- `symmetry_number`: the pointer to the `symmetry_number` of the record of $`\mathsf{G}`$ among the point groups
  (section 2.2).
- `abstract_type` and `gap_smallgroup_id`: the isomorphism class of the group and its identifier, as in section 2.2,
  the identifier computed in the group with the law of section 40.2. A value equal to that of the record of
  $`\mathsf{2G}`$ is the pointer to it. The group $`\mathsf{2C_{2}}(\mathsf{C_{1}})`$ is
  $`\mathsf{Z_{2}} \times \mathsf{Z_{2}}`$, whereas $`\mathsf{2C_{2}}`$ is $`\mathsf{Z_{4}}`$.
- `normalizer`, `centralizer`: the normalizer and the centralizer of the group in the parent, each with its `symbol`,
  and with `index` and `normalizer_index` as in section 2.2.

The normalizer of the group is the preimage of the normalizer of $`\mathsf{M}`$ (section 30.4), of the same `index`.
Since $`\varTheta`$ and $`\bar{\mathsfit{E}}`$ are central, the centralizer of the group is the group
$`\mathsf{2C1'}`$ over the centralizer $`\mathsf{2C}`$ of $`\mathsf{2G}`$ (section 20.4). Its `normalizer_index` is the
index of the centralizer of $`\mathsf{M}`$ in its normalizer (section 30.4) times that of $`\mathsf{2C}`$ in the
normalizer of $`\mathsf{2G}`$ (section 20.4). That product is divided by the index of the centralizer of
$`\mathsf{G}`$ in its normalizer (section 2.2). A `symbol` writes the preimages of $`\mathsf{SO(3)1'}`$,
$`\mathsf{O(3)1'}`$ and $`\mathsf{O(3)}(\mathsf{SO(3)})`$ as `"SU(2)1'"`, `"Pin^-(3)1'"` and `"Pin^-(3)(SU(2))"`, as
the preimages of $`\mathsf{SO(3)}`$ and $`\mathsf{O(3)}`$ are written $`\mathsf{SU(2)}`$ and $`\mathsf{Pin^{-}(3)}`$
(section 20.2).

An element of the group acts on vectors, tensors and the functions of the directions as its image in $`\mathsf{M}`$
does, since $`\bar{\mathsfit{E}}`$ acts on them as the identity. A record of this catalogue therefore repeats none of
the images, tensor properties, invariants and orbifold of $`\mathsf{M}`$ (sections 31.2 and 35), all of them in the
record of $`\mathsf{M}`$.

### 40.6 Files

The files of this catalogue are in the folder `magnetic-double/`, laid out and written as in section 18:

- `data/json/<2M>.json` and `data/json/<M>.json`: the records of the preimages and of the sections.
- `data/level_couplings/<2M>.json.gz`: the couplings of the spinor levels of a preimage (sections 45.2 and
  49.7).
- `data/gap/`, `data/wolfram/`, `data/sympy/`, `data/latex/` and `data/pdf/`: the records in the other formats, the
  literal of each GAP, Wolfram and SymPy file bound to `o3md`.
- `data/magnetic_double_groups.json`: one entry for each record.
- `CONVENTIONS.pdf`.
- `data/pdf/numbers.json`: the numbers that the PDFs print (section 18).
- `schema/<format>.schema.json`: the JSON Schema of each format, derived from all its files.

An entry of `data/magnetic_double_groups.json` has the `id` of its record, its `kind` (`"preimage"` or `"section"`),
`magnetic_type`, `symbol`, `hermann_mauguin` and the name `M` of the record of $`\mathsf{M}`$. An entry of a preimage
also has `G`, and in magnetic type III `H` and `node`, and an entry of a section has `section_of`. The file also holds
`magnetic_type_I`, the pointer to the double point groups, and `aliases` (section 15.2). These map each preimage and
each section over a group in a second setting to the record of its class, a section of the second class to the second
class. Its `counts` give the records, the classes, the preimages of each magnetic type and the sections. The `schema`
of a file is `"point-group-atlas/magnetic-double/<format>/1"`. Here `<format>` is `group` for the record of a finite
preimage, `group-continuous` for that of a continuous one and `section` for that of a section. It is `groups` for
`data/magnetic_double_groups.json`, `level-couplings` for a file of couplings and `pdf-numbers` for the numbers.

## 41. Time reversal on spinors

### 41.1 Kets

Time reversal acts on the kets of half-integer $`J`$ as in section 26.1,
$`\varTheta \bigl\lvert{}^{J}_{\,m}\bigr\rangle = (-1)^{J-m} \bigl\lvert{}^{J}_{\,-m}\bigr\rangle`$, and on the kets of
integer $`J`$ as in section 31.1. Both rules agree with $`\varTheta^2 = \bar{\mathsfit{E}}`$, which multiplies a ket by
$`(-1)^{2J}`$. The matrix $`U_{\varTheta}`$ of time reversal on the kets $`m = J, \dots, -J`$ thus satisfies
$`U_{\varTheta} U_{\varTheta}^{*} = (-1)^{2J}`$, and
$`U_{\varTheta} D^{(J,p)}(\mathsfit{x})^{*} U_{\varTheta}^{-1} = D^{(J,p)}(\mathsfit{x})`$ for every element
$`\mathsfit{x}`$ of $`\mathsf{Pin^{-}(3)}`$ (section 25.1).

The work [Gri61, section 8.4] writes time reversal on the spin kets as $`\alpha^{*} = \mathrm{i}\beta`$ and
$`\beta^{*} = -\mathrm{i}\alpha`$, so that on the kets of half-integer $`J`$ it takes
$`\bigl\lvert{}^{J}_{\,m}\bigr\rangle`$ to $`\mathrm{i}^{2m}\bigl\lvert{}^{J}_{\,-m}\bigr\rangle`$. This map is the map
of section 26.1 times the phase
$`-\mathrm{i}^{-2J}`$, so it gives the same cases and characters, and its matrices $`N`$ (section 42.2) are those of
this catalogue times that phase.

### 41.2 Kramers degeneracy

Kramers degeneracy is the property $`\mathcal{D}(\mathsfit{a})^2 = -1`$ (sections 42.1 and 42.2) of an antiunitary
element $`\mathsfit{a}`$ on the space of a corepresentation $`\mathcal{D}`$. It holds for $`\mathsfit{a} = \varTheta`$ on every spinor
corepresentation of a group of magnetic type II, since $`\varTheta^2 = \bar{\mathsfit{E}}`$ acts there as $`-1`$. It
never holds for an antiunitary element over a half turn or a mirror. The lift $`\mathsfit{x}`$ of such an element
squares to $`\bar{\mathsfit{E}}`$, so the antiunitary element of label $`\mathsfit{x}`$ squares to $`\mathsfit{E}`$ by
the law of section 40.2.

## 42. Spinor corepresentations

### 42.1 The case of a spinor irrep

A group of this catalogue has an antiunitary representative $`\mathsfit{a}`$, named in its record. The representative
is $`\varTheta`$ in magnetic type II. In magnetic type III it is the antiunitary element whose label is the canonical
lift $`(\mathsfit{g}, 0)`$ (section 21.2) of the representative $`\mathsfit{g}`$ of $`\mathsf{M}`$ (section 32.1), the
label of least index outside $`\mathsf{2H}`$. The field `representative` holds the index of that label in
$`\mathsf{2G}`$.

The corepresentations of the group are those of $`\mathsf{M}`$ (section 32), on which $`\bar{\mathsfit{E}}`$ acts as
$`+1`$, and the spinor corepresentations, on which it acts as $`-1`$. The record names the first by the pointer
`vector_corepresentations`. The spinor corepresentations are built from the spinor irreps $`\Lambda`$ of
$`\mathsf{2H}`$ (section 23.1), with their matrices of section 23.3. The conjugate irrep $`\Lambda^{\mathsfit{a}}`$
has the matrices of section 32.1, the conjugation that of $`\mathsf{2G}`$ by the label of $`\mathsfit{a}`$. The
indicator of $`\Lambda`$ is

```math
\iota = \frac{1}{\lvert \mathsf{2H}\rvert} \sum_{\mathsfit{b}} \chi_{\Lambda}(\mathsfit{b}^2),
```

the sum over the antiunitary elements $`\mathsfit{b}`$ of the group, their squares taken by the law of section 40.2.
It gives the case of $`\Lambda`$ as in section 32.1 [DW62a], [BC72, eq. 7.3.51]. In magnetic type II the indicator is
$`\iota = -\nu_{\mathrm{FS}}`$ (section 7), since $`\varTheta^2 = \bar{\mathsfit{E}}`$ acts on a spinor irrep as
$`-1`$. Thus a pseudoreal spinor irrep of $`\mathsf{2G}`$ alone is of case (a), a real one is of case (b), and a
complex one forms a corepresentation of case (c) with its complex conjugate.

Among the 122 crystallographic groups of magnetic types I to III, a group has a spinor corepresentation of dimension
greater than 1 exactly when it allows no magnetization [SGY+26, GCSL26]. The records give
the counts: 31 groups have one-dimensional spinor corepresentations only, and the other 91 allow no magnetization. Of
these 91, 38 contain neither $`\varTheta`$ nor $`\varTheta`$ times the inversion, 11 of them chiral and 27 achiral.

The field `unitary_irreps` names the irreps of $`\mathsf{2H}`$, and `corepresentations` lists the spinor
corepresentations in the order of the spinor irreps of $`\mathsf{2H}`$, a pair of case (c) under its first irrep. Each
entry has these fields:

- `irrep`: the id of its first irrep $`\Lambda`$.
- `case` and, in case (c), `partner`: the case and the id of the partner.
- `indicator` (magnetic type III): $`\iota`$.
- `N`: the matrix $`N`$ of section 42.2, in the cases (a) and (b).

### 42.2 The matrices

A spinor corepresentation $`\mathcal{D}`$ is written in the order of operators as in section 32.2, with the matrices
$`D^{\Lambda}(\mathsfit{h})`$ of section 23.3. In the cases (a) and (b) its matrix $`N`$ is unitary, with

```math
D^{\Lambda}(\mathsfit{h})^{\top} N = N\, D^{\Lambda^{\mathsfit{a}}}(\mathsfit{h})^{\top} \quad \text{for every } \mathsfit{h} \in \mathsf{2H}, \qquad N N^{*} = \iota\, D^{\Lambda}(\mathsfit{a}^2)^{\top},
```

where $`\mathsfit{a}^2 = \bar{\mathsfit{E}}`$ in magnetic type II and $`D^{\Lambda}(\bar{\mathsfit{E}}) = -1`$. In
magnetic type II the matrix $`N`$ is $`\sqrt{d}`$ times the block of $`\Lambda \otimes \Lambda`$ into the trivial irrep
(section 24), with row $`(\mu_1, \mu_2)`$ of the block as row $`\mu_1`$ and column $`\mu_2`$ of $`N`$. This block is
real, the record names it by a pointer, and the blocks of the bases at half-integer $`J`$ are adapted to this matrix
(section 26.1). In magnetic type III the record holds $`N = \mathcal{E}/\sqrt{\mathcal{N}}`$, with the phase and the
scale of section 10.3, in the fields `matrix` ($`\mathcal{E}`$) and `N` ($`\mathcal{N}`$) of `N`.

The representative acts as in the three cases of section 32.2. In case (c) its matrix is
$`\left(\begin{smallmatrix} 0 & D^{\Lambda}(\mathsfit{a}^2)^{\top} \\ 1 & 0 \end{smallmatrix}\right) K`$, which is
$`\left(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\right) K`$ in magnetic type II.

### 42.3 Labels

A spinor corepresentation is named by its irreps of $`\mathsf{2H}`$ as in section 32.3, with the labels of
section 23.2. Its name is $`\Lambda`$ in case (a), $`\Lambda\Lambda`$ in case (b), and in case (c) $`\Lambda`$ followed
by its partner, such as $`{}^1\mathrm{\scriptsize G}_{3/2}\,{}^2\mathrm{\scriptsize G}_{3/2}`$. The dimension of a corepresentation is the sum of
those of its irreps.

### 42.4 Bases

The bases of a preimage of magnetic type III at half-integer $`J`$ are blocks of kets of $`D^{(J,+)}`$
(section 26.2), each a copy of a spinor corepresentation $`\mathcal{D}`$ as in section 32.4. In the partner law the
first $`d_{\Lambda}`$ kets obey the matrices of $`\mathsf{2H}`$. The antiunitary element of label
$`\mathsfit{x}^{-1}`$ (section 40.2), with $`\mathsfit{x}`$ the label of the representative, acts by $`U^{*}`$, where
$`\mathcal{D}(\mathsfit{a}) = U K`$ (section 46). This element is $`\bar{\mathsfit{E}}\mathsfit{a}^{-1}`$, so
$`\mathsfit{a}^{-1}`$ acts by $`-U^{*}`$. In magnetic type II the rule is that of section 26.1.

The copies are those of the bases of $`\mathsf{2G}`$ (section 26), split by the matrices of section 44.1. At the
parity $`-1`$ a block of $`\mathsf{2G}`$ keeps the kets of its block at the parity $`+1`$, as in volume II. Its irrep
$`\Lambda`$ becomes the irrep of character $`\varepsilon\,\chi_{\Lambda}`$ on the elements $`(U, \varepsilon)`$, the
label `g` becoming `u` (sections 25.1 and 29.4). A copy of a
spinor corepresentation of $`\mathsf{2G1'}`$ is a block of a pseudoreal irrep or the pair of blocks $`\kappa`$ and
$`\kappa + 1`$ of a real irrep. For a complex pair it is the two blocks at the same $`J`$ and $`\kappa`$. A
corepresentation can occur twice in one splitting (39 entries). Its two copies are then the reduced row echelon basis
over $`\mathbb{R}`$ of the allowed columns 1, by rows in their real and imaginary parts, made orthogonal and each in the
phase form. The signs, the scale of the vectors, the order of the copies and the field `subduction_basis` are those
of section 32.4, with `twoJ` and `twoM` for `J` and `m`. For a real irrep of $`\mathsf{2G}`$, whose copy of a
corepresentation of $`\mathsf{2G1'}`$ is the pair of blocks $`\kappa`$ and $`\kappa + 1`$, the `kappa` of `from`
names $`\kappa`$, the first block of the pair. The two copies of one block keep their order. Its
`enumerated` holds the copies for $`2J \le 21`$ (`twoJ_min` and `twoJ_max`), and its `full_set` points to the files of
$`\mathsf{2G}`$ for $`2J \le 121`$. A document's table of these bases stops at $`2J = 11`$.

Continuous groups. The blocks of a continuous preimage are those of section 29.4 of $`\mathsf{2G}`$, each split by the
matrix of `splitting` at the index of its family (section 49.4). Its `enumerated` holds the copies for $`2J \le 7`$,
the cap of section 49.7.

## 43. The corepresentation table

The character of a spinor corepresentation is the trace of its matrices on $`\mathsf{2H}`$, as in section 33. Its columns
are the merged classes of $`\mathsf{2H}`$, each the union of a class and of its image under
$`\mathsfit{h} \mapsto \mathsfit{a}\mathsfit{h}^{-1}\mathsfit{a}^{-1}`$. Its rows are the spinor corepresentations, and
its entries are their characters. With the rows of the table of $`\mathsf{M}`$, each read on the elements of
$`\mathsf{2H}`$ over its classes, the table is square: the corepresentations of the group number the merged classes of
$`\mathsf{2H}`$. The field `corepresentation_table` holds `classes`, `rows` and `characters` as in section 33. The
double-valued corepresentations of the 58 crystallographic groups of magnetic type III are tabulated in [CW67].

## 44. Restrictions

### 44.1 The splitting table

The splitting table of a group of magnetic type III restricts each spinor corepresentation of $`\mathsf{2G1'}`$ to the
group as a sum of spinor corepresentations, by the rule of section 33.1. The spinor corepresentations of
$`\mathsf{2G1'}`$ are those of section 42.1: a pseudoreal spinor irrep of $`\mathsf{2G}`$, a real one taken twice, and a
complex pair. The field `splitting` has one entry for each of them, a pair under its first irrep, with `irrep` and
`terms` as in section 33.1. A spinor corepresentation of $`\mathsf{2G1'}`$ splits in the group exactly when the
multiplicities of its terms sum to more than 1.

Each entry of `splitting` also has `blocks`, the splitting matrices of the spinor corepresentation of
$`\mathsf{2G1'}`$ on its copy (section 42.4), stored and scaled as in section 33.1. Their equations are those of
section 33.1, read for spinors. There $`W`$ is the matrix of $`\varTheta`$ on the spinor copy (section 26.1), of square
$`-1`$, and $`D^{\Gamma}`$ is block-diagonal for a real irrep taken twice and for a complex pair. The element
$`\mathsfit{h}`$ runs over $`\mathsf{2H}`$, and $`\mathsfit{g}`$ is the element of $`\mathsf{2G}`$ under the
representative.

### 44.2 Subduction from the parent

The irrep $`D^{(J,p)}`$ of $`\mathsf{Pin^{-}(3)}`$ at half-integer $`J`$ (section 25.1), with time reversal acting on its
kets as in section 41.1, is a corepresentation of the parent. The field `subduction_corepresentations` gives the
multiplicity of each spinor corepresentation in its restriction to the group for $`2J`$ up to `twoJ_max`. It follows by
the rule of section 33.1 from the irreps of $`\mathsf{2H}`$ in `subduction_parent` (section 25.1). Its `g` and `u` list
these for each parity, each entry a map from a corepresentation, by the id of its first irrep, to its multiplicity.

## 45. Symmetrized powers

The symmetrized square, the antisymmetrized square and the symmetrized cube of a spinor corepresentation are those of
section 34. The element $`\bar{\mathsfit{E}}`$ acts on both squares as $`+1`$, so their terms are corepresentations of
$`\mathsf{M}`$, by the ids of their first irreps (section 32.1). The symmetrized cube is a spinor representation, whose
terms are spinor corepresentations. The field `symmetrized_powers` lists the spinor corepresentations in the order of
`corepresentations`, with the fields of section 34.

### 45.1 Operators inside a level

A spinor level is a spinor corepresentation $`\mathcal{D}`$ of dimension $`d \ge 2`$. The Hermitian operators on its
space form a real representation on which $`\bar{\mathsfit{E}}`$ acts as $`+1`$, a representation of $`\mathsf{M}`$. Its character is $`\lvert \chi_{\mathcal{D}}(\mathsfit{h})\rvert^{2}`$ at a unitary element
$`\mathsfit{h}`$ and $`\chi_{\mathcal{D}}(\mathsfit{b}^{2})`$ at an antiunitary element $`\mathsfit{b}`$, whose square
follows the law of section 40.2. Its multiplicities count the couplings of the level as in section 34.1. In magnetic
type II the two squares exchange: a quantity even under time reversal couples to a spinor level through the
antisymmetrized square, and one odd under it through the symmetrized square (section 13.3). The field `level_operators`
(magnetic type III) has the form of section 34.1, with the spinor levels in the order of `corepresentations`.

### 45.2 Couplings of a level

The couplings of a spinor level are those of section 35.2, with the spinor corepresentations of section 42 and the
restrictions of $`D^{(J,p)}`$ of the parent with $`p = +1`$ and $`J = 1/2`$ or $`3/2`$. As in section 35.2, a count is
the number of independent real constants in the most general term of its kind and rank in an effective Hamiltonian of
the level. For example, the magnetic couplings of rank 1 are the independent entries of the level's
$`\mathnormal{g}`$ tensor (Zeeman effect), and the electric couplings of rank 1 are those of a linear Stark effect.
The electric couplings of rank 2 are the quadrupole, strain and crystal-field terms. Time reversal acts on the kets
of these restrictions as in section 41.1. The element $`\bar{\mathsfit{E}}`$ acts as $`+1`$ on the operators on a
spinor level, so they form a representation of $`\mathsf{M}`$ (section 45.1). In magnetic type II time reversal
squares to $`-1`$ on a spinor level. A copy in the operators of section 35.2 thus has the time parity opposite to its
sign under the exchange of the two factors, and the even operators are those of the antisymmetrized square. In magnetic
type III the couplings of a spinor level follow section 35.2, with the spinor products of section 46 and the vector
bases of section 32.4.

The field `level_couplings` of a preimage lists the spinor corepresentations in the order of `corepresentations`,
then the restrictions `"D(1/2)"` and `"D(3/2)"`, and names the file `data/level_couplings/<2M>.json.gz`. Its other
fields, the field `vector_series` and the file are those of section 35.2. A section record has neither field. Its
corepresentations are those of $`\mathsf{M}`$, and its spins couple as those of its preimage, since
$`\bar{\mathsfit{E}}`$ acts on their operators as the identity. The document of a preimage sets the table of
section 35.2 in its part Spinors and tensors, and the document of a section points to the tables of $`\mathsf{M}`$
and of its preimage. However, a continuous preimage has the fields of section 49.7.

### 45.3 Spin–orbitals

The field `spin_orbitals` of a preimage of magnetic type II is the pointer to the spin–orbitals of the record of
$`\mathsf{2G}`$ (section 25.4). Their copies are adapted to $`\varTheta`$ with the matrices $`N`$ of section 42.2. A
finite preimage of magnetic type III holds the spin–orbitals of section 25.4 adapted to its representative, with
`form` `"LS"`, `from` (the pointer to those of $`\mathsf{2G}`$) and `shells`. Each shell has `shell`, `l`,
`functions` and `levels`. A level is the orbital level of a real irrep $`\Gamma`$ of $`\mathsf{G}`$ (`orbital_id`) or
the two levels of a complex pair (`orbital_id` and `partner`). Its `copies` are blocks of section 42.4, whose vectors
list `function`, `twoMs` and the coefficient as in section 25.4.

The copies of a spinor corepresentation of $`\mathsf{2G1'}`$ are those of $`\mathsf{2G}`$, grouped by the cases of
section 25.4. In the level of a real $`\Gamma`$ such a copy is a block, the blocks $`\kappa`$ and $`\kappa + 1`$ of a
real irrep, or a block with its image under $`\varTheta`$. Across the levels of a complex pair, the copies
$`v^{(2)}`$ of the second level are the images of the copies $`v^{(1)}`$ of the first. The copies of
$`\mathsf{2G1'}`$ there are $`v^{(1)} + v^{(2)}`$ and $`\mathrm{i}(v^{(1)} - v^{(2)})`$ in case (a), the pair in case
(b), and a block with its image in case (c). Each copy times the splitting matrix of its corepresentation
(section 44.1) gives the copies of the terms of its restriction, in the order of these terms.

Each copy of the group is then multiplied by a sign. This sign puts the first nonzero coefficient of its partner 1 in
the phase form (section 14), in the order of the functions, $`u`$ before $`v`$. Its partners obey the partner law with
the matrices of $`\mathsf{2H}`$, the representative acts on them as on the bases of section 42.4, and each vector has
the scale of section 32.4. The index $`\kappa`$ numbers the copies of one corepresentation in one level, in the order of
section 42.4. The documents set the spin–orbitals for $`l \le 2`$.

Continuous groups. The field `spin_orbitals` of a continuous preimage is the pointer to the spin–orbitals of
$`\mathsf{2G}`$. In magnetic type III their copies times the splitting matrices of section 49.4, at the index of each
family, give the copies of the group.

### 45.4 Invariant polynomials

The field `invariants` of a preimage holds, besides the pointers of section 40.5, the invariant polynomials of
section 26.4. An element $`(\mathsfit{x}, t)`$ acts on a binary form as $`\mathsfit{x}`$ does at the parity $`+1`$
(section 26.1), and then for $`t = 1`$ time reversal takes $`f(u, v)`$ to the conjugate of $`f`$ at $`(v, -u)`$. This
rule is that of section 41.1 on $`u`$ and $`v`$, extended to their products. On the invariant forms of $`\mathsf{2H}`$
every antiunitary element acts alike, as an antilinear map of square 1, since the square of the representative lies in
$`\mathsf{2H}`$.

The forms that this map fixes are the invariants of the group. They form a ring over $`\mathbb{R}`$, a real form of
the ring of $`\mathsf{2H}`$ of the same Hilbert series [Kop82, section 2]. In magnetic type III the forms of
$`\mathsf{2H}`$ are those of its record, in its frame. There the label $`\mathsfit{x}`$ of the representative acts as
$`V^{\dagger} U V`$, with $`U`$ its $`\mathsf{SU(2)}`$ part and $`V`$ the lift of the frame of section 40.4. The field
`invariants` has these fields:

- `binary`: the invariant forms, with these fields:
  - `ring`: the pointer to the invariant forms of $`\mathsf{2H}`$, whose type, generators $`f_k`$, relation and
    Hilbert series are those of section 26.4.
  - `generators`: the generators of the invariants of the group, each a combination of the $`f_k`$ of one degree
    (`degree`, and `components` with `generator`, the index $`k`$, and the coefficient).
  - `relation`: the relation of these generators, with real coefficients, as in section 26.4.
  - `real_form`: `"pointless"`, `"non-split"` or `"split"`, by the rule below.
  - `semi_invariants`: the semi-invariants of the one-dimensional irreps of $`\mathsf{2H}`$, by their case.
- `molien`: the Molien series of the spinor corepresentations.
- `higher` (the groups over $`\mathsf{2O}`$, $`\mathsf{2T_{d}}`$, $`\mathsf{2O_{h}}`$, $`\mathsf{2I}`$,
  $`\mathsf{2I_{h}}`$, $`\mathsf{2T}`$ and $`\mathsf{2T_{h}}`$): the invariants of the spinor levels of dimension 4 and
  6.

The generators of one degree are the combinations of the $`f_k`$ of that degree that the antilinear map fixes. They
are the reduced row echelon basis over $`\mathbb{R}`$ of these combinations, by the real and imaginary parts of their
coefficients, each at the scale of section 32.4. A generator $`f_k`$ with the image $`f_k`$ stays, and one with the
image $`-f_k`$ becomes $`\mathrm{i} f_k`$. Two generators exchanged by the map, as $`u^n`$ and $`v^n`$ of a cyclic
image, give their sum and $`\mathrm{i}`$ times their difference.

The real form of the quotient of the plane by the image of $`\mathsf{2H}`$ on $`u`$, $`v`$ depends on the
antiunitary elements. It is `"pointless"` when no antiunitary element squares to $`\mathsfit{E}`$: its only real point
is then the origin, and the magnetic group contains no $`2'`$ and no $`m'`$ (section 41.2). Otherwise it is
`"non-split"` when an irrep of $`\mathsf{2H}`$ trivial on the elements that act on $`u`$, $`v`$ as the identity is of
case (c) (section 42.1), and `"split"` otherwise.

An entry of `semi_invariants` has `irrep` (a one-dimensional irrep $`\chi`$ of the field `semi_invariants` of the
record of $`\mathsf{2H}`$), `module` (the pointer to its entry there) and `case`. The forms with
$`\mathsfit{k} f = \chi(\mathsfit{k}) f`$ then follow the case:

- Case (a): the antilinear map takes these forms onto themselves and fixes a real form of their module. Its
  `generators` are chosen among the generators of the module as above.
- Case (b): the map has the square $`-1`$ on these forms, so each degree has even dimension and the forms come in
  pairs $`(f, \mathsfit{a} f)`$. The field `pairs` lists the first form of each pair, the next generator of the module
  outside the span of the pairs before it.
- Case (c): the map takes these forms onto those of the `partner`.

The field `molien` of a preimage of magnetic type II is the pointer to the Molien series of $`\mathsf{2G}`$
(section 26.4), whose spinor levels are the corepresentations of the group. In magnetic type III `irreps` points to the
series of the spinor irreps of $`\mathsf{2H}`$, which are those of the corepresentations of case (a). The list `levels`
gives each corepresentation of case (b) or (c) with its `members`, `dim` and `hilbert_series`. This series is the
pointer to the level of $`\mathsf{2H}`$ with these members (section 25.3) where it has one, and otherwise it is written
as in section 26.4.

An entry of `higher` has `corepresentation`, `case` and `dim`. For a corepresentation of case (a) whose irrep has an
entry in the field `higher` of the record of $`\mathsf{2H}`$, `ring` points to that entry. Its `generators` are then
combinations of the generators of that entry, chosen as above, the Fischer product weighing $`X^a`$ as in section 26.4.
For the level $`{}^1\mathrm{\scriptsize G}_{3/2}\,{}^2\mathrm{\scriptsize G}_{3/2}`$ of case (c) of the groups whose
$`\mathsf{2H}`$ is $`\mathsf{2T}`$ or $`\mathsf{2T_{h}}`$, the ring is that of $`\mathsf{2T}`$ on $`D^{(3/2)}`$, with
the series of volume II's record of $`\mathsf{2T}`$. The record `2T-1p` holds its generators of degree at most 12
(`ring`), chosen and certified as the entries of `higher` of section 26.4. The other records name that entry
(`same_as`).

Continuous groups. A continuous preimage has `binary` with `ring` and the generator of $`uv`$ or $`(uv)^2`$ that the
antilinear map fixes, none over $`\mathsf{SU(2)}`$, and no relation. Its `molien` points to the series of the
families of $`\mathsf{2H}`$, with the levels of case (b) or (c) by pointer to those of $`\mathsf{2H}`$.

## 46. Products and Clebsch–Gordan coefficients

The products of the corepresentations of $`\mathsf{M}`$ are those of section 38 (`vector_products`). The fields
`fusion` and `clebsch_gordan` hold every product with a spinor factor, with the fields of section 38. Their
`corepresentations` lists those of $`\mathsf{M}`$, then the spinor ones, and their `products` the pairs
$`\mathcal{D}_{1} \le \mathcal{D}_{2}`$ in that order with a spinor factor. The product of a corepresentation of
$`\mathsf{M}`$ and a spinor one is a sum of spinor corepresentations, and the product of two spinor ones a sum of
corepresentations of $`\mathsf{M}`$. A document sets these products by the rule of section 18. Its matrix has
every corepresentation on the rows and the spinor ones on the columns.

A copy of a corepresentation in a product follows section 38.1, with the blocks of the table of $`\mathsf{2H}`$ and
their separations (section 24) in the place of those of sections 10.3 and 10.4. An inherited copy that the parentage in
$`\mathsf{SU(2)}`$ separates has the `separation` `"su2-parent"` and keeps its `parent_twoJ`. A copy whose first columns
are such a block times 1 or
$`\mathrm{i}`$ is named by a pointer to that coupling in the record of $`\mathsf{2H}`$, with its phase. Every spinor
corepresentation of case (b) takes the form of section 38.1 for that case.

## 47. Sections

A section over a group $`\mathsf{M}`$ of magnetic type III is a subgroup of its preimage that meets
$`\{\mathsfit{E}, \bar{\mathsfit{E}}\}`$ in $`\mathsfit{E}`$ alone. The covering map carries it one to one onto
$`\mathsf{M}`$, so its corepresentations are those of $`\mathsf{M}`$. Its element over the element of $`\mathsf{M}`$ over
$`\mathsfit{g}`$ is labeled $`(\mathsfit{g}, b(\mathsfit{g}))`$ (section 21.2), and these elements are closed under the
law of section 40.2.

Sections exist over the groups $`\mathsf{G}(\mathsf{C_{\mathnormal{N}}})`$ with $`N`$ odd whose $`\mathsf{G}`$ does not
contain the inversion, one class over each. They also exist over the groups
$`\mathsf{G}(\mathsf{S_{2\mathnormal{N}}})`$ with $`N`$ odd, two classes over each, distinguished by the lift of the
inversion, which is central. No group of magnetic type II has one, since every antiunitary element of its preimage over
$`\varTheta`$ squares to $`\bar{\mathsfit{E}}`$. Two sections that differ in the lifts of every antiunitary element are
conjugate in the parent, by the lift of a half turn about $`x`$ or $`z`$ that normalizes $`\mathsf{M}`$. Each class
thus holds two sections.

Each class over a record of the magnetic point groups has a record. A group in two settings, such as
$`\mathsf{C_{1v}}(\mathsf{C_{1}})`$ and $`\mathsf{C_{1h}}(\mathsf{C_{1}})`$, has a record in each (section 30.2),
and so do the classes over it. The section records number 39, of 78 sections over 30 groups. Up to conjugacy in the
parent $`\mathsf{Pin^{-}(3)1'}`$ they are 35 classes over 27 groups, since the settings $`\mathsf{C_{1h}}`$,
$`\mathsf{D_{1}}`$ and
$`\mathsf{D_{1d}}`$ are those of $`\mathsf{C_{1v}}`$, $`\mathsf{C_{2}}`$ and $`\mathsf{C_{2h}}`$.

A section record holds these fields:

- `group`: the `symbol` and `hermann_mauguin` of $`\mathsf{M}`$, with b appended in the second class, the
  `magnetic_type` `"III"`, `image`, the record of $`\mathsf{M}`$, `section_of`, its preimage, and `symmetry_number`,
  that of section 40.5.
- `normalizer`, `centralizer` (in `group`): the normalizer and the centralizer of the section in the parent, each with
  its `symbol`, and with `index` and `normalizer_index` as in section 2.2.
- `elements`: the `count` of the elements and `lift_bits`, the bits $`b(\mathsfit{g})`$ in the order of the elements
  of $`\mathsf{G}`$, the least bit vector of the class.
- `signs`, `representative`, `frame`, `orbifold`, `corepresentations`, `corepresentation_table` and `invariants`: the
  pointers to these fields of the record of $`\mathsf{M}`$.
- `subgroup_lattice`: `lattice`, the pointer to the subgroup lattice of $`\mathsf{M}`$, and `nodes`, one pointer for
  each node of that lattice, in its order. Each pointer names the node of the lattice of the preimage (section 48) that
  holds the subgroup of the section over that node.

The class in which the inversion is lifted to $`(\mathsfit{i}, 0)`$ is the first.

Conjugation by an element of the parent conjugates the label of an element in $`\mathsf{Pin^{-}(3)}`$ and keeps its
$`t`$ (section 40.2), so the normalizer and the centralizer of a section contain $`\varTheta`$ and
$`\bar{\mathsfit{E}}`$. The centralizer is that of the preimage (section 40.5). The
normalizer is the subgroup of index 2 of the normalizer of the preimage that carries the section to itself, since the
rest carries it to the other section of its class. Over a group $`\mathsf{G}`$ that a full circle of rotations
normalizes, it is $`\mathsf{2C_{\infty h}1'}`$. A section record repeats no value of the records of
$`\mathsf{M}`$ and of its preimage, and its document takes the values of $`\mathsf{M}`$ from the pointers above. Its
order is the `count` of its elements. The record of $`\mathsf{2G}`$ that its preimage names holds the label of each
element of the section (section 21.2), and `signs` gives the sign of the element over each element of
$`\mathsf{G}`$. Its classes, corepresentations, images, orbifold and invariants are those of $`\mathsf{M}`$, and its
subgroups are the sections over those of $`\mathsf{M}`$, one class over each node of the lattice of $`\mathsf{M}`$.
In its document, the table of the corepresentations of $`\mathsf{M}`$, its corepresentation table and the tables of its
invariants in two vectors are one line each, which names the document of $`\mathsf{M}`$.

## 48. Subgroup lattices

The subgroups of a group of this catalogue are taken up to conjugation by its elements. A subgroup that contains
$`\bar{\mathsfit{E}}`$ is the preimage of its image, a subgroup of $`\mathsf{M}`$, and any other is a section over its
image (section 47). Thus the classes of the preimages are those of the subgroups of $`\mathsf{M}`$ (section 36). Over
each of them lie the classes of its sections, the orbits under the preimage of its normalizer in $`\mathsf{M}`$.

The field `subgroup_lattice` of a preimage has `lattice`, the pointer to the lattice of $`\mathsf{M}`$, and `nodes`,
one for each class. The nodes are sorted by order, then by the place of their node in the lattice of $`\mathsf{M}`$. A section has
half the order of the preimage over the same node, so the two never tie. The classes of sections over one node are in
the order of their least members over the
representative of the node. A member is read as the sorted list of the numbers of its elements, and the lists are in
lexicographic order. An element is numbered by the index of its label in $`\mathsf{2G}`$, plus
$`\lvert\mathsf{2G}\rvert`$ for an antiunitary element of a group of magnetic type II. Each node has these fields:

- `id`: `n00`, `n01`, ….
- `node`: the node of the lattice of $`\mathsf{M}`$ that the class lies over.
- `kind`: `"preimage"` or `"section"`.
- `magnetic_type` and `symbol`: those of that node, the symbol with the prefix 2 for a preimage and with b appended for
  the second class of sections.
- `record`: the record of the subgroup, among the double point groups in magnetic type I and in this catalogue
  otherwise, or the null `outside-the-catalogue`.
- `order`, `class_size`, `normal`: as in section 15.1.
- `normalizer`, `centralizer`: the ids of the classes of the normalizer and of the centralizer of the representative
  in the group.
- `covers`: the ids of the classes that the class covers, as in section 15.1.

A document draws the lattice when it has at most 60 classes.

## 49. Continuous groups

The continuous groups of this catalogue are the preimages of the 14 continuous groups of magnetic types II and III
(section 37), named as in section 40.3. Time reversal acts on the kets of their spinor families as in section 41.1. No
continuous group has a section, since each contains a full circle of rotations, whose preimage is connected.

### 49.1 The record

A continuous record has `domain` = `"continuous"`, as in section 29. Its `group` block is that of section 40.5, with
`subgroup` (magnetic type III) in the place of `node`: the entry of $`\mathsf{2H}`$ among the closed subgroups of the
record of $`\mathsf{2G}`$ (section 29). Its `gap_smallgroup_id` is the pointer to that of $`\mathsf{2G}`$, the null
`continuous-group`. Its `abstract_type` is a direct product where a central element squares to
$`\bar{\mathsfit{E}}`$, such as $`\mathsf{SO(2)} \times \mathsf{Z_{2}}`$ for $`\mathsf{2C_{\infty}1'}`$. Otherwise
it is a central product $`\circ`$, in which the elements $`\bar{\mathsfit{E}}`$ of the two factors are identified,
such as $`\mathsf{SU(2)} \circ \mathsf{Z_{4}}`$ for $`\mathsf{SU(2)1'}`$. A value equal to that of $`\mathsf{2G}`$ or
of $`\mathsf{M}`$ is the pointer to it, and where the record of $`\mathsf{M}`$ holds a pointer, the same pointer. The groups $`\mathsf{2C_{\infty v}}(\mathsf{C_{\infty}})`$ and
$`\mathsf{2D_{\infty}}(\mathsf{C_{\infty}})`$ are $`\mathsf{O(2)}`$, whereas $`\mathsf{2C_{\infty v}}`$ is
$`\mathsf{Pin^{-}(2)}`$.

The fields `unitary_irreps` and `class_space` name the families of irreps of $`\mathsf{2H}`$ and its class space
(section 29.1). The field `signs` (magnetic type III) gives the `sign` $`\theta`$ of the elements of the group over each
`component` of the class space of $`\mathsf{2G}`$, and `frame` names the frame of $`\mathsf{M}`$, the identity. The
field `antiunitary_components` has one entry for each `component` of $`\mathsf{2G}`$ whose elements $`\mathsfit{x}`$
label antiunitary elements $`(\mathsfit{x}, 1)`$. These are every component in magnetic type II and those outside
$`\mathsf{2H}`$ in magnetic type III. By the law of section 40.2, $`(\mathsfit{x}, 1)`$ has the square
$`(\bar{\mathsfit{E}}\mathsfit{x}^2, 0)`$ and the inverse $`(\bar{\mathsfit{E}}\mathsfit{x}^{-1}, 1)`$. The fields
`square` and `inverse` give them in the form of the field `square` of section 29.1. On an arc of elements at the
coordinate $`t`$ the element is at the coordinate given by `t_multiplier` times $`t`$ plus `t_offset`. On an atom
the square is $`\mathsfit{E}`$, at a `turn` of the arc `Cphi`, and the inverse is the element itself
(`same`).

### 49.2 Families of corepresentations

The spinor irreps of $`\mathsf{2H}`$ form families (section 29.2). In magnetic type III the representative is the
antiunitary element over the element at angle 0 of the first component of $`\mathsf{2G}`$ outside $`\mathsf{2H}`$. It
is chosen as in section 37.2, and `representative` holds its `component` and its `turn`. The indicator of a spinor family
$`\Lambda`$ is the Haar integral of $`\chi_{\Lambda}(\mathsfit{b}^2)`$ over the antiunitary elements $`\mathsfit{b}`$,
of mass 1. The squares follow the law of section 40.2. On an arc whose elements square to the arc
`Cphi` at twice the angle, $`\chi_{\Lambda}(\mathsfit{b}^2)`$ is $`-\chi_{\Lambda}`$ at twice the angle,
since $`\bar{\mathsfit{E}}`$ acts as $`-1`$. On an atom $`\mathsfit{b}^2 = \mathsfit{E}`$, so
$`\chi_{\Lambda}(\mathsfit{b}^2)`$ is the dimension of $`\Lambda`$.

The indicator is the same for every index of a family. Each entry of `corepresentations` has these fields:

- `family` and `index`: the id of its first family of spinor irreps and the symbol of its index.
- `case` and, in case (c), `partner`: the case and the id of the partner family, of the same index.
- `indicator` (magnetic type III): `value`, $`\iota`$, and `integral`, which gives for each antiunitary `component`
  its `mass` and the character `chi` at the squares. That character is a trigonometric polynomial in the variable
  $`\psi`$ of section 29.1.
- `N` (case (a)): the matrix $`N`$ of section 49.3, the same for every index.

Every spinor family is of case (a), except those of $`\mathsf{2C_{\infty}1'}`$, $`\mathsf{2C_{\infty h}1'}`$ and
$`\mathsf{2C_{\infty h}}(\mathsf{C_{\infty}})`$, which form pairs of case (c). No family is of case (b).

### 49.3 The matrices N

The matrix $`N`$ satisfies the two equations of section 42.2. In a family of dimension 2 its basis is that of the
matrices of the family (section 29.2), the kets $`\lvert{}^{n}_{\,-n}\rangle`$ and $`\lvert{}^{n}_{\,n}\rangle`$. Its
`form` is `"diagonal"` or `"anti-diagonal"`, with the entries `diag` or `antidiag` from its first row to its last. For
$`D^{(J)}`$ and $`D^{(J,p)}`$ the basis is the kets $`m = J, \dots, -J`$, and $`N`$ is the matrix
$`U_{\varTheta}`$ of section 41.1. Its `antidiag` is the formula `"(-1)^(j+m), m = j, ..., -j"` of the entry in the
row of $`m`$ and the column of $`-m`$.

### 49.4 Tables, powers and restrictions

The field `corepresentation_table` holds `classes`, `rows` and `characters` as in section 37.3, on the class space of
$`\mathsf{2H}`$. An arc of classes of one element each runs over the coordinate from 0 to 2. Its merged classes run to
1 unless the representative reverses the sense of the rotations. A character is a trigonometric polynomial in
$`\psi`$.

A term of a decomposition is as in section 37.4. The index of a spinor family is a half-integer, written as an exact
number. The field `symmetrized_powers` gives the squares in the corepresentations of $`\mathsf{M}`$ and the cubes in
the spinor corepresentations. In $`\mathsf{SU(2)1'}`$, $`\mathsf{Pin^{-}(3)1'}`$ and
$`\mathsf{Pin^{-}(3)}(\mathsf{SU(2)})`$ the terms have `index_range`, and `cubes` lists the cubes for $`J \le 7/2`$. The
field `splitting` (magnetic type III) gives the restriction of the families of spinor corepresentations of
$`\mathsf{2G1'}`$, as in section 44.1. Its `blocks` hold the splitting matrices by cases, as in section 37.4, with the
conditions on $`n - \tfrac{1}{2}`$ at a half-integer index, such as `"n - 1/2 even"`. The field `level_operators` (magnetic type III) gives the operators of section 45.1
for the families of spinor corepresentations, as in section 37.4. The field `subduction_corepresentations` lists in `g`
and `u` the terms for each half-integer $`J`$ up to `twoJ_max` over 2. Its `rule` states them for every half-integer $`J`$, with the pairs of
case (c) of the rule of $`\mathsf{2H}`$ joined.

### 49.5 Products and Clebsch–Gordan coefficients

The field `fusion` holds the family laws of the products with a spinor factor, as in section 37.7. A vector index is
an integer and a spinor index a half-integer, so the condition $`m = n`$ arises only for two spinor families. The
grammars cover the rules of `fusion`, and not the indices `3j`, `3n` and `1/2` of `symmetrized_powers` nor the parity
in a condition of `clebsch_gordan`.

The field `clebsch_gordan` of an axial group has the layout of section 37.7, and the rule of section 38.1 selects its
copies. A rule in words names the kinds of the factors of its product, a vector and a spinor factor or two spinor
factors, since a vector and a spinor family can have alike labels. In $`\mathsf{2D_{\infty}1'}`$ and
$`\mathsf{2D_{\infty h}}(\mathsf{D_{\infty}})`$ the matrices of the spinor
families of $`\mathsf{2D_{\infty}}`$ carry the factor $`\mathrm{i}^{2n}`$, and those of the vector families do not
carry $`(-1)^n`$. There a block depends on the parity of the vector index among the three corepresentations, $`m`$ for
a vector factor and $`m + n`$ for a vector result. Its condition then names that parity, such as `"m > n, m even"`.

The field `clebsch_gordan` of $`\mathsf{SU(2)1'}`$, $`\mathsf{Pin^{-}(3)1'}`$ and
$`\mathsf{Pin^{-}(3)}(\mathsf{SU(2)})`$ (`kind` `"table"`) points to the blocks of the record `SU2` (section 29.3)
with a spinor factor, up to its `twoJ_max_tabulated`, the largest $`2J_2`$ of that table. A product has `a`, `b`,
`table`, the entry of the file of `SU2` that holds it, and `product`, its place in that file. Its couplings follow
the order of that file, each with its `phase`. The second equation of section 38 makes that phase $`\mathrm{i}`$
when the integer one of $`J_1`$, $`J_2`$ and $`J`$ is odd in $`\mathsf{SU(2)1'}`$ and $`\mathsf{Pin^{-}(3)1'}`$. It
makes every phase 1 in $`\mathsf{Pin^{-}(3)}(\mathsf{SU(2)})`$.

### 49.6 Closed subgroups

The field `subgroup_classes` has `classes`, the pointer to the closed subgroups of $`\mathsf{M}`$ (section 37.5), and
`continuous` and `finite`, one entry for each of them, in their order. Each entry has these fields:

- `preimage`: the record of the preimage $`\mathsf{2K}`$ of the closed subgroup $`\mathsf{K}`$, in volume II for a
  group of magnetic type I.
- `sections`: the pointers to the section records over $`\mathsf{K}`$, by record name, as in section 47. These are
  those of volume II over a group of magnetic type I and those of this catalogue over one of magnetic type III. A
  group of magnetic type II or a continuous group has none.
  A pointer names a record, a class of sections in the parent (section 47), and so can stand for more than one
  section of $`\mathsf{2K}`$. In the abelian parents $`\mathsf{2C_{\infty}1'}`$, $`\mathsf{2C_{\infty h}1'}`$ and
  $`\mathsf{2C_{\infty h}}(\mathsf{C_{\infty}})`$, two sections that $`\mathsf{2K}`$ does not conjugate share a record.

### 49.7 Couplings of a level

The couplings of a spinor level of a continuous group are those of section 37.8, with the spinor families of
section 49.2 and, in an axial group, the restrictions `"D(1/2)"` and `"D(3/2)"` of section 45.2. Time reversal acts on
their kets as in section 41.1. In $`\mathsf{SU(2)1'}`$, $`\mathsf{Pin^{-}(3)1'}`$ and
$`\mathsf{Pin^{-}(3)}(\mathsf{SU(2)})`$ these restrictions are members of the family, and the record holds the members
of $`J \le 7/2`$. In these records the index of the family has the symbol `j`, so the bounds of section 37.8 read
`"l <= 2j"` and `"l > 2j"`. The index of a spinor member is a half-integer, such as `"7/2"`. In magnetic type III a
copy in the operators of a member of an axial group comes from the spinor family laws of section 49.5.

The records of the double point groups give a spinor family no alias. The `alias` of a spinor member is thus
`"Omega = 3/2"` in an axial group and `"J = 3/2"` in a spherical one, with its index. A member of dimension 1 takes
the $`m`$ of its ket (section 29.2), such as `"Omega = -1/2"`. A family with a parity adds `_g` or `_u` to the letter,
as in `"Omega_g = 1/2"`. A document sets the rules and the table of section 37.8 in its part Spinors and tensors.

## Index of notation

This index lists the common notation of the documents and selected symbols of their sections, each with its meaning and the section of the conventions that defines it (0.1 for the common notation). The symbols that are not letters come first, then the others by letter, a Greek letter under its Latin name.

| Notation | Meaning | Defined |
|---|---|---|
| $`n/m`$ | an axis with a mirror perpendicular to it, $`n/m`$, in a `hermann_mauguin` symbol, as in $`2/m`$ (with $`\mathsf{C_{2h}}`$) | 2 |
| $`\bigoplus`$ | a direct sum over an index | 0.1 |
| $`\mathsf{H_{1}} \circ \mathsf{H_{2}}`$ | the central product of two groups, in which their elements $`\mathsfit{\bar{E}}`$ are identified | 49.1 |
| $`\cup`$ | the union | 0.1 |
| $`\Gamma\!\downarrow\mathsf{H}`$ | the restriction of the irrep $`\Gamma`$ to the subgroup $`\mathsf{H}`$ | 12 |
| $`\oplus`$ | the direct sum of representations | 0.1 |
| $`\otimes`$ | the tensor product of irreps, of representations and of their matrices | 10 |
| $`\mathsf{H_{1}} \rtimes \mathsf{H_{2}}`$ | the semidirect product of groups, the normal factor first | 12 |
| $`m \times n`$ | multiplication, or the size of a matrix of $`m`$ rows and $`n`$ columns | 0.1 |
| $`\times`$ | a cross-cap in an `orbifold` symbol, as in $`2{\times}`$ (with $`\mathsf{S_{4}}`$) | 2 |
| $`\mathsf{H_{1}} \times \mathsf{H_{2}}`$ | the direct product of groups | 0.1 |
| $`\in`$ | an element of | 0.1 |
| $`\le`$ | less than or equal to, also of irreps in their order and of classes of subgroups by inclusion | 0.1 |
| $`\mapsto`$ | maps to | 0.1 |
| $`\to`$ | a product coupled to an irrep (as in $`\Gamma_1 \otimes \Gamma_2 \to \Gamma`$), a limit, a map or a rename | 0.1 |
| $`\ast`$ | a mirror in an `orbifold` symbol, as in $`2{\ast}`$ (with $`\mathsf{C_{2h}}`$) | 2 |
| $`\bar{X}`$ | the barred partner: $`\mathsfit{\bar{E}}`$, the element of the kernel other than $`\mathsfit{E}`$, and $`\mathsfit{\bar{X}}`$, the lift of $`\mathsfit{X}`$ of the other sign, or the class that contains it | 40.1 |
| $`\bar{n}`$ | the rotoinversion bar over an axis order in a `hermann_mauguin` symbol, as in $`\bar{4}`$ (with $`\mathsf{S_{4}}`$) | 2 |
| $`\tilde{\sigma}`$ | a lift to $`\mathsf{Pin^{-}(3)}`$: $`\mathsfit{\tilde{i}}`$ of the inversion, $`\mathsfit{\tilde{\sigma}}`$ of a mirror | 40.1 |
| $`{}^{1}\mathrm{\scriptsize E}`$ | the member 1 or 2 of a complex-conjugate pair of irreps, as a left superscript | 6 |
| $`U^{\dagger}`$ | the conjugate transpose | 0.1 |
| $`P(\mathsfit{g})^{\top}`$ | the transpose | 0.1 |
| $`{}^{d}`$ | the mark of a double group before the Hermann–Mauguin symbol of the group that it covers, such as $`{}^{d}3m`$ | 40.3 |
| $`(0, 0, 1)`$ | a direction (an axis or the normal of a mirror) as a triple of numbers, such as $`(0, 0, 1)`$ for $`z`$ | 4 |
| $`\left(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\right)`$ | a matrix, in parentheses: in script size in tables and in the prose, in text size in displays | 0.1 |
| $`[\mathcal{D}^{2}]`$ | the symmetrized square of a corepresentation $`\mathcal{D}`$, with $`[\mathcal{D}^{3}]`$ its symmetrized cube | 45 |
| $`\lvert x\rvert`$ | the absolute value of $`x`$, or the order $`\lvert \mathsf{G}\rvert`$ of a group $`\mathsf{G}`$ | 0.1 |
| $`\{ \}`$ | braces: a set, or the antisymmetric part of a square $`\Gamma \otimes \Gamma`$ | 0.1 |
| $`\{\mathcal{D}^{2}\}`$ | the antisymmetrized square of a corepresentation $`\mathcal{D}`$ | 45 |
| $`\lvert {\mu_1}\,{\mu_2}\rangle`$ | the product $`\bigl\lvert{}^{\Gamma_1}_{\,\mu_1}\bigr\rangle\bigl\lvert{}^{\Gamma_2}_{\,\mu_2}\bigr\rangle`$ of two partners, or $`\bigl\lvert{}^{J_1}_{\,m_1}\bigr\rangle\bigl\lvert{}^{J_2}_{\,m_2}\bigr\rangle`$ of two kets | 0.1 |
| $`\bigl\lvert{}^{J}_{\,m}\bigr\rangle`$ | the ket of angular momentum $`J`$ and $`z`$ component $`m`$, a spherical harmonic for integer $`J`$ | 41.1 |
| $`\mathsf{2G}`$ | the preimage of a point group $`\mathsf{G}`$ in $`\mathsf{Pin^{-}(3)}`$, its double group, such as $`\mathsf{2T}`$ and $`\mathsf{2C_{3v}}`$ | 40.1 |
| $`\mathsf{2G1'}`$ | the preimage $`\mathsf{2G} \cup \varTheta\,\mathsf{2G}`$ of a group $`\mathsf{G1'}`$ of magnetic type II | 40.1 |
| $`\mathsf{2G}(\mathsf{H})`$ | the preimage $`\mathsf{2H} \cup \varTheta(\mathsf{2G} \setminus \mathsf{2H})`$ of a group $`\mathsf{G}(\mathsf{H})`$ of magnetic type III | 40.1 |
| $`\mathrm{\scriptsize A}`$ | a one-dimensional irrep, with $`\chi(\mathsfit{g}_p) = +1`$ in an axial group | 6 |
| $`\mathsfit{a}`$ | the antiunitary representative of the record: $`\varTheta`$ in magnetic type II, and in magnetic type III the antiunitary element whose label is the canonical lift of the representative of $`\mathsf{M}`$ | 42.1 |
| $`\mathrm{\scriptsize A}_{1/2}`$ | a one-dimensional spinor irrep ($`\chi(\bar{E}) = -1`$), its subscript the least half-integer $`J`$ at which it occurs in $`D^{(J,p)}`$ (section 23.2) | 42.3 |
| $`\alpha`$ | the first Euler angle | 4 |
| ambivalent | whether each element of a class is conjugate to its inverse | 40.2 |
| $`\mathrm{\scriptsize B}`$ | a one-dimensional irrep of an axial group with $`\chi(\mathsfit{g}_p) = -1`$, except for the small-$`N`$ renames | 6 |
| $`\mathsf{D_{3d}}(\mathsf{S_{6}})\mathrm{b}`$ | the second class of sections over a group of magnetic type III, after its symbol, such as $`\mathsf{D_{3d}}(\mathsf{S_{6}})\mathrm{b}`$ | 40.3 |
| $`\beta`$ | the second Euler angle | 4 |
| $`b(\mathsfit{g})`$ | the bit of the element $`\mathsfit{g}`$ in a section $`\{(\mathsfit{g}, b(\mathsfit{g}))\}`$, its lift $`(-1)^{b(\mathsfit{g})}\,U(\mathsfit{g})`$ | 47 |
| Bilbao | the symbol of an irrep in the double point group tables of [EBW+17] (`bilbao`) | 0.1 |
| $`C`$ | the block of Clebsch–Gordan coefficients of a coupling, $`C = \mathcal{E}/\sqrt{\mathcal{N}}`$ | 10 |
| $`\mathsfit{C_2'}`$ | a binary rotation about a horizontal axis: $`\mathsfit{C_2'}`$ in the class of $`\mathsfit{C_{2x}}`$, $`\mathsfit{C_2''}`$ in the other | 5 |
| case | a kind of block of the symmetry-adapted bases, by the condition that gives it | 0.1 |
| case | the case (a), (b) or (c) of an irrep or of a corepresentation | 42.1 |
| centralizer | the centralizer of a subgroup in the group, by its class | 48 |
| $`\chi_{\Gamma}(\mathsfit{g})`$ | the character of the irrep $`\Gamma`$ at the element $`\mathsfit{g}`$ | 6 |
| $`\chi(\mathsfit{g})`$ | the character of the irrep in question at the element $`\mathsfit{g}`$ | 6 |
| $`\mathsf{C_{i}}`$ | the group of the inversion | 2 |
| $`\mathsf{C_{\infty}}`$ | the rotations about $`z`$ | 3 |
| $`\mathsf{C_{\infty h}}`$ | $`\mathsf{C_{\infty}}`$ with the horizontal mirror | 3 |
| $`\mathsf{C_{\infty v}}`$ | $`\mathsf{C_{\infty}}`$ with the vertical mirrors | 3 |
| class | the class of an element, or a class | 0.1 |
| class of | the class of the inverse $`\mathsfit{g}^{-1}`$ or of the square $`\mathsfit{g}^{2}`$ of an element $`\mathsfit{g}`$ of a class | 0.1 |
| $`\mathsf{C_{\mathnormal{N}}}`$ | the cyclic group of the $`N`$ rotations about $`z`$ | 3 |
| $`\mathsf{C_{\mathnormal{N}h}}`$ | $`\mathsf{C_{\mathnormal{N}}}`$ with the horizontal mirror | 3 |
| $`\mathsfit{C_{\mathnormal{n}}^{\mathnormal{k}}}`$ | the rotation by $`2\pi k/n`$ about an axis, written $`\mathsfit{C_{\mathnormal{n}}}`$ when $`k = 1`$ | 5 |
| $`\mathsf{C_{\mathnormal{N}v}}`$ | $`\mathsf{C_{\mathnormal{N}}}`$ with $`N`$ vertical mirrors | 3 |
| component | a component of the class space | 0.1 |
| conjugate | the complex conjugate of a complex irrep or of a family of complex irreps | 0.1 |
| conjugates | the number of subgroups conjugate to a subgroup $`\mathsf{H}`$ in $`\mathsf{G}`$ | 0.1 |
| corep | a corepresentation, named by its irreps, or the one that contains an irrep | 42.3 |
| cross. sym., cross. anti. | symmetric and antisymmetric under the crossing: the rule that distinguishes two copies of an irrep or of a corepresentation in a product | 0.1 |
| $`\mathsf{C_{s}}`$ | the group of one mirror | 2 |
| $`\mathcal{D}`$ | a corepresentation, in the order of operators, with $`\mathcal{D}'`$ its conjugate | 42.2 |
| $`D^{(J)}`$ | the irrep of $`\mathsf{SU(2)}`$ of angular momentum $`J`$, integer or half-integer | 25.1 |
| $`D^{\Gamma}(\mathsfit{g})`$ | the matrix of the irrep $`\Gamma`$ at the element $`\mathsfit{g}`$ | 9 |
| $`D^{(J,p)}`$ | the irrep of $`\mathsf{Pin^{-}(3)}`$ of angular momentum $`J`$ and parity $`p`$, pulled back from $`\mathsf{O(3)}`$ at integer $`J`$ | 25.1 |
| $`d`$ | the dimension of an irrep | 9 |
| $`\mathcal{D}_1, \mathcal{D}_2`$ | the two factors of a product of corepresentations | 46 |
| degree | the degree of an invariant polynomial | 0.1 |
| $`\delta_{j,k}`$ | the Kronecker delta | 0.1 |
| $`\det`$ | the determinant, of a matrix or of an element: $`\det \mathsfit{g} = \det P(\mathsfit{g})`$ | 0.1 |
| $`\mathsf{Dih_{\mathnormal{n}}}`$ | the dihedral group of order $`n`$ | 2 |
| $`\mathsf{D_{\infty}}`$ | $`\mathsf{C_{\infty}}`$ with the binary axes perpendicular to $`z`$ | 3 |
| $`\mathsf{D_{\infty h}}`$ | $`\mathsf{D_{\infty}}`$ with the horizontal mirror | 3 |
| $`\mathsf{D_{\mathnormal{N}}}`$ | $`\mathsf{C_{\mathnormal{N}}}`$ with $`N`$ binary axes perpendicular to $`z`$ | 3 |
| $`\mathsf{D_{\mathnormal{N}d}}`$ | $`\mathsf{D_{\mathnormal{N}}}`$ with $`N`$ dihedral mirrors | 3 |
| $`\mathsf{D_{\mathnormal{N}h}}`$ | $`\mathsf{D_{\mathnormal{N}}}`$ with the horizontal mirror | 3 |
| $`\mathsfit{E}`$ | the identity | 5 |
| E | the couplings of a level to an electric quantity at the ranks 0 to 4, by their number | 45.2 |
| $`\mathrm{\scriptsize E}`$ | a two-dimensional irrep, with $`{}^1\mathrm{\scriptsize E}`$ and $`{}^2\mathrm{\scriptsize E}`$ the one-dimensional irreps of a complex-conjugate pair, which together form the irrep $`\mathrm{\scriptsize E}`$ over $`\mathbb{R}`$ | 6 |
| $`\mathcal{E}`$ | the exact, scaled block of a Clebsch–Gordan or subduction coupling, $`\mathcal{E}^\dagger \mathcal{E} = \mathcal{N}\,1`$ | 10 |
| $`\mathrm{e}`$ | the base of the natural logarithm | 0.1 |
| $`\mathrm{\scriptsize E}_{1/2}`$ | a two-dimensional spinor irrep, with $`{}^1\mathrm{\scriptsize E}_{J}`$ and $`{}^2\mathrm{\scriptsize E}_{J}`$ the one-dimensional spinor irreps of a complex-conjugate pair | 42.3 |
| element | the element of a component at its angle | 0.1 |
| $`e_m`$ | the coefficient of the ket $`\bigl\lvert{}^{J}_{\,m}\bigr\rangle`$ in a basis vector, its amplitude being $`e_m\sqrt{F_m/\mathrm{tot}}`$ | 14 |
| ET | the couplings of a level to an electric toroidal quantity at the ranks 0 to 4, by their number | 45.2 |
| even, odd | the least rank at which a quantity even or odd under time reversal splits a level | 45.2 |
| exch. sym., exch. anti. | symmetric and antisymmetric under the exchange of the two factors: the rule that distinguishes two copies of an irrep or of a corepresentation in a square | 0.1 |
| $`F`$ | the exact rotation of the field `frame`, which carries the elements of the record of $`\mathsf{H}`$ to their images in $`\mathsf{G}`$ | 40.4 |
| family | a family of irreps | 0.1 |
| fixed | how the antiunitary map fixes the generators of a ring of the unitary half: as they are, times $`\mathrm{i}`$, or as combinations | 45.4 |
| $`F_m`$ | the weight $`(J + m)!\,(J - m)!`$ of the ket $`\bigl\lvert{}^{J}_{\,m}\bigr\rangle`$ | 14 |
| form | a binary form | 45.4 |
| from | the block of $`\mathsf{G}`$ that a copy of a corepresentation comes from, by its irrep and its copy index | 42.4 |
| $`\mathsf{G}`$ | a group of this catalogue (a document names its own group) | 0.1 |
| $`\mathrm{\scriptsize G}`$ | a four-dimensional irrep | 6 |
| $`\mathsfit{g}`$ | an element of the group | 0.1 |
| $`\mathnormal{g}`$ | the letter of the $`\mathnormal{g}`$ span and the $`\mathnormal{g}`$ rank of a level, as in its $`\mathnormal{g}`$-matrix | 45.2 |
| $`\mathsfit{g}^{k}`$ | the $`k`$-th power of $`\mathsfit{g}`$ | 0.1 |
| $`\mathsfit{g}^{-1}`$ | the inverse of $`\mathsfit{g}`$ | 0.1 |
| $`\mathrm{\scriptsize G}_{3/2}`$ | a four-dimensional spinor irrep, with $`{}^1\mathrm{\scriptsize G}_{J}`$ and $`{}^2\mathrm{\scriptsize G}_{J}`$ the two-dimensional spinor irreps of a complex-conjugate pair | 42.3 |
| $`\Gamma`$ | an irrep of $`\mathsf{G}`$, with $`\Gamma'`$ an irrep of the parent record $`\mathsf{T}`$, $`\mathsf{O}`$ or $`\mathsf{I}`$ whose bases a derived record relabels | 6 |
| $`\gamma`$ | the third Euler angle | 4 |
| generators | the generators of the semi-invariants of a one-dimensional irrep, or the degrees of the generators of the invariants of a spinor irrep | 45.4 |
| $`\mathsf{GL}(2,3)`$ | the group of the invertible $`2 \times 2`$ matrices over the field of 3 elements | 2 |
| $`\mathnormal{g}`$ rank | the $`\mathnormal{g}`$-matrix rank of a level, the rank of a generic combination of its couplings of magnetic rank 1 | 45.2 |
| $`\mathnormal{g}`$ span | the operator span of a level, the dimension of the real span of the operators of its couplings of magnetic rank 1 | 45.2 |
| $`\mathrm{g}, \mathrm{u}`$ | the parity tags of an irrep label: gerade (even under the inversion $`\mathsfit{i}`$) and ungerade (odd) | 6 |
| $`\mathsf{H}`$ | a subgroup of $`\mathsf{G}`$: its own record, or the representative of its class | 12 |
| $`\mathrm{\scriptsize H}`$ | a five-dimensional irrep | 6 |
| $`\mathsf{H}\,{\scriptstyle\mathrm{a}}`$ | the small letter, gray in the documents, that distinguishes classes of subgroups of $`\mathsf{G}`$ with the same symbol as $`\mathsf{H}`$ | 0.1 |
| $`\mathsfit{h}`$ | a second element, or an element of a subgroup | 0.1 |
| $`\mathsf{H}\,{\scriptstyle{\times}c}`$ | the number $`c > 1`$ of subgroups of $`\mathsf{G}`$ conjugate to $`\mathsf{H}`$, with $`{\times}\infty`$ for infinitely many | 0.1 |
| $`\mathsf{I}`$ | the rotations of the icosahedron | 3 |
| $`\mathrm{i}`$ | the imaginary unit | 0.1 |
| $`\mathsfit{i}`$ | the inversion | 0.1 |
| $`\mathrm{\scriptsize I}_{5/2}`$ | a six-dimensional spinor irrep | 42.3 |
| $`\mathsf{I_{h}}`$ | $`\mathsf{I}`$ with the inversion | 3 |
| index | the range of the index of the irreps of a family, such as $`n \ge 1`$ | 0.1 |
| $`\mathsfit{\infty\sigma_v}`$ | an atom of the class space: the class of all the $`\mathsfit{\sigma_v}(\psi)`$, or of all the $`\mathsfit{C_2'}(\psi)`$ | 0.1 |
| inverse | the class of the inverses of the elements of a class (of a continuous group, the inverse of each antiunitary element of a component) | 40.2 |
| $`\iota`$ | the indicator of a spinor irrep of $`\mathsf{2H}`$: $`+1`$, $`-1`$ or $`0`$ in the cases (a), (b) and (c) | 42.1 |
| irrep | an irrep | 0.1 |
| $`J`$ | the angular momentum of an irrep $`D^{(J,p)}`$ of $`\mathsf{Pin^{-}(3)}`$: $`J = 0, \tfrac{1}{2}, 1, \tfrac{3}{2}, \dots`$ | 44.2 |
| $`J_1, J_2`$ | the angular momenta of the two factors of a product, or the indices of their families | 10 |
| $`K`$ | the complex conjugation | 42.2 |
| $`k`$ | the index of an element of the group (from 0), with $`k'`$ a second one | 9 |
| $`\mathbf{k}\cdot\mathbf{p}`$ | the $`\mathbf{k}\cdot\mathbf{p}`$ Hamiltonian of a level, a series in the wave vector $`\mathbf{k}`$, odd under time reversal, with $`\mathbf{p}`$ the momentum | 45.2 |
| $`k^{-1}`$ | the index of the inverse of an element | 0.1 |
| $`\kappa`$ | the copy index of an irrep or of a corepresentation | 0.1 |
| kind | the kind of a quantity by its letters, E, ET, MT or M, in the rules of a continuous group | 49.7 |
| $`\ell`$ | the rank of a quantity in the couplings of a level | 45.2 |
| $`\Lambda`$ | an irrep of a subgroup | 12 |
| $`\Lambda^{\mathsfit{a}}`$ | the conjugate irrep of a spinor irrep $`\Lambda`$, of matrices $`D^{\Lambda}(\mathsfit{a}\mathsfit{h}\mathsfit{a}^{-1})^{*}`$ | 42.1 |
| level | a level of the group: a corepresentation of dimension at least 2, or the restriction of $`D^{(J,p)}`$ | 45.2 |
| $`\mathsf{M}`$ | a magnetic point group, a closed subgroup of the parent $`\mathsf{O(3)1'}`$, whose preimage a record of this catalogue holds | 40.1 |
| M | the couplings of a level to a magnetic quantity at the ranks 0 to 4, by their number | 45.2 |
| $`m`$ | a mirror plane in a `hermann_mauguin` symbol, as in $`2/m`$ (with $`\mathsf{C_{2h}}`$) | 2 |
| $`m`$ | the $`z`$ component of the angular momentum | 4 |
| $`M(k)`$ | the $`2\times2`$ matrix of the element of index $`k`$ of a section, the transpose of the $`\mathsf{SU(2)}`$ part of its label, so that $`M(k)\,M(k') = (-1)^{tu}\,M(kk')`$ | 40.2 |
| $`n \bmod N`$ | the residue of $`n`$ modulo $`N`$ in $`0, 1, \dots, N - 1`$ | 0.1 |
| MT | the couplings of a level to a magnetic toroidal quantity at the ranks 0 to 4, by their number | 45.2 |
| $`\mu`$ | the partner index of an irrep | 0.1 |
| $`\mu_1, \mu_2`$ | the partners of the two factors of a product | 10 |
| $`\mathcal{N}`$ | the normalization of a Clebsch–Gordan or subduction block $`\mathcal{E}/\sqrt{\mathcal{N}}`$ | 10 |
| $`N`$ | the unitary matrix of the representative in the cases (a) and (b), with $`D^{\Lambda}(\mathsfit{h})^{\top} N = N\, D^{\Lambda^{\mathsfit{a}}}(\mathsfit{h})^{\top}`$ | 42.2 |
| $`n`$ | the number of elements of a class, before its symbol, such as the 8 of $`\mathsfit{8C_3}`$ | 5 |
| $`n`$ | the index of a family of irreps, with $`n`$ and $`n'`$ the indices of the two factors of a product | 16 |
| normal | whether a subgroup is normal | 0.1 |
| normalizer | the normalizer of a subgroup in the group, by its class | 48 |
| $`\nu_{\mathrm{FS}}`$ | the Frobenius–Schur indicator of an irrep: $`+1`$ (real), $`-1`$ (pseudoreal) or $`0`$ (complex) | 7 |
| $`\mathsf{O}`$ | the rotations of the cube | 3 |
| $`\mathsf{O(3)}`$ | the orthogonal group, $`\mathsf{SO(3)} \cup \mathsfit{i}\,\mathsf{SO(3)}`$, with $`\mathsf{O(2)}`$ the orthogonal group of the plane and $`\mathsf{O(\mathnormal{N})}`$ that of $`N`$ dimensions | 3 |
| $`\mathsf{O_{h}}`$ | $`\mathsf{O}`$ with the inversion | 3 |
| $`\omega`$ | the rotation angle of an element | 4 |
| operators | the irreps of $`\mathsf{G}`$ over $`\mathbb{R}`$ in the Hermitian operators on the space of a level, with their multiplicities | 45.1 |
| ord | the order of an element | 40.2 |
| order | the order of a subgroup | 0.1 |
| $`p`$ | the parity of an irrep $`D^{(J,p)}`$ of $`\mathsf{Pin^{-}(3)}`$: $`p = \pm 1`$ | 11 |
| $`\mathrm{p}`$ | the letter of a real solid harmonic of degree 0 to 3 (s, p, d, f), or of an atomic subshell of that angular momentum (with a power $`n`$, the configuration of $`n`$ electrons in it), or of a component $`\mathrm{R}_x`$, $`\mathrm{R}_y`$, $`\mathrm{R}_z`$ of an axial vector | 13 |
| parent J | the copy of an irrep that $`\mathsf{SU(2)}`$ parentage places in the components of total angular momentum $`J`$, each copy orthogonal to those before | 46 |
| $`\varphi`$ | the golden ratio $`\tfrac{1}{2}\bigl(1 + \sqrt{5}\bigr)`$ | 0.1 |
| $`\pi`$ | the ratio of a circle's circumference to its diameter | 0.1 |
| $`\mathsf{Pin^{-}(3)}`$ | $`\mathsf{SU(2)} \times \{+1, -1\}`$: the double cover of $`\mathsf{O(3)}`$ in which the lift of the inversion is central of order 2 | 40.1 |
| $`\mathsf{Pin^{-}(3)1'}`$ | the parent: the elements of $`\mathsf{Pin^{-}(3)}`$ and their products with time reversal $`\varTheta`$, of square $`\mathsfit{\bar{E}}`$ | 40.1 |
| $`\psi`$ | the azimuth of an element of an atom of the class space, $`\mathsfit{\sigma_v}(\psi)`$ or $`\mathsfit{C_2'}(\psi)`$ | 0.2 |
| $`\psi`$ | the variable of the characters on an arc of the class space, half the angle $`\omega`$ of the lift | 49.2 |
| $`\mathsf{Q_{\mathnormal{n}}}`$ | the generalized quaternion group of order $`n`$ | 2 |
| $`\mathsf{QD_{\mathnormal{n}}}`$ | the quasidihedral group of order $`n`$ | 2 |
| $`q_m`$ | the integer coefficients of a vector stored with a common factor | 14 |
| $`\mathbb{R}`$ | the real numbers | 0.1 |
| reality | the reality of an irrep: real, pseudoreal or complex | 0.1 |
| rule | the number of couplings of each member of a family to a quantity of a kind at every index and rank, by its conditions | 49.7 |
| $`S`$ | an intertwiner: from a parent block to an irrep of a derived record, or the splitting matrix of a corepresentation of $`\mathsf{G1'}`$ into the copies of the terms of its restriction | 14 |
| $`\mathsf{S_{2\mathnormal{N}}}`$ | the cyclic group generated by the rotoreflection $`\mathsfit{\sigma_h} \mathsfit{R_z}(\pi/N)`$ | 3 |
| $`\mathsfit{\sigma}`$ | a mirror of $`\mathsf{I_{h}}`$, of the class $`\mathsfit{15\sigma}`$ | 5 |
| $`\sigma_{x}`$ | the Pauli matrices $`\sigma_x`$, $`\sigma_y`$, $`\sigma_z`$ | 40.1 |
| $`\mathsfit{\sigma_d}`$ | a vertical mirror outside the class of $`\mathsfit{\sigma_v}(0)`$, or a diagonal mirror of $`\mathsf{T_{d}}`$ and $`\mathsf{O_{h}}`$ | 5 |
| $`\mathsfit{\sigma_h}`$ | the horizontal mirror, in the $`xy`$ plane, or a mirror in a coordinate plane in $`\mathsf{T_{h}}`$ and $`\mathsf{O_{h}}`$ | 5 |
| $`\mathsfit{\sigma_v}`$ | a vertical mirror, in the class of $`\mathsfit{\sigma_v}(0)`$ | 5 |
| size | the number of elements of a class | 0.1 |
| $`\mathsf{SL}(2,\mathnormal{q})`$ | the group of the $`2 \times 2`$ matrices of determinant 1 over the field of $`q`$ elements | 2 |
| $`\mathsfit{S_{\mathnormal{n}}^{\mathnormal{k}}}`$ | the rotoreflection: $`\mathsfit{C_{\mathnormal{n}}^{\mathnormal{k}}}`$ and the reflection in the plane normal to its axis ($`k`$ odd) | 5 |
| $`\mathsf{SO(3)}`$ | the group of all rotations, with $`\mathsf{SO(2)}`$ the rotations about one axis and $`\mathsf{SO(\mathnormal{N})}`$ the rotations of $`N`$ dimensions | 3 |
| splits | the kinds and the ranks up to 2 that split a level in first order, each kind by its letters and its ranks | 45.2 |
| square | the class of the squares of the elements of a class (of a continuous group, the square of each antiunitary element of a component) | 40.2 |
| state | a state, up to a positive factor | 45.3 |
| $`\mathsf{SU(2)}`$ | the unitary $`2\times2`$ matrices of determinant 1, the double cover of $`\mathsf{SO(3)}`$ | 40.4 |
| subgrp | a subgroup, the representative of its class | 0.1 |
| $`\mathsf{Sym_{\mathnormal{n}}}`$ | the symmetric group of degree $`n`$ | 2 |
| sym | the symbol of an element | 0.1 |
| $`\mathsf{T}`$ | the rotations of the tetrahedron | 3 |
| $`\mathrm{\scriptsize T}`$ | a three-dimensional irrep | 6 |
| $`t`$ | the variable of the generating functions | 14 |
| $`t`$ | the label of an element $`(\mathsfit{x}, t)`$ of the parent: 0 for a unitary element, 1 for an antiunitary one, with $`u`$ a second one | 40.2 |
| $`\mathsf{T_{d}}`$ | the symmetries of the tetrahedron | 3 |
| $`\mathsf{T_{h}}`$ | $`\mathsf{T}`$ with the inversion | 3 |
| $`\theta`$ | the sign of an element of the parent: $`+1`$ when it is unitary, $`-1`$ when it is antiunitary | 40.1 |
| $`\varTheta`$ | time reversal | 40.1 |
| $`\mathrm{tot}`$ | the normalization $`\sum_m \lvert e_m\rvert^2 F_m`$ of a basis vector | 14 |
| type | the magnetic type of a subgroup, I, II or III | 48 |
| $`U`$ | the unitary part of the matrix of the representative in a corepresentation, $`\mathcal{D}(\mathsfit{a}) = UK`$, with $`U_1`$ and $`U_2`$ those of two factors | 46 |
| $`U(\mathsfit{g})`$ | the canonical lift of the element $`\mathsfit{g}`$ of a point group to $`\mathsf{SU(2)}`$, the lift of its rotation part of nonnegative scalar part, with $`U`$, $`V`$ elements of $`\mathsf{SU(2)}`$ | 21.1 |
| $`\mathbf{v}`$ | the axis of an element, or the normal of its mirror | 4 |
| vector | a symmetry-adapted vector | 0.1 |
| $`x, y, z`$ | the coordinates of a point and the coordinate axes, or the variables of the polynomials | 4 |
| $`\mathsf{Z_{\mathnormal{n}}}`$ | the cyclic group of order $`n`$ | 2 |
| $`\zeta_{n}`$ | the root of unity $`\mathrm{e}^{2\pi\mathrm{i}/n}`$ | 0.1 |
