# 2D1d-C2 (2D_1d(C_2)): data/json/2D1d-C2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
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
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sd",
      ("element_order") := 2,
      ("inverse_class") := "sd",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bsd",
      ("element_order") := 2,
      ("inverse_class") := "bsd",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B", "1E1h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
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
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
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
            ("c") := "A",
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
            ("c") := "B",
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
            ("c") := "B",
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
    ("classes") := [ [ "E" ], [ "bE" ], [ "C2", "bC2" ] ],
    ("rows") := [ [ "1E1h", "2E1h" ] ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1h", ("partner") := "2E1h" )
  ],
  ("frame") := "magnetic/D1d-C2#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B", "1E1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "B", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D1d#",
    ("H") := "double/2C2#",
    ("abstract_type") := "double/2D1d#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/D1d-C2#",
    ("gap_smallgroup_id") := "double/2D1d#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^d2/m'",
    ("magnetic_type") := "III",
    ("node") := "n04",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2D_1d(C_2)",
    ("symmetry_number") := "rotation/D1d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := 1, ("generator") := 3 ) ],
          ("degree") := 4
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ -1, 1 ] )
          ],
          ("degree") := 4,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 8,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C2#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("generator") := 1 ), rec( ("e") := 1, ("generator") := 2 ) ],
              ("degree") := 2
            ),
            rec(
              ("components") := [
                rec( ("generator") := 1, ("q") := [ 1, 1 ] ),
                rec( ("generator") := 2, ("q") := [ -1, 1 ] )
              ],
              ("degree") := 2,
              ("factor") := E(4)
            )
          ],
          ("irrep") := "B",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1h",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/1",
          ("partner") := "2E1h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1h",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/2",
          ("partner") := "1E1h"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2C2#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C2#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1E1h", "2E1h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/D1d-C2#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D1d-C2#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D1d-C2.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "1E1h", "2E1h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bu", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 5, 3, 11, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 7, 3, 13 ] ),
          ("magnetic") := rec( ("count") := [ 1, 5, 3, 11, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 7, 3, 13 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 5, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 5, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bu", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 5, 3, 11, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 7, 3, 13 ] ),
          ("magnetic") := rec( ("count") := [ 1, 5, 3, 11, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 7, 3, 13 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 5, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 5, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 4 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 2 ),
            rec( ("irrep") := "Au", ("multiplicity") := 4 ),
            rec( ("irrep") := "Bu", ("multiplicity") := 6 )
          ]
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
          ("electric") := rec( ("count") := [ 4, 16, 16, 36, 28 ] ),
          ("electric-toroidal") := rec( ("count") := [ 4, 8, 24, 20, 44 ] ),
          ("magnetic") := rec( ("count") := [ 4, 16, 16, 36, 28 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 4, 8, 24, 20, 44 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 16, 8, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 8, 16, 4 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 16, 8, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 8, 16, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1h",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Au", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bu", ("multiplicity") := 2 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 3, 2 ] ),
  ("representative") := 4,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "bC2", ("elements") := [ 3 ], ("sign") := 1 ),
    rec( ("class") := "i", ("elements") := [ 4 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 5 ], ("sign") := -1 ),
    rec( ("class") := "sd", ("elements") := [ 6 ], ("sign") := -1 ),
    rec( ("class") := "bsd", ("elements") := [ 7 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D1d#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "s", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "s", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Ag"
          )
        ],
        ("shell") := "s"
      ),
      rec(
        ("functions") := [ "p_x", "p_y", "p_z" ],
        ("l") := 1,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_x", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_x", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Au"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Bu"
          )
        ],
        ("shell") := "p"
      ),
      rec(
        ("functions") := [ "d_z2", "d_x2-y2", "d_xy", "d_yz", "d_zx" ],
        ("l") := 2,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "d_z2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
                ("kappa") := 3,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "d_yz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Ag"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Bg"
          )
        ],
        ("shell") := "d"
      ),
      rec(
        ("functions") := [ "f_z3", "f_xz2", "f_yz2", "f_z(x2-y2)", "f_xyz", "f_x(x2-3y2)", "f_y(3x2-y2)" ],
        ("l") := 3,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_xz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_xz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 3 ),
                ("kappa") := 3,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Au"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_z3", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 3 ),
                ("kappa") := 3,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 4 ),
                ("kappa") := 4,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Bu"
          )
        ],
        ("shell") := "f"
      )
    ]
  ),
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1hg",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1hu",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := -1, ("twoM") := -13 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := 1, ("twoM") := -13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := 1, ("twoM") := -13 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := -1, ("twoM") := -13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := -1, ("twoM") := -13 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := 1, ("twoM") := -13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := -1, ("twoM") := -17 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := 1, ("twoM") := -17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := 1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := 1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := 1, ("twoM") := -13 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := -1, ("twoM") := -13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := 1, ("twoM") := -17 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := -1, ("twoM") := -17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 19 ), rec( ("e") := 1, ("twoM") := -19 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 19 ), rec( ("e") := 1, ("twoM") := -19 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := -1, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 1 ), rec( ("e") := 1, ("twoM") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 7 ), rec( ("e") := -1, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 11 ), rec( ("e") := -1, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := -1, ("twoM") := -13 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 13 ), rec( ("e") := 1, ("twoM") := -13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := -1, ("twoM") := -17 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 17 ), rec( ("e") := 1, ("twoM") := -17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 19 ), rec( ("e") := -1, ("twoM") := -19 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 19 ), rec( ("e") := -1, ("twoM") := -19 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 11 ),
          ("kappa") := 11,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 21 ), rec( ("e") := -1, ("twoM") := -21 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 21 ), rec( ("e") := 1, ("twoM") := -21 ) ],
              ("mu") := 2
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D1d#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1 ),
      rec( ("1E1h") := 2 ),
      rec( ("1E1h") := 3 ),
      rec( ("1E1h") := 4 ),
      rec( ("1E1h") := 5 ),
      rec( ("1E1h") := 6 ),
      rec( ("1E1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1 ),
      rec( ("1E1h") := 2 ),
      rec( ("1E1h") := 3 ),
      rec( ("1E1h") := 4 ),
      rec( ("1E1h") := 5 ),
      rec( ("1E1h") := 6 ),
      rec( ("1E1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D1d-C2#/subgroup_lattice",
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
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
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
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C2#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D1d-C2#/corepresentations",
  ("vector_products") := "magnetic/D1d-C2#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 28, ("1,3") := 16, ("2,1") := 28, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 28, ("1,3") := 16, ("2,1") := 28, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 13, ("1,2") := 8, ("1,3") := 44, ("2,1") := 28, ("2,2") := 20, ("3,1") := 44 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 13, ("1,2") := 28, ("1,3") := 44, ("2,1") := 8, ("2,2") := 20, ("3,1") := 44 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 28, ("1,3") := 16, ("2,1") := 28, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 28, ("1,3") := 16, ("2,1") := 28, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 13, ("1,2") := 8, ("1,3") := 44, ("2,1") := 28, ("2,2") := 20, ("3,1") := 44 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 13, ("1,2") := 28, ("1,3") := 44, ("2,1") := 8, ("2,2") := 20, ("3,1") := 44 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 5, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 28,
            ("1,2") := 92,
            ("1,3") := 92,
            ("2,1") := 92,
            ("2,2") := 112,
            ("3,1") := 92
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 28,
            ("1,2") := 92,
            ("1,3") := 92,
            ("2,1") := 92,
            ("2,2") := 112,
            ("3,1") := 92
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 44,
            ("1,2") := 52,
            ("1,3") := 148,
            ("2,1") := 92,
            ("2,2") := 112,
            ("3,1") := 148
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 44,
            ("1,2") := 92,
            ("1,3") := 148,
            ("2,1") := 52,
            ("2,2") := 112,
            ("3,1") := 148
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 4, 4 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 4, 16, 8, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 4, 16, 8, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 4, 4, 4 ] )
      )
    )
  ]
);
