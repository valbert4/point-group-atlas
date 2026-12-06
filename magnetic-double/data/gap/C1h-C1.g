# C1h-C1 (C_1h(C_1)): data/json/C1h-C1.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("corepresentation_table") := "magnetic/C1h-C1#/corepresentation_table",
  ("corepresentations") := "magnetic/C1h-C1#/corepresentations",
  ("elements") := rec( ("count") := 2, ("lift_bits") := [ 0, 0 ] ),
  ("frame") := "magnetic/C1h-C1#/frame",
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "m'",
    ("image") := "magnetic/C1h-C1#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C1h-C1#",
    ("symbol") := "C_1h(C_1)",
    ("symmetry_number") := "rotation/C1h#/group/symmetry_number"
  ),
  ("invariants") := "magnetic/C1h-C1#/invariants",
  ("orbifold") := "magnetic/C1h-C1#/orbifold",
  ("representative") := "magnetic/C1h-C1#/representative",
  ("schema") := "point-group-atlas/magnetic-double/section/1",
  ("signs") := "magnetic/C1h-C1#/signs",
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C1h-C1#/subgroup_lattice",
    ("nodes") := [
      "magnetic-double/2C1h-C1#/subgroup_lattice/nodes/0",
      "magnetic-double/2C1h-C1#/subgroup_lattice/nodes/2"
    ]
  )
);
