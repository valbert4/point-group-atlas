# 2D2-C2 (2D_2(C_2)): data/json/2D2-C2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "C2p",
      ("element_order") := 2,
      ("inverse_class") := "C2p",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "C2pp",
      ("element_order") := 2,
      ("inverse_class") := "C2pp",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B", "1E1h", "2E1h" ],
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
        ("a") := "A",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C2#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 1, -1, E(4), -1*E(4) ], [ 1, -1, -1*E(4), E(4) ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C2" ], [ "bC2" ] ],
    ("rows") := [ [ "1E1h" ], [ "2E1h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1h"
    )
  ],
  ("frame") := "magnetic/D2-C2#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B", "1E1h", "2E1h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D2#",
    ("H") := "double/2C2#",
    ("abstract_type") := "Dih(8)",
    ("centralizer") := rec( ("normalizer_index") := 8, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D2-C2#",
    ("gap_smallgroup_id") := [ 8, 3 ],
    ("hermann_mauguin") := "^d2'2'2",
    ("magnetic_type") := "III",
    ("node") := "n02",
    ("normalizer") := rec( ("index") := 8, ("symbol") := "2D_4h1'" ),
    ("symbol") := "2D_2(C_2)",
    ("symmetry_number") := "rotation/D2#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 8,
        ("terms") := [
          rec( ("exponents") := [ 0, 1, 1 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 1 )
        ]
      ),
      ("ring") := "double/2C2#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 2 )
          ],
          ("irrep") := "B",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ], ("degree") := 3 )
          ],
          ("irrep") := "1E1h",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 3
            )
          ],
          ("irrep") := "2E1h",
          ("module") := "double/2C2#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2C2#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D2-C2#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D2-C2#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D2-C2.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E1h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E1h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "B3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 4,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 2, 6, 6, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 2, 6, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 4, 8, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 4, 4, 8, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 4 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 6 ),
            rec( ("irrep") := "B1", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2", ("multiplicity") := 4 ),
            rec( ("irrep") := "B3", ("multiplicity") := 4 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 14,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 6, 10, 22, 26, 38 ] ),
          ("electric-toroidal") := rec( ("count") := [ 6, 10, 22, 26, 38 ] ),
          ("magnetic") := rec( ("count") := [ 2, 14, 18, 30, 34 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 14, 18, 30, 34 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 6, 4, 6 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 6, 4, 6 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 12, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 12, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3 ] ),
  ("representative") := 4,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 2, 3 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 4, 5 ], ("sign") := -1 ),
    rec( ("class") := "C2pp", ("elements") := [ 6, 7 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D2#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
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
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_y", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "p_y", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_x", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B3"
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
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_xy", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_xy", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_zx", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_zx", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_yz", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B3"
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
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_xyz", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_yz2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_yz2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_xz2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "B3"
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
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E1h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1h",
      ("terms") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 132,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 11 ),
          ("kappa") := 11,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 21 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 8 ),
          ("kappa") := 8,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 9 ),
          ("kappa") := 9,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 10 ),
          ("kappa") := 10,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 11 ),
          ("kappa") := 11,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -21 ) ], ("mu") := 1 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D2#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1, ("2E1h") := 1 ),
      rec( ("1E1h") := 2, ("2E1h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3 ),
      rec( ("1E1h") := 4, ("2E1h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5 ),
      rec( ("1E1h") := 6, ("2E1h") := 6 ),
      rec( ("1E1h") := 7, ("2E1h") := 7 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1, ("2E1h") := 1 ),
      rec( ("1E1h") := 2, ("2E1h") := 2 ),
      rec( ("1E1h") := 3, ("2E1h") := 3 ),
      rec( ("1E1h") := 4, ("2E1h") := 4 ),
      rec( ("1E1h") := 5, ("2E1h") := 5 ),
      rec( ("1E1h") := 6, ("2E1h") := 6 ),
      rec( ("1E1h") := 7, ("2E1h") := 7 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D2-C2#/subgroup_lattice",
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
        ("centralizer") := "n05",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n06",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n04",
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
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n07",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C2#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D2-C2#/corepresentations",
  ("vector_products") := "magnetic/D2-C2#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 20, ("1,3") := 28, ("2,1") := 16, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 20,
            ("1,3") := 32,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 20,
            ("1,3") := 32,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 16, ("1,3") := 28, ("2,1") := 20, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 34,
            ("1,2") := 76,
            ("1,3") := 116,
            ("2,1") := 68,
            ("2,2") := 152,
            ("3,1") := 116
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 38,
            ("1,2") := 76,
            ("1,3") := 124,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 124
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 38,
            ("1,2") := 76,
            ("1,3") := 124,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 124
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 34,
            ("1,2") := 68,
            ("1,3") := 116,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 116
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 6, 4, 6 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 6, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 6, 4, 6 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 6, 2 ] )
      )
    )
  ]
);
