# C2h-S2b (C_2h(S_2)b): data/json/C2h-S2b.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("corepresentation_table") := "magnetic/C2h-S2#/corepresentation_table",
  ("corepresentations") := "magnetic/C2h-S2#/corepresentations",
  ("elements") := rec( ("count") := 4, ("lift_bits") := [ 0, 0, 1, 1 ] ),
  ("frame") := "magnetic/C2h-S2#/frame",
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "2'/m'b",
    ("image") := "magnetic/C2h-S2#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C2h-S2#",
    ("symbol") := "C_2h(S_2)b",
    ("symmetry_number") := "rotation/C2h#/group/symmetry_number"
  ),
  ("invariants") := "magnetic/C2h-S2#/invariants",
  ("orbifold") := "magnetic/C2h-S2#/orbifold",
  ("representative") := "magnetic/C2h-S2#/representative",
  ("schema") := "point-group-atlas/magnetic-double/section/1",
  ("signs") := "magnetic/C2h-S2#/signs",
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C2h-S2#/subgroup_lattice",
    ("nodes") := [
      "magnetic-double/2C2h-S2#/subgroup_lattice/nodes/0",
      "magnetic-double/2C2h-S2#/subgroup_lattice/nodes/2",
      "magnetic-double/2C2h-S2#/subgroup_lattice/nodes/5",
      "magnetic-double/2C2h-S2#/subgroup_lattice/nodes/7",
      "magnetic-double/2C2h-S2#/subgroup_lattice/nodes/12"
    ]
  )
);
