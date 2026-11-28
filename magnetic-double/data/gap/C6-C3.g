# C6-C3 (C_6(C_3)): data/json/C6-C3.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec( ("count") := 6, ("lift_bits") := [ 0, 0, 1, 1, 1, 1 ] ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "6'",
    ("image") := "magnetic/C6-C3#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C6-C3#",
    ("symbol") := "C_6(C_3)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
