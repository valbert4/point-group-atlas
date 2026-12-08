# 2C3h-1p (2C_3h1'): data/json/2C3h-1p.json as a GAP record.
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
      ("class") := "C3",
      ("element_order") := 12,
      ("inverse_class") := "bC32",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC3",
      ("element_order") := 12,
      ("inverse_class") := "C32",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C32",
      ("element_order") := 12,
      ("inverse_class") := "bC3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC32",
      ("element_order") := 12,
      ("inverse_class") := "C3",
      ("power_map") := "C3"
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
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S3",
      ("element_order") := 6,
      ("inverse_class") := "bS35",
      ("power_map") := "bC32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS3",
      ("element_order") := 6,
      ("inverse_class") := "S35",
      ("power_map") := "bC32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S35",
      ("element_order") := 6,
      ("inverse_class") := "bS3",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS35",
      ("element_order") := 6,
      ("inverse_class") := "S3",
      ("power_map") := "bC3"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "App", "1E1pp", "E1hp", "E3hp", "E5hp" ],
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
            ("pointer") := "double/2C3h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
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
            ("c") := "E5hp",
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
        ("a") := "App",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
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
        ("a") := "App",
        ("b") := "E5hp",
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
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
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
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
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
            ("separation") := "row order"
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
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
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
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3h#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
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
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 2, -2, 1, -1, 0, 2*E(12)+-1*E(12)^3, -2*E(12)+E(12)^3 ],
      [ 2, -2, -2, 2, 0, 0, 0 ],
      [ 2, -2, 1, -1, 0, -2*E(12)+E(12)^3, 2*E(12)+-1*E(12)^3 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C3", "C32" ],
      [ "bC3", "bC32" ],
      [ "sh", "bsh" ],
      [ "S3", "S35" ],
      [ "bS3", "bS35" ]
    ],
    ("rows") := [ [ "E1hp", "E1hpp" ], [ "E3hp", "E3hpp" ], [ "E5hp", "E5hpp" ] ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("irrep") := "E1hp", ("partner") := "E1hpp" ),
    rec( ("case") := "c", ("irrep") := "E3hp", ("partner") := "E3hpp" ),
    rec( ("case") := "c", ("irrep") := "E5hp", ("partner") := "E5hpp" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "App", "1E1pp", "E1hp", "E3hp", "E5hp" ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C3h#",
    ("abstract_type") := "Z_12 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C3h-1p#",
    ("gap_smallgroup_id") := [ 24, 9 ],
    ("hermann_mauguin") := "^d-61'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_3h1'",
    ("symmetry_number") := "rotation/C3h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := 1, ("generator") := 3 ) ],
          ("degree") := 12
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ -1, 1 ] )
          ],
          ("degree") := 12,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 12, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C3h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "c",
          ("irrep") := "1E1p",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/0",
          ("partner") := "2E1p"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1p",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/1",
          ("partner") := "1E1p"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("generator") := 1 ), rec( ("e") := 1, ("generator") := 2 ) ],
              ("degree") := 6
            ),
            rec(
              ("components") := [
                rec( ("generator") := 1, ("q") := [ 1, 1 ] ),
                rec( ("generator") := 2, ("q") := [ -1, 1 ] )
              ],
              ("degree") := 6,
              ("factor") := E(4)
            )
          ],
          ("irrep") := "App",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1pp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/3",
          ("partner") := "2E1pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1pp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/4",
          ("partner") := "1E1pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E1hp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/5",
          ("partner") := "E1hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E3hp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/6",
          ("partner") := "E3hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E5hp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/7",
          ("partner") := "E5hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E1hpp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/8",
          ("partner") := "E1hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E3hpp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/9",
          ("partner") := "E3hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E5hpp",
          ("module") := "double/2C3h#/invariants/binary/semi_invariants/10",
          ("partner") := "E5hp"
        )
      ]
    ),
    ("molien") := "double/2C3h#/invariants/molien",
    ("two_vectors") := "magnetic/C3h-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C3h-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C3h-1p.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "E1hp", "E1hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 2, 3, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 4, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 3, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 2, 3 ] )
        )
      ),
      rec(
        ("blocks") := [ "E3hp", "E3hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "App", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 2, 1, 2, 5, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 2, 1, 4, 5 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 2, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 2, 0, 1, 2 ] )
        )
      ),
      rec(
        ("blocks") := [ "E5hp", "E5hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 2, 3, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 4, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 3, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 2, 3 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 2, 3, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 4, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 3, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 2, 3 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "App", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 2, 6, 8, 8 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 4, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 2, 6, 8, 12, 16 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 4, 8, 12, 14 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 0, 4, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 2, 4, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 2, 2, 4, 2 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2C3h#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1hp") := 1, ("E3hp") := 0, ("E5hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 2 ),
      rec( ("E1hp") := 1, ("E3hp") := 2, ("E5hp") := 2 ),
      rec( ("E1hp") := 2, ("E3hp") := 2, ("E5hp") := 2 ),
      rec( ("E1hp") := 3, ("E3hp") := 2, ("E5hp") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1hp") := 0, ("E3hp") := 0, ("E5hp") := 1 ),
      rec( ("E1hp") := 0, ("E3hp") := 1, ("E5hp") := 1 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1 ),
      rec( ("E1hp") := 2, ("E3hp") := 1, ("E5hp") := 1 ),
      rec( ("E1hp") := 2, ("E3hp") := 2, ("E5hp") := 1 ),
      rec( ("E1hp") := 2, ("E3hp") := 2, ("E5hp") := 2 ),
      rec( ("E1hp") := 2, ("E3hp") := 2, ("E5hp") := 3 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C3h-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n09",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n05", "n06", "n07" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "double/2C3h#",
        ("symbol") := "2C_3h"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08", "n09", "n10" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "magnetic-double/2C3h-C3#",
        ("symbol") := "2C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n11", "n12", "n13", "n14" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 24,
        ("record") := "magnetic-double/2C3h-1p#",
        ("symbol") := "2C_3h1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "App", ("multiplicity") := 2 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C3h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C3h-1p#/corepresentations",
  ("vector_products") := "magnetic/C3h-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 12, ("1,3") := 14, ("2,1") := 2, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 4, ("2,1") := 12, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 2, ("1,3") := 16, ("2,1") := 6, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hp",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 0, 0, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 4, 0, 2, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 8, ("1,3") := 16, ("2,1") := 2, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 6, ("2,1") := 8, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 10, ("1,3") := 4, ("2,1") := 8, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 2, ("1,3") := 14, ("2,1") := 10, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hp",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 4, 0, 0, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 2, 0, 0, 1, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 12, ("1,3") := 14, ("2,1") := 2, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 4, ("2,1") := 12, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 2, ("1,3") := 16, ("2,1") := 6, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hp",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 0, 0, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 4, 0, 2, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 12, ("1,3") := 14, ("2,1") := 2, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 4, ("2,1") := 12, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 2, ("1,3") := 16, ("2,1") := 6, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 0, 0, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 4, 0, 2, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 32,
            ("1,3") := 50,
            ("2,1") := 16,
            ("2,2") := 40,
            ("3,1") := 50
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 32,
            ("1,3") := 32,
            ("2,1") := 32,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 28, ("1,3") := 28, ("2,1") := 32, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 16,
            ("1,3") := 50,
            ("2,1") := 28,
            ("2,2") := 40,
            ("3,1") := 50
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 2, 2, 2, 0, 2, 2, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 6, 4, 6, 2, 6, 4, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 2, 0, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 4, 4, 8, 2, 6, 4, 2 ] )
      )
    )
  ]
);
