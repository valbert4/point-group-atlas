# C2-C1 (C_2(C_1)): data/json/C2-C1.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("elements") := rec( ("count") := 2, ("lift_bits") := [ 0, 0 ] ),
  ("group") := rec(
    ("hermann_mauguin") := "2'",
    ("image") := "magnetic/C2-C1#",
    ("magnetic_type") := "III",
    ("section_of") := "magnetic-double/2C2-C1#",
    ("symbol") := "C_2(C_1)"
  ),
  ("schema") := "point-group-atlas/magnetic-double/section/1"
);
