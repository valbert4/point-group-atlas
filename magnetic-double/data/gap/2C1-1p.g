# 2C1-1p (2C_11'): data/json/2C1-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "E",
      ("element_order") := 4,
      ("inverse_class") := "bE",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bE",
      ("element_order") := 4,
      ("inverse_class") := "E",
      ("power_map") := "bE"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "A1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A1h",
        ("couplings") := [
          rec(
            ("c") := "A1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1h",
        ("b") := "A1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2 ] ],
    ("classes") := [ [ "E" ], [ "bE" ] ],
    ("rows") := [ [ "A1h", "A1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2C1#/clebsch_gordan/products/1/couplings/0",
      ("case") := "b",
      ("irrep") := "A1h"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "A", "A1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A1h",
        ("terms") := [ rec( ("corepresentation") := "A1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1h",
        ("b") := "A1h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 4 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C1#",
    ("abstract_type") := "Z_4",
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "Pin^-(3)1'" ),
    ("cover_of") := "magnetic/C1-1p#",
    ("gap_smallgroup_id") := [ 4, 1 ],
    ("hermann_mauguin") := "^d11'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "Pin^-(3)1'"
    ),
    ("symbol") := "2C_11'"
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("A1h") := 1 ),
      rec( ("A1h") := 2 ),
      rec( ("A1h") := 3 ),
      rec( ("A1h") := 4 ),
      rec( ("A1h") := 5 ),
      rec( ("A1h") := 6 ),
      rec( ("A1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("A1h") := 1 ),
      rec( ("A1h") := 2 ),
      rec( ("A1h") := 3 ),
      rec( ("A1h") := 4 ),
      rec( ("A1h") := 5 ),
      rec( ("A1h") := 6 ),
      rec( ("A1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C1-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n02",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n02",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n02",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n02",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n02",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n02",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n02",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "A1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 3 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C1#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C1-1p#/corepresentations",
  ("vector_products") := "magnetic/C1-1p#/fusion"
);
