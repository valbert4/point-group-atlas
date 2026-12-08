# 2Cinfv-1p (2C_infv1'): data/json/2Cinfv-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "Cphi",
      ("inverse") := rec( ("component") := "Cphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    ),
    rec(
      ("component") := "sv",
      ("inverse") := rec( ("component") := "sv", ("same") := true ),
      ("square") := rec( ("component") := "Cphi", ("turn") := [ 0, 1 ] )
    )
  ],
  ("class_space") := "double/2Cinfv#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E", "Eh" ],
    ("group") := "2C_infv1'",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A1" ),
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A2" ),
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
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "2n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ],
    ("rules") := [
      "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of volume I's section 9 for a vector family, the kets of volume II's section 26.1 for a spinor family of its section 29.2, or the two irreps of a pair), the kinds of the factors named after the product (a vector and a spinor factor, or two spinor factors); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
      "every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition",
      "the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)",
      "A_1 (x) E_n, a vector and a spinor factor: E_n |1> = e1 f1, |2> = e1 f2",
      "A_2 (x) E_n, a vector and a spinor factor: E_n |1> = i e1 f1, |2> = -i e1 f2",
      "E_m (x) E_n, a vector and a spinor factor, m > n: E_(m-n) |1> = e1 f2, |2> = -e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, a vector and a spinor factor, m < n: E_(n-m) |1> = e2 f1, |2> = e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, two spinor factors, m > n: E_(m-n) |1> = e1 f2, |2> = -e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, two spinor factors, m == n: A_1 |1> = (e1 f2 - e2 f1)/sqrt2; A_2 |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2n |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, two spinor factors, m < n: E_(n-m) |1> = e2 f1, |2> = -e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2"
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 2,
              ("harmonic") := rec( ("coefficient") := 2, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        ),
        ("sv") := rec( ("f") := "trig", ("terms") := [], ("var") := "psi" )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ),
      rec( ("component") := "sv" )
    ],
    ("rows") := [ [ "Eh" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("antidiag") := [ "1", "-1" ], ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Eh",
      ("index") := "n"
    )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A1", "A2", "E", "Eh" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eh", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eh", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "Eh", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eh", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "E", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E", ("index") := "2n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Cinfv#",
    ("abstract_type") := "Pin^-(2) o Z_4",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_i1'"
    ),
    ("cover_of") := "magnetic/Cinfv-1p#",
    ("gap_smallgroup_id") := "double/2Cinfv#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinfm1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_infh1'" ),
    ("symbol") := "2C_infv1'",
    ("symmetry_number") := "rotation/Cinfv#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 )
      ],
      ("ring") := "double/2Cinfv#/invariants/binary"
    ),
    ("molien") := "double/2Cinfv#/invariants/molien",
    ("two_vectors") := "magnetic/Cinfv-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Cinfv-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "Eh",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J < 2n", ("count") := 1 ),
            rec( ("condition") := "J >= 2n", ("count") := 2 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J < 2n", ("count") := 0 ),
            rec( ("condition") := "J >= 2n", ("count") := 1 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/2Cinfv-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Omega = 1/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "Eh",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 3/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "Eh",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 5/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "Eh",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 7/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "Eh",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "3", ("multiplicity") := 1 )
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
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 3, 4, 4, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 2, 2, 2 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 5, 6, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 3, 4, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 2, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 2, 1, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("spin_orbitals") := "double/2Cinfv#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      [ rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | 2C_infv1' = sum_{n=1/2..J} E_n   [independent of p]",
    ("twoJ_max") := 13,
    ("u") := [
      [ rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subgroup_classes") := rec(
    ("classes") := "magnetic/Cinfv-1p#/subgroup_classes",
    ("continuous") := [
      rec( ("preimage") := "double/2Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinf-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Cinfv#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfv-Cinf#", ("sections") := [] )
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
      rec( ("preimage") := "magnetic-double/2C12v-C6v#", ("sections") := [] )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Eh",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Eh", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eh", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2Cinfv#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/Cinfv-1p#/corepresentations",
  ("vector_products") := "magnetic/Cinfv-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 9, ("2,1") := 3, ("2,2") := 6, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 2, ("2,1") := 7, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 3, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 2, ("2,1") := 4, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 4, ("2,1") := 2, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 9, ("2,1") := 3, ("2,2") := 6, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 2, ("2,1") := 7, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 17, ("1,3") := 24, ("2,1") := 12, ("2,2") := 23, ("3,1") := 24 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 13, ("1,3") := 13, ("2,1") := 17, ("2,2") := 23, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 20, ("2,1") := 13, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 4, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 0, 2 ] )
      )
    )
  ]
);
