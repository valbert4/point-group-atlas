# 2O3-1p (Pin^-(3)1'): data/json/2O3-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "Cphi",
      ("inverse") := rec( ("component") := "Cphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    ),
    rec(
      ("component") := "iCphi",
      ("inverse") := rec( ("component") := "iCphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    )
  ],
  ("class_space") := "double/Pinminus3#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Dg", "Dhalfg" ],
    ("group") := "Pin^-(3)1'",
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(1/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(3/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/0"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(1/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(1)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(3/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 10,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 11,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 12,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 13,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 14,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 15,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 16,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 17,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 18,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 19,
        ("table") := "double/SU2#/clebsch_gordan/files/1"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(3/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/2"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(3/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 10,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 11,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 12,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 13,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 14,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 15,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 16,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(3/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 17,
        ("table") := "double/SU2#/clebsch_gordan/files/3"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/4"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(5/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 10,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 11,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 12,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 13,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 14,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(5/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 15,
        ("table") := "double/SU2#/clebsch_gordan/files/5"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/6"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(7/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 10,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 11,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 12,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(7/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 13,
        ("table") := "double/SU2#/clebsch_gordan/files/7"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/8"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(9/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 10,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(9/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 11,
        ("table") := "double/SU2#/clebsch_gordan/files/9"
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/10"
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/10"
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/10"
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/10"
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/10"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(11/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 8,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(11/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 9,
        ("table") := "double/SU2#/clebsch_gordan/files/11"
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/12"
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/12"
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/12"
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/12"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(13/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 6,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(13/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 7,
        ("table") := "double/SU2#/clebsch_gordan/files/13"
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/14"
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/14"
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/14"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(15/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 4,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(15/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 5,
        ("table") := "double/SU2#/clebsch_gordan/files/15"
      ),
      rec(
        ("a") := "D^(8)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/16"
      ),
      rec(
        ("a") := "D^(8)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/16"
      ),
      rec(
        ("a") := "D^(17/2)",
        ("b") := "D^(17/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/17"
      ),
      rec(
        ("a") := "D^(17/2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/17"
      ),
      rec(
        ("a") := "D^(17/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(18)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 2,
        ("table") := "double/SU2#/clebsch_gordan/files/17"
      ),
      rec(
        ("a") := "D^(17/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(37/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 3,
        ("table") := "double/SU2#/clebsch_gordan/files/17"
      ),
      rec(
        ("a") := "D^(9)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(37/2)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/18"
      ),
      rec(
        ("a") := "D^(19/2)",
        ("b") := "D^(19/2)",
        ("couplings") := [
          rec( ("c") := "D^(0)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(1)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(4)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(6)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(8)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(10)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(12)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(14)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(16)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" ),
          rec( ("c") := "D^(18)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19)", ("kappa") := 1, ("phase") := "i", ("separation") := "unique" )
        ],
        ("product") := 0,
        ("table") := "double/SU2#/clebsch_gordan/files/19"
      ),
      rec(
        ("a") := "D^(19/2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec( ("c") := "D^(1/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(3/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(5/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(7/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(9/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(11/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(13/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(15/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(17/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(19/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(21/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(23/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(25/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(27/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(29/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(31/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(33/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(35/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(37/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" ),
          rec( ("c") := "D^(39/2)", ("kappa") := 1, ("phase") := "1", ("separation") := "unique" )
        ],
        ("product") := 1,
        ("table") := "double/SU2#/clebsch_gordan/files/19"
      )
    ],
    ("rules") := [
      "D^(J1) (x) D^(j2) = sum_{j=|J1-j2|}^{J1+j2} D^(j) and D^(j1) (x) D^(j2) = sum_{J=|j1-j2|}^{j1+j2} D^(J), each once; the table lists the blocks of volume II's SU(2) table with a spinor factor, j1 <= j2 <= 10, in its order (the field clebsch_gordan of volume II's record SU2, one file per 2j1)",
      "every coupling is volume II's Condon-Shortley block C with the phase 1 when the integer J among j1, j2 and j is even and i when it is odd: <j1 -m1 j2 -m2 | j -M> = (-1)^(j1+j2-j) <j1 m1 j2 m2 | j M> gives (N1 (x) N2) C = (-1)^J C N, N = (-1)^(j+m) on the spinor kets (U_Theta, CONVENTIONS.md 41.1) and (-1)^m on the vector kets, in the row of m and the column of -m",
      "Pin^-(3)1' only: the coefficients do not depend on the parities; the table lists the blocks of SU(2), whose labels carry no parity, and c has the parity p1 p2"
    ],
    ("twoJ_max_tabulated") := 20
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec(
                ("coefficient") := 2,
                ("constant") := 0,
                ("index_symbol") := "m",
                ("sum") := rec(
                  ("from") := rec( ("coefficient") := -1, ("constant") := 0, ("index_symbol") := "j" ),
                  ("symbol") := "m",
                  ("to") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "j" )
                )
              ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec(
                ("coefficient") := 2,
                ("constant") := 0,
                ("index_symbol") := "m",
                ("sum") := rec(
                  ("from") := rec( ("coefficient") := -1, ("constant") := 0, ("index_symbol") := "j" ),
                  ("symbol") := "m",
                  ("to") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "j" )
                )
              ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        )
      ),
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec(
                ("coefficient") := 2,
                ("constant") := 0,
                ("index_symbol") := "m",
                ("sum") := rec(
                  ("from") := rec( ("coefficient") := -1, ("constant") := 0, ("index_symbol") := "j" ),
                  ("symbol") := "m",
                  ("to") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "j" )
                )
              ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec(
                ("coefficient") := 2,
                ("constant") := 0,
                ("index_symbol") := "m",
                ("sum") := rec(
                  ("from") := rec( ("coefficient") := -1, ("constant") := 0, ("index_symbol") := "j" ),
                  ("symbol") := "m",
                  ("to") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "j" )
                )
              ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ),
      rec( ("component") := "iCphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] )
    ],
    ("rows") := [ [ "Dhalfg" ], [ "Dhalfu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("antidiag") := "(-1)^(j+m), m = j, ..., -j", ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Dhalfg",
      ("index") := "j"
    ),
    rec(
      ("N") := rec( ("antidiag") := "(-1)^(j+m), m = j, ..., -j", ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Dhalfu",
      ("index") := "j"
    )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always" ],
    ("corepresentations") := [ "Dg", "Du", "Dhalfg", "Dhalfu" ],
    ("index_grammar") := [ "J1", "j1", "j2", "J", "j", "K", "|J1-j2|", "J1+j2", "|j1-j2|", "j1+j2", "0", "1", "2j", "2j-1" ],
    ("index_symbols") := rec( ("a") := "J1 or j1", ("b") := "j2", ("square") := "j" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "Dg", ("index") := "J1" ),
        ("b") := rec( ("corepresentation") := "Dhalfg", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dhalfg",
            ("index_range") := rec( ("from") := "|J1-j2|", ("step") := 1, ("symbol") := "j", ("to") := "J1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Dg", ("index") := "J1" ),
        ("b") := rec( ("corepresentation") := "Dhalfu", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dhalfu",
            ("index_range") := rec( ("from") := "|J1-j2|", ("step") := 1, ("symbol") := "j", ("to") := "J1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Du", ("index") := "J1" ),
        ("b") := rec( ("corepresentation") := "Dhalfg", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dhalfu",
            ("index_range") := rec( ("from") := "|J1-j2|", ("step") := 1, ("symbol") := "j", ("to") := "J1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Du", ("index") := "J1" ),
        ("b") := rec( ("corepresentation") := "Dhalfu", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dhalfg",
            ("index_range") := rec( ("from") := "|J1-j2|", ("step") := 1, ("symbol") := "j", ("to") := "J1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Dhalfg", ("index") := "j1" ),
        ("b") := rec( ("corepresentation") := "Dhalfg", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dg",
            ("index_range") := rec( ("from") := "|j1-j2|", ("step") := 1, ("symbol") := "J", ("to") := "j1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Dhalfg", ("index") := "j1" ),
        ("b") := rec( ("corepresentation") := "Dhalfu", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Du",
            ("index_range") := rec( ("from") := "|j1-j2|", ("step") := 1, ("symbol") := "J", ("to") := "j1+j2" ),
            ("multiplicity") := 1
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Dhalfu", ("index") := "j1" ),
        ("b") := rec( ("corepresentation") := "Dhalfu", ("index") := "j2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "Dg",
            ("index_range") := rec( ("from") := "|j1-j2|", ("step") := 1, ("symbol") := "J", ("to") := "j1+j2" ),
            ("multiplicity") := 1
          )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/Pinminus3#",
    ("abstract_type") := "SU(2) o Z_4 x Z_2",
    ("alternative_names") := [ rec( ("source") := fail, ("symbol") := "2O(3)1'" ) ],
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_i1'"
    ),
    ("cover_of") := "magnetic/O3-1p#",
    ("gap_smallgroup_id") := "double/Pinminus3#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinfinfm1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 1, ("symbol") := "Pin^-(3)1'" ),
    ("symbol") := "Pin^-(3)1'",
    ("symmetry_number") := "rotation/O3#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec( ("generators") := [], ("ring") := "double/Pinminus3#/invariants/binary" ),
    ("molien") := "double/Pinminus3#/invariants/molien",
    ("two_vectors") := "magnetic/O3-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/O3-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "K even", "K odd", "K <= 2j", "K > 2j" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "Dhalfg",
        ("from") := "1/2",
        ("index") := "j",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "K even, K <= 2j", ("count") := 1 ),
            rec( ("condition") := "K even, K > 2j", ("count") := 0 ),
            rec( ("condition") := "K odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "K even", ("count") := 0 ),
            rec( ("condition") := "K odd, K <= 2j", ("count") := 1 ),
            rec( ("condition") := "K odd, K > 2j", ("count") := 0 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "Dhalfu",
        ("from") := "1/2",
        ("index") := "j",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "K even, K <= 2j", ("count") := 1 ),
            rec( ("condition") := "K even, K > 2j", ("count") := 0 ),
            rec( ("condition") := "K odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "K even", ("count") := 0 ),
            rec( ("condition") := "K odd, K <= 2j", ("count") := 1 ),
            rec( ("condition") := "K odd, K > 2j", ("count") := 0 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      )
    ],
    ("file") := "data/level_couplings/2O3-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "J_g = 1/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "Dhalfg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_g = 3/2",
        ("case") := "a",
        ("dimension") := 4,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "Dhalfg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_g = 5/2",
        ("case") := "a",
        ("dimension") := 6,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "Dhalfg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_g = 7/2",
        ("case") := "a",
        ("dimension") := 8,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "Dhalfg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "4", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "5", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_u = 1/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "Dhalfu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_u = 3/2",
        ("case") := "a",
        ("dimension") := 4,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "Dhalfu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_u = 5/2",
        ("case") := "a",
        ("dimension") := 6,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "Dhalfu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "J_u = 7/2",
        ("case") := "a",
        ("dimension") := 8,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "Dhalfu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Dg", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "4", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Dg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "5", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dg", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "j", ("rank") := "K" )
  ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("spin_orbitals") := "double/Pinminus3#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfg", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | Pin^-(3)1' = D^(J,p)",
    ("twoJ_max") := 13,
    ("u") := [
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Dhalfu", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subgroup_classes") := rec(
    ("classes") := "magnetic/O3-1p#/subgroup_classes",
    ("continuous") := [
      rec( ("preimage") := "double/2Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinf-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Cinfh#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfh-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfh-Cinf#", ("sections") := [] ),
      rec( ("preimage") := "double/2Cinfv#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfv-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfv-Cinf#", ("sections") := [] ),
      rec( ("preimage") := "double/2Dinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinf-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinf-Cinf#", ("sections") := [] ),
      rec( ("preimage") := "double/2Dinfh#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinfh-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinfh-Dinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinfh-Cinfh#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinfh-Cinfv#", ("sections") := [] ),
      rec( ("preimage") := "double/SU2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2SO3-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/Pinminus3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2O3-SO3#", ("sections") := [] )
    ],
    ("finite") := [
      rec( ("preimage") := "double/2C1#", ("sections") := [ "double/C1#" ] ),
      rec( ("preimage") := "magnetic-double/2C1-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C2-C1#",
        ("sections") := [ "magnetic-double/C2-C1#" ]
      ),
      rec( ("preimage") := "double/2C3#", ("sections") := [ "double/C3#" ] ),
      rec( ("preimage") := "magnetic-double/2C3-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4-C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2C5#", ("sections") := [ "double/C5#" ] ),
      rec( ("preimage") := "magnetic-double/2C5-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C6-C3#",
        ("sections") := [ "magnetic-double/C6-C3#" ]
      ),
      rec( ("preimage") := "double/2C7#", ("sections") := [ "double/C7#" ] ),
      rec( ("preimage") := "magnetic-double/2C7-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8-C4#", ("sections") := [] ),
      rec( ("preimage") := "double/2C9#", ("sections") := [ "double/C9#" ] ),
      rec( ("preimage") := "magnetic-double/2C9-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C10-C5#",
        ("sections") := [ "magnetic-double/C10-C5#" ]
      ),
      rec( ("preimage") := "double/2C11#", ("sections") := [ "double/C11#" ] ),
      rec( ("preimage") := "magnetic-double/2C11-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12-C6#", ("sections") := [] ),
      rec( ("preimage") := "double/2S2#", ("sections") := [ "double/S2#", "double/S2b#" ] ),
      rec( ("preimage") := "magnetic-double/2S2-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S2-C1#", ("sections") := [] ),
      rec( ("preimage") := "double/2S4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S4-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S4-C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2S6#", ("sections") := [ "double/S6#", "double/S6b#" ] ),
      rec( ("preimage") := "magnetic-double/2S6-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S6-C3#", ("sections") := [] ),
      rec( ("preimage") := "double/2S8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S8-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S8-C4#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S10#",
        ("sections") := [ "double/S10#", "double/S10b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S10-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S10-C5#", ("sections") := [] ),
      rec( ("preimage") := "double/2S12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S12-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S12-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S14#",
        ("sections") := [ "double/S14#", "double/S14b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S14-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S14-C7#", ("sections") := [] ),
      rec( ("preimage") := "double/2S16#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S16-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S16-C8#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S18#",
        ("sections") := [ "double/S18#", "double/S18b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S18-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S18-C9#", ("sections") := [] ),
      rec( ("preimage") := "double/2S20#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S20-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S20-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S22#",
        ("sections") := [ "double/S22#", "double/S22b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S22-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S22-C11#", ("sections") := [] ),
      rec( ("preimage") := "double/2S24#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S24-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S24-C12#", ("sections") := [] ),
      rec( ("preimage") := "double/2C2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2h-C2#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C2h-S2#",
        ("sections") := [ "magnetic-double/C2h-S2#", "magnetic-double/C2h-S2b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C2h-C1v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C3h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C3h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C3h-C3#",
        ("sections") := [ "magnetic-double/C3h-C3#" ]
      ),
      rec( ("preimage") := "double/2C4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-C2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-S4#", ("sections") := [] ),
      rec( ("preimage") := "double/2C5h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C5h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C5h-C5#",
        ("sections") := [ "magnetic-double/C5h-C5#" ]
      ),
      rec( ("preimage") := "double/2C6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6h-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C6h-S6#",
        ("sections") := [ "magnetic-double/C6h-S6#", "magnetic-double/C6h-S6b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C6h-C3h#", ("sections") := [] ),
      rec( ("preimage") := "double/2C7h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C7h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C7h-C7#",
        ("sections") := [ "magnetic-double/C7h-C7#" ]
      ),
      rec( ("preimage") := "double/2C8h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-C4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-S8#", ("sections") := [] ),
      rec( ("preimage") := "double/2C9h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C9h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C9h-C9#",
        ("sections") := [ "magnetic-double/C9h-C9#" ]
      ),
      rec( ("preimage") := "double/2C10h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10h-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C10h-S10#",
        ("sections") := [ "magnetic-double/C10h-S10#", "magnetic-double/C10h-S10b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C10h-C5h#", ("sections") := [] ),
      rec( ("preimage") := "double/2C11h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C11h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C11h-C11#",
        ("sections") := [ "magnetic-double/C11h-C11#" ]
      ),
      rec( ("preimage") := "double/2C12h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-C6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-S12#", ("sections") := [] ),
      rec( ("preimage") := "double/2C1v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C1v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C1v-C1#",
        ("sections") := [ "magnetic-double/C1v-C1#" ]
      ),
      rec( ("preimage") := "double/2C2v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2v-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2v-C1v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C3v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C3v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C3v-C3#",
        ("sections") := [ "magnetic-double/C3v-C3#" ]
      ),
      rec( ("preimage") := "double/2C4v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4v-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4v-C2v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C5v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C5v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C5v-C5#",
        ("sections") := [ "magnetic-double/C5v-C5#" ]
      ),
      rec( ("preimage") := "double/2C6v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6v-C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6v-C3v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C7v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C7v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C7v-C7#",
        ("sections") := [ "magnetic-double/C7v-C7#" ]
      ),
      rec( ("preimage") := "double/2C8v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8v-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8v-C4v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C9v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C9v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C9v-C9#",
        ("sections") := [ "magnetic-double/C9v-C9#" ]
      ),
      rec( ("preimage") := "double/2C10v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10v-C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10v-C5v#", ("sections") := [] ),
      rec( ("preimage") := "double/2C11v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C11v-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C11v-C11#",
        ("sections") := [ "magnetic-double/C11v-C11#" ]
      ),
      rec( ("preimage") := "double/2C12v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12v-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12v-C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12v-C6v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2-C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2D3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D3-C3#",
        ("sections") := [ "magnetic-double/D3-C3#" ]
      ),
      rec( ("preimage") := "double/2D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-D2#", ("sections") := [] ),
      rec( ("preimage") := "double/2D5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D5-C5#",
        ("sections") := [ "magnetic-double/D5-C5#" ]
      ),
      rec( ("preimage") := "double/2D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-D3#", ("sections") := [] ),
      rec( ("preimage") := "double/2D7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D7-C7#",
        ("sections") := [ "magnetic-double/D7-C7#" ]
      ),
      rec( ("preimage") := "double/2D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-D4#", ("sections") := [] ),
      rec( ("preimage") := "double/2D9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D9-C9#",
        ("sections") := [ "magnetic-double/D9-C9#" ]
      ),
      rec( ("preimage") := "double/2D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-D5#", ("sections") := [] ),
      rec( ("preimage") := "double/2D11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D11-C11#",
        ("sections") := [ "magnetic-double/D11-C11#" ]
      ),
      rec( ("preimage") := "double/2D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-D6#", ("sections") := [] ),
      rec( ("preimage") := "double/2D2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2h-D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2h-C2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2h-C2v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D3h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3h-D3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3h-C3h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3h-C3v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-C4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-C4v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-D2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-D2d#", ("sections") := [] ),
      rec( ("preimage") := "double/2D5h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5h-D5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5h-C5h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5h-C5v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-C6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-C6v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-D3d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-D3h#", ("sections") := [] ),
      rec( ("preimage") := "double/2D7h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7h-D7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7h-C7h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7h-C7v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D8h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-C8h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-C8v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-D4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-D4d#", ("sections") := [] ),
      rec( ("preimage") := "double/2D9h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9h-D9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9h-C9h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9h-C9v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D10h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-C10h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-C10v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-D5d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-D5h#", ("sections") := [] ),
      rec( ("preimage") := "double/2D11h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11h-D11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11h-C11h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11h-C11v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D12h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-C12h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-C12v#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-D6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-D6d#", ("sections") := [] ),
      rec( ("preimage") := "double/2D2d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2d-D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2d-S4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2d-C2v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D3d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3d-D3#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D3d-S6#",
        ("sections") := [ "magnetic-double/D3d-S6#", "magnetic-double/D3d-S6b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D3d-C3v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D4d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4d-D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4d-S8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4d-C4v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D5d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5d-D5#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D5d-S10#",
        ("sections") := [ "magnetic-double/D5d-S10#", "magnetic-double/D5d-S10b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D5d-C5v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D6d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6d-D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6d-S12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6d-C6v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D7d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7d-D7#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D7d-S14#",
        ("sections") := [ "magnetic-double/D7d-S14#", "magnetic-double/D7d-S14b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D7d-C7v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D8d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8d-D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8d-S16#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8d-C8v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D9d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9d-D9#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D9d-S18#",
        ("sections") := [ "magnetic-double/D9d-S18#", "magnetic-double/D9d-S18b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D9d-C9v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D10d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10d-D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10d-S20#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10d-C10v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D11d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11d-D11#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D11d-S22#",
        ("sections") := [ "magnetic-double/D11d-S22#", "magnetic-double/D11d-S22b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D11d-C11v#", ("sections") := [] ),
      rec( ("preimage") := "double/2D12d#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12d-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12d-D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12d-S24#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12d-C12v#", ("sections") := [] ),
      rec( ("preimage") := "double/2T#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2T-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Th#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Th-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Th-T#", ("sections") := [] ),
      rec( ("preimage") := "double/2Td#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Td-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Td-T#", ("sections") := [] ),
      rec( ("preimage") := "double/2O#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2O-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2O-T#", ("sections") := [] ),
      rec( ("preimage") := "double/2Oh#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Oh-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Oh-O#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Oh-Th#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Oh-Td#", ("sections") := [] ),
      rec( ("preimage") := "double/2I#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2I-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Ih#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Ih-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Ih-I#", ("sections") := [] )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [
        rec(
          ("corepresentation") := "Dg",
          ("index_range") := rec( ("from") := "0", ("step") := 2, ("symbol") := "K", ("to") := "2j-1" ),
          ("multiplicity") := 1
        )
      ],
      ("corepresentation") := "Dhalfg",
      ("cubes") := [
        rec(
          ("j") := 1/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfg", ("index") := 3/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 3/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfg", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 9/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 5/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfg", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 7/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 9/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 11/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 15/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 7/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfg", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 7/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 9/2, ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 11/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 13/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 15/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 17/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfg", ("index") := 21/2, ("multiplicity") := 1 )
          ]
        )
      ],
      ("index") := "j",
      ("symmetrized_cube") := [
        rec(
          ("corepresentation") := "Dhalfg",
          ("index_range") := rec( ("from") := "1/2", ("step") := 1, ("symbol") := "K", ("to") := "3j" ),
          ("multiplicity") := "the coefficient of t^(3j-K) in (1-t^(2j+1))(1-t^(2j+2))(1-t^(2j+3))/((1-t^2)(1-t^3))"
        )
      ],
      ("symmetrized_square") := [
        rec(
          ("corepresentation") := "Dg",
          ("index_range") := rec( ("from") := "1", ("step") := 2, ("symbol") := "K", ("to") := "2j" ),
          ("multiplicity") := 1
        )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [
        rec(
          ("corepresentation") := "Dg",
          ("index_range") := rec( ("from") := "0", ("step") := 2, ("symbol") := "K", ("to") := "2j-1" ),
          ("multiplicity") := 1
        )
      ],
      ("corepresentation") := "Dhalfu",
      ("cubes") := [
        rec(
          ("j") := 1/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfu", ("index") := 3/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 3/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfu", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 9/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 5/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfu", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 7/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 9/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 11/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 15/2, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("j") := 7/2,
          ("terms") := [
            rec( ("corepresentation") := "Dhalfu", ("index") := 3/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 5/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 7/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 9/2, ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 11/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 13/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 15/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 17/2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Dhalfu", ("index") := 21/2, ("multiplicity") := 1 )
          ]
        )
      ],
      ("index") := "j",
      ("symmetrized_cube") := [
        rec(
          ("corepresentation") := "Dhalfu",
          ("index_range") := rec( ("from") := "1/2", ("step") := 1, ("symbol") := "K", ("to") := "3j" ),
          ("multiplicity") := "the coefficient of t^(3j-K) in (1-t^(2j+1))(1-t^(2j+2))(1-t^(2j+3))/((1-t^2)(1-t^3))"
        )
      ],
      ("symmetrized_square") := [
        rec(
          ("corepresentation") := "Dg",
          ("index_range") := rec( ("from") := "1", ("step") := 2, ("symbol") := "K", ("to") := "2j" ),
          ("multiplicity") := 1
        )
      ]
    )
  ],
  ("unitary_irreps") := "double/Pinminus3#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/O3-1p#/corepresentations",
  ("vector_products") := "magnetic/O3-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 2, ("1,3") := 0, ("2,1") := 0, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 1, ("2,1") := 2, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 2, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "Dhalfg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 5, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 3, ("2,1") := 3, ("2,2") := 5, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 5, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 5, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "Dhalfg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "Dhalfg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "Dhalfg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 2, ("1,3") := 0, ("2,1") := 0, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 1, ("2,1") := 2, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 2, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "Dhalfu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 5, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 3, ("2,1") := 3, ("2,2") := 5, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 5, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 5, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "Dhalfu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "Dhalfu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "Dhalfu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] )
      )
    )
  ]
);
