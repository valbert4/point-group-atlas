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
    ("symbol") := "2C_11'",
    ("symmetry_number") := "rotation/C1#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 1 ), rec( ("e") := 1, ("generator") := 3 ) ],
          ("degree") := 2
        ),
        rec(
          ("components") := [
            rec( ("generator") := 1, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ -1, 1 ] )
          ],
          ("degree") := 2,
          ("factor") := E(4)
        ),
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 2 )
      ],
      ("real_form") := "pointless",
      ("relation") := rec(
        ("degree") := 4,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 4 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 2, 0, 0 ], ("value") := 1 )
        ]
      ),
      ("ring") := "double/2C1#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "b",
          ("irrep") := "A1h",
          ("module") := "double/2C1#/invariants/binary/semi_invariants/0",
          ("pairs") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 1 )
          ]
        )
      ]
    ),
    ("molien") := "double/2C1#/invariants/molien",
    ("two_vectors") := "magnetic/C1-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C1-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C1-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "b",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "A1h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 3 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 5, 7, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 3, 5, 7, 9 ] ),
          ("magnetic") := rec( ("count") := [ 3, 9, 15, 21, 27 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 9, 15, 21, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 3, 3 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 3 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 5, 7, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 3, 5, 7, 9 ] ),
          ("magnetic") := rec( ("count") := [ 3, 9, 15, 21, 27 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 9, 15, 21, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 3, 3 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A", ("multiplicity") := 6 ) ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 10 ) ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 6, 18, 30, 42, 54 ] ),
          ("electric-toroidal") := rec( ("count") := [ 6, 18, 30, 42, 54 ] ),
          ("magnetic") := rec( ("count") := [ 10, 30, 50, 70, 90 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 10, 30, 50, 70, 90 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 6, 6 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 6, 6 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 10, 10 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 10, 10 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2C1#/spin_orbitals",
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
  ("vector_products") := "magnetic/C1-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 54,
            ("1,3") := 90,
            ("2,1") := 18,
            ("2,2") := 36,
            ("3,1") := 90
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 18,
            ("1,3") := 90,
            ("2,1") := 54,
            ("2,2") := 36,
            ("3,1") := 90
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 54,
            ("1,3") := 90,
            ("2,1") := 18,
            ("2,2") := 36,
            ("3,1") := 90
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 18,
            ("1,3") := 90,
            ("2,1") := 54,
            ("2,2") := 36,
            ("3,1") := 90
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 90,
            ("1,2") := 180,
            ("1,3") := 300,
            ("2,1") := 108,
            ("2,2") := 216,
            ("3,1") := 300
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 54,
            ("1,2") := 180,
            ("1,3") := 180,
            ("2,1") := 180,
            ("2,2") := 216,
            ("3,1") := 180
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 54,
            ("1,2") := 180,
            ("1,3") := 180,
            ("2,1") := 180,
            ("2,2") := 216,
            ("3,1") := 180
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 90,
            ("1,2") := 108,
            ("1,3") := 300,
            ("2,1") := 180,
            ("2,2") := 216,
            ("3,1") := 300
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 6 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 30, 18, 10 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 6 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 30, 18, 10 ] )
      )
    )
  ]
);
