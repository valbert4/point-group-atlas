# D7d-S14 (D_7d(S_14)): data/json/D7d-S14.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec(
    ("count") := 28,
    ("lift_bits") := [ 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1 ]
  ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 14, ("symbol") := "2C_i1'" ),
    ("hermann_mauguin") := "-7m'",
    ("image") := "magnetic/D7d-S14#",
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_7d1'" ),
    ("section_of") := "magnetic-double/2D7d-S14#",
    ("symbol") := "D_7d(S_14)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
