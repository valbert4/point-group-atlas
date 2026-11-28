# D7d-S14b (D_7d(S_14)b): data/json/D7d-S14b.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec(
    ("count") := 28,
    ("lift_bits") := [ 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
  ),
  ("group") := rec(
    ("centralizer") := rec( ("normalizer_index") := 14, ("symbol") := "2C_i1'" ),
    ("hermann_mauguin") := "-7m'b",
    ("image") := "magnetic/D7d-S14#",
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_7d1'" ),
    ("section_of") := "magnetic-double/2D7d-S14#",
    ("symbol") := "D_7d(S_14)b"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
