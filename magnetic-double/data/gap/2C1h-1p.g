# 2C1h-1p (2C_1h1'): data/json/2C1h-1p.json as a GAP record.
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
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sh",
      ("element_order") := 2,
      ("inverse_class") := "sh",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bsh",
      ("element_order") := 2,
      ("inverse_class") := "bsh",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ap", "App", "E1hp" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C1h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ap",
            ("kappa") := 2,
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
          ),
          rec(
            ("N") := 2,
            ("c") := "App",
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
            ("c") := "App",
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
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "sh", "bsh" ] ],
    ("rows") := [ [ "E1hp", "E1hpp" ] ]
  ),
  ("corepresentations") := [ rec( ("case") := "c", ("irrep") := "E1hp", ("partner") := "E1hpp" ) ],
  ("fusion") := rec(
    ("corepresentations") := [ "Ap", "App", "E1hp" ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C1h#",
    ("abstract_type") := "Z_4 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C1h-1p#",
    ("gap_smallgroup_id") := [ 8, 2 ],
    ("hermann_mauguin") := "^dm1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_1h1'"
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1hp") := 1 ),
      rec( ("E1hp") := 2 ),
      rec( ("E1hp") := 3 ),
      rec( ("E1hp") := 4 ),
      rec( ("E1hp") := 5 ),
      rec( ("E1hp") := 6 ),
      rec( ("E1hp") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1hp") := 1 ),
      rec( ("E1hp") := 2 ),
      rec( ("E1hp") := 3 ),
      rec( ("E1hp") := 4 ),
      rec( ("E1hp") := 5 ),
      rec( ("E1hp") := 6 ),
      rec( ("E1hp") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C1h-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "App", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C1h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C1h-1p#/corepresentations",
  ("vector_products") := "magnetic/C1h-1p#/fusion"
);
