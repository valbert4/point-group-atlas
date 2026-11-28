# C2h-S2 (C_2h(S_2)): data/json/C2h-S2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec( ("count") := 4, ("lift_bits") := [ 0, 0, 0, 0 ] ),
  ("group") := rec(
    ("hermann_mauguin") := "2'/m'",
    ("image") := "magnetic/C2h-S2#",
    ("magnetic_type") := "III",
    ("section_of") := "magnetic-double/2C2h-S2#",
    ("symbol") := "C_2h(S_2)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
