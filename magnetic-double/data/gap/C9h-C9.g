# C9h-C9 (C_9h(C_9)): data/json/C9h-C9.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec(
    ("count") := 18,
    ("lift_bits") := [ 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1 ]
  ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "-18'",
    ("image") := "magnetic/C9h-C9#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C9h-C9#",
    ("symbol") := "C_9h(C_9)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
