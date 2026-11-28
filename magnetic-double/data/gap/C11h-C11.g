# C11h-C11 (C_11h(C_11)): data/json/C11h-C11.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec(
    ("count") := 22,
    ("lift_bits") := [ 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1 ]
  ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "-22'",
    ("image") := "magnetic/C11h-C11#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C11h-C11#",
    ("symbol") := "C_11h(C_11)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
