# 2S2-1p (2S_21'): data/json/2S2-1p.json as a GAP record.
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
      ("ambivalent") := false,
      ("class") := "i",
      ("element_order") := 4,
      ("inverse_class") := "bi",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bi",
      ("element_order") := 4,
      ("inverse_class") := "i",
      ("power_map") := "bE"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "Au", "A1hg", "A1hu" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "A1hg",
        ("couplings") := [
          rec(
            ("c") := "A1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2S2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "A1hu",
        ("couplings") := [
          rec(
            ("c") := "A1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2S2#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "A1hg",
        ("couplings") := [
          rec(
            ("c") := "A1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2S2#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "A1hu",
        ("couplings") := [
          rec(
            ("c") := "A1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2S2#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1hg",
        ("b") := "A1hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "Ag",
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
      ),
      rec(
        ("a") := "A1hg",
        ("b") := "A1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Au",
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
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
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
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "A1hu",
        ("b") := "A1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "Ag",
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
    ("characters") := [ [ 2, -2, 2, -2 ], [ 2, -2, -2, 2 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "i" ], [ "bi" ] ],
    ("rows") := [ [ "A1hg", "A1hg" ], [ "A1hu", "A1hu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2S2#/clebsch_gordan/products/4/couplings/0",
      ("case") := "b",
      ("irrep") := "A1hg"
    ),
    rec(
      ("N") := "double/2S2#/clebsch_gordan/products/6/couplings/0",
      ("case") := "b",
      ("irrep") := "A1hu"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "Ag", "Au", "A1hg", "A1hu" ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "A1hg",
        ("terms") := [ rec( ("corepresentation") := "A1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "A1hu",
        ("terms") := [ rec( ("corepresentation") := "A1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "A1hg",
        ("terms") := [ rec( ("corepresentation") := "A1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "A1hu",
        ("terms") := [ rec( ("corepresentation") := "A1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1hg",
        ("b") := "A1hg",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 4 ) ]
      ),
      rec(
        ("a") := "A1hg",
        ("b") := "A1hu",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 4 ) ]
      ),
      rec(
        ("a") := "A1hu",
        ("b") := "A1hu",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 4 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2S2#",
    ("abstract_type") := "Z_4 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 1, ("symbol") := "Pin^-(3)1'" ),
    ("cover_of") := "magnetic/S2-1p#",
    ("gap_smallgroup_id") := [ 8, 2 ],
    ("hermann_mauguin") := "^d-11'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "Pin^-(3)1'"
    ),
    ("symbol") := "2S_21'",
    ("symmetry_number") := "rotation/S2#/group/symmetry_number"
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
      ("ring") := "double/2S2#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "b",
          ("irrep") := "A1hg",
          ("module") := "double/2S2#/invariants/binary/semi_invariants/0",
          ("pairs") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 1 )
          ]
        )
      ]
    ),
    ("molien") := "double/2S2#/invariants/molien",
    ("two_vectors") := "magnetic/S2-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/S2-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2S2-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "b",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "A1hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 5, 0, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 9, 0, 21, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 15, 0, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 3, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 9, 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 9 ] )
        )
      ),
      rec(
        ("case") := "b",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "A1hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 5, 0, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 9, 0, 21, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 15, 0, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 3, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 9, 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 9 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 5, 0, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 9, 0, 21, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 15, 0, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 3, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 9, 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 9 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 6 ) ],
          ("odd") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 10 ) ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 6, 0, 30, 0, 54 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 18, 0, 42, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 30, 0, 70, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 10, 0, 50, 0, 90 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 6, 0, 18 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 18, 0, 6 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 30, 0, 10 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 10, 0, 30 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2S2#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("A1hg") := 1, ("A1hu") := 0 ),
      rec( ("A1hg") := 2, ("A1hu") := 0 ),
      rec( ("A1hg") := 3, ("A1hu") := 0 ),
      rec( ("A1hg") := 4, ("A1hu") := 0 ),
      rec( ("A1hg") := 5, ("A1hu") := 0 ),
      rec( ("A1hg") := 6, ("A1hu") := 0 ),
      rec( ("A1hg") := 7, ("A1hu") := 0 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("A1hg") := 0, ("A1hu") := 1 ),
      rec( ("A1hg") := 0, ("A1hu") := 2 ),
      rec( ("A1hg") := 0, ("A1hu") := 3 ),
      rec( ("A1hg") := 0, ("A1hu") := 4 ),
      rec( ("A1hg") := 0, ("A1hu") := 5 ),
      rec( ("A1hg") := 0, ("A1hu") := 6 ),
      rec( ("A1hg") := 0, ("A1hu") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/S2-1p#/subgroup_lattice",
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
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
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
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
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
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "A1hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1hg", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "A1hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
    )
  ],
  ("unitary_irreps") := "double/2S2#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/S2-1p#/corepresentations",
  ("vector_products") := "magnetic/S2-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 54, ("1,3") := 0, ("2,1") := 0, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 54, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 27, ("1,2") := 0, ("1,3") := 90, ("2,1") := 0, ("2,2") := 36, ("3,1") := 90 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 54, ("1,3") := 0, ("2,1") := 0, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 54, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 27, ("1,2") := 0, ("1,3") := 90, ("2,1") := 0, ("2,2") := 36, ("3,1") := 90 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 54, ("1,3") := 0, ("2,1") := 0, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 54, ("1,3") := 30, ("2,1") := 54, ("2,2") := 36, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 54, ("2,2") := 36, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 27, ("1,2") := 0, ("1,3") := 90, ("2,1") := 0, ("2,2") := 36, ("3,1") := 90 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 1, 1 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 9, 3, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 180, ("1,3") := 0, ("2,1") := 0, ("2,2") := 216, ("3,1") := 0 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 180, ("2,2") := 216, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 90,
            ("1,2") := 0,
            ("1,3") := 300,
            ("2,1") := 0,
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
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 0, 18 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 6, 0, 18 ] )
      )
    )
  ]
);
