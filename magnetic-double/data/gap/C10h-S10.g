# C10h-S10 (C_10h(S_10)): data/json/C10h-S10.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec(
    ("count") := 20,
    ("lift_bits") := [ 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0 ]
  ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "2C_infh1'" ),
    ("hermann_mauguin") := "10'/m'",
    ("image") := "magnetic/C10h-S10#",
    ("magnetic_type") := "III",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_infh1'"
    ),
    ("section_of") := "magnetic-double/2C10h-S10#",
    ("symbol") := "C_10h(S_10)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
