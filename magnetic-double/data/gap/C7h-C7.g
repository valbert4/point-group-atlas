# C7h-C7 (C_7h(C_7)): data/json/C7h-C7.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("corepresentation_table") := "magnetic/C7h-C7#/corepresentation_table",
  ("corepresentations") := "magnetic/C7h-C7#/corepresentations",
  ("elements") := rec( ("count") := 14, ("lift_bits") := [ 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1 ] ),
  ("frame") := "magnetic/C7h-C7#/frame",
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "-14'",
    ("image") := "magnetic/C7h-C7#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C7h-C7#",
    ("symbol") := "C_7h(C_7)",
    ("symmetry_number") := "rotation/C7h#/group/symmetry_number"
  ),
  ("invariants") := "magnetic/C7h-C7#/invariants",
  ("orbifold") := "magnetic/C7h-C7#/orbifold",
  ("representative") := "magnetic/C7h-C7#/representative",
  ("schema") := "point-group-atlas/magnetic-double/section/1",
  ("signs") := "magnetic/C7h-C7#/signs",
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C7h-C7#/subgroup_lattice",
    ("nodes") := [
      "magnetic-double/2C7h-C7#/subgroup_lattice/nodes/0",
      "magnetic-double/2C7h-C7#/subgroup_lattice/nodes/2",
      "magnetic-double/2C7h-C7#/subgroup_lattice/nodes/5",
      "magnetic-double/2C7h-C7#/subgroup_lattice/nodes/7"
    ]
  )
);
