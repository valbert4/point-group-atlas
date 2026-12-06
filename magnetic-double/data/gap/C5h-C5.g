# C5h-C5 (C_5h(C_5)): data/json/C5h-C5.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("corepresentation_table") := "magnetic/C5h-C5#/corepresentation_table",
  ("corepresentations") := "magnetic/C5h-C5#/corepresentations",
  ("elements") := rec( ("count") := 10, ("lift_bits") := [ 0, 1, 0, 0, 1, 0, 0, 1, 0, 1 ] ),
  ("frame") := "magnetic/C5h-C5#/frame",
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "-10'",
    ("image") := "magnetic/C5h-C5#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C5h-C5#",
    ("symbol") := "C_5h(C_5)",
    ("symmetry_number") := "rotation/C5h#/group/symmetry_number"
  ),
  ("invariants") := "magnetic/C5h-C5#/invariants",
  ("orbifold") := "magnetic/C5h-C5#/orbifold",
  ("representative") := "magnetic/C5h-C5#/representative",
  ("schema") := "point-group-atlas/magnetic-double/section/1",
  ("signs") := "magnetic/C5h-C5#/signs",
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C5h-C5#/subgroup_lattice",
    ("nodes") := [
      "magnetic-double/2C5h-C5#/subgroup_lattice/nodes/0",
      "magnetic-double/2C5h-C5#/subgroup_lattice/nodes/2",
      "magnetic-double/2C5h-C5#/subgroup_lattice/nodes/5",
      "magnetic-double/2C5h-C5#/subgroup_lattice/nodes/7"
    ]
  )
);
