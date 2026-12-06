# D1-C1 (D_1(C_1)): data/json/D1-C1.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("corepresentation_table") := "magnetic/D1-C1#/corepresentation_table",
  ("corepresentations") := "magnetic/D1-C1#/corepresentations",
  ("elements") := rec( ("count") := 2, ("lift_bits") := [ 0, 0 ] ),
  ("frame") := "magnetic/D1-C1#/frame",
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "2'",
    ("image") := "magnetic/D1-C1#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2D1-C1#",
    ("symbol") := "D_1(C_1)",
    ("symmetry_number") := "rotation/D1#/group/symmetry_number"
  ),
  ("invariants") := "magnetic/D1-C1#/invariants",
  ("orbifold") := "magnetic/D1-C1#/orbifold",
  ("representative") := "magnetic/D1-C1#/representative",
  ("schema") := "point-group-atlas/magnetic-double/section/1",
  ("signs") := "magnetic/D1-C1#/signs",
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D1-C1#/subgroup_lattice",
    ("nodes") := [
      "magnetic-double/2D1-C1#/subgroup_lattice/nodes/0",
      "magnetic-double/2D1-C1#/subgroup_lattice/nodes/2"
    ]
  )
);
