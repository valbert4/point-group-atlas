# 2Dinf-Cinf (2D_inf(C_inf)): data/json/2Dinf-Cinf.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "c2p",
      ("inverse") := rec( ("component") := "c2p", ("same") := true ),
      ("square") := rec( ("component") := "Cphi", ("turn") := [ 0, 1 ] )
    )
  ],
  ("class_space") := "double/2Cinf#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "2E", "1Eh", "2Eh" ],
    ("group") := "2D_inf(C_inf)",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eh", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eh", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2E", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2E", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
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
      "A (x) 1E_n, a vector and a spinor factor: 1E_n |1> = e1 f1",
      "A (x) 2E_n, a vector and a spinor factor: 2E_n |1> = e1 f1",
      "1E_m (x) 1E_n, a vector and a spinor factor: 1E_(m+n) |1> = e1 f1",
      "1E_m (x) 2E_n, a vector and a spinor factor, m > n: 1E_(m-n) |1> = e1 f1",
      "1E_m (x) 2E_n, a vector and a spinor factor, m < n: 2E_(n-m) |1> = e1 f1",
      "2E_m (x) 1E_n, a vector and a spinor factor, m > n: 2E_(m-n) |1> = e1 f1",
      "2E_m (x) 1E_n, a vector and a spinor factor, m < n: 1E_(n-m) |1> = e1 f1",
      "2E_m (x) 2E_n, a vector and a spinor factor: 2E_(m+n) |1> = e1 f1",
      "1E_m (x) 1E_n, two spinor factors: 1E_(m+n) |1> = e1 f1",
      "1E_m (x) 2E_n, two spinor factors, m > n: 1E_(m-n) |1> = e1 f1",
      "1E_m (x) 2E_n, two spinor factors, m == n: A |1> = e1 f1",
      "1E_m (x) 2E_n, two spinor factors, m < n: 2E_(n-m) |1> = e1 f1",
      "2E_m (x) 2E_n, two spinor factors: 2E_(m+n) |1> = e1 f1"
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 2, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := E(4)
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
              ("harmonic") := rec( ("coefficient") := 2, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := -1*E(4)
            )
          ],
          ("var") := "psi"
        )
      )
    ],
    ("classes") := [ rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 2, 1 ] ) ],
    ("rows") := [ [ "1Eh" ], [ "2Eh" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "1Eh",
      ("index") := "n",
      ("indicator") := rec(
        ("integral") := [
          rec(
            ("chi") := rec(
              ("f") := "trig",
              ("terms") := [
                rec(
                  ("cos") := 1,
                  ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
                  ("sin") := 0
                )
              ],
              ("var") := "psi"
            ),
            ("component") := "c2p",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "2Eh",
      ("index") := "n",
      ("indicator") := rec(
        ("integral") := [
          rec(
            ("chi") := rec(
              ("f") := "trig",
              ("terms") := [
                rec(
                  ("cos") := 1,
                  ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
                  ("sin") := 0
                )
              ],
              ("var") := "psi"
            ),
            ("component") := "c2p",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 1
      )
    )
  ],
  ("domain") := "continuous",
  ("frame") := "magnetic/Dinf-Cinf#/frame",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A", "1E", "2E", "1Eh", "2Eh" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1Eh", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2Eh", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Eh", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1Eh", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2Eh", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "2Eh", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "1Eh", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2Eh", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Dinf#",
    ("H") := "double/2Cinf#",
    ("abstract_type") := "rotation/Dinf#/group/abstract_type",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_i1'"
    ),
    ("cover_of") := "magnetic/Dinf-Cinf#",
    ("gap_smallgroup_id") := "double/2Dinf#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinf2'",
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_infh1'" ),
    ("subgroup") := "double/2Dinf#/subduction_subgroups/continuous/0",
    ("symbol") := "2D_inf(C_inf)",
    ("symmetry_number") := "rotation/Dinf#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 )
      ],
      ("ring") := "double/2Cinf#/invariants/binary"
    ),
    ("molien") := rec( ("families") := "double/2Cinf#/invariants/molien/families", ("levels") := [] ),
    ("two_vectors") := "magnetic/Dinf-Cinf#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Dinf-Cinf#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "1Eh",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "2Eh",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/2Dinf-Cinf.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Omega = 1/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1/2",
        ("kramers") := false,
        ("level") := "1Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 3/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3/2",
        ("kramers") := false,
        ("level") := "1Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 5/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "5/2",
        ("kramers") := false,
        ("level") := "1Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 7/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "7/2",
        ("kramers") := false,
        ("level") := "1Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = -1/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1/2",
        ("kramers") := false,
        ("level") := "2Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = -3/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3/2",
        ("kramers") := false,
        ("level") := "2Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = -5/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "5/2",
        ("kramers") := false,
        ("level") := "2Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "Omega = -7/2",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "7/2",
        ("kramers") := false,
        ("level") := "2Eh",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("index") := "1", ("irrep") := "E", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 2, 1, 3, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 3, 1, 3, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 3, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 4 ),
            rec( ("index") := "1", ("irrep") := "E", ("multiplicity") := 3 ),
            rec( ("index") := "2", ("irrep") := "E", ("multiplicity") := 2 ),
            rec( ("index") := "3", ("irrep") := "E", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 4, 3, 9, 6, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 4, 3, 9, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 0, 7, 5, 10, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 7, 5, 10, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 4, 3, 5, 3, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 4, 3, 5, 3, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 7, 5, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 7, 5, 3, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("level_operators") := [],
  ("representative") := rec( ("component") := "c2p", ("turn") := [ 0, 1 ] ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("signs") := [
    rec( ("component") := "Cphi", ("sign") := 1 ),
    rec( ("component") := "c2p", ("sign") := -1 )
  ],
  ("spin_orbitals") := "double/2Dinf#/spin_orbitals",
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n - 1/2 even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n - 1/2 odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1Eh",
          ("index") := "n"
        ),
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n - 1/2 even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n - 1/2 odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "2Eh",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "Eh",
      ("terms") := [
        rec( ("corepresentation") := "1Eh", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := "n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 20,
      ("blocks") := [
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "7/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "7/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2Eh",
          ("dim") := 1,
          ("from") := rec( ("index") := "7/2", ("irrep") := "Eh", ("kappa") := 1 ),
          ("index") := "7/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        )
      ],
      ("twoJ_max") := 7,
      ("twoJ_min") := 1,
      ("vector_count") := 20
    ),
    ("from") := "double/2Dinf#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 13/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | 2D_inf(C_inf) = sum_{n=1/2..J} (1E_n + 2E_n)   [independent of p]",
    ("twoJ_max") := 13,
    ("u") := [
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 13/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subgroup_classes") := rec(
    ("classes") := "magnetic/Dinf-Cinf#/subgroup_classes",
    ("continuous") := [ rec( ("preimage") := "double/2Cinf#", ("sections") := [] ) ],
    ("finite") := [
      rec( ("preimage") := "double/2C1#", ("sections") := [ "double/C1#" ] ),
      rec( ("preimage") := "double/2C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2C3#", ("sections") := [ "double/C3#" ] ),
      rec( ("preimage") := "double/2C4#", ("sections") := [] ),
      rec( ("preimage") := "double/2C5#", ("sections") := [ "double/C5#" ] ),
      rec( ("preimage") := "double/2C6#", ("sections") := [] ),
      rec( ("preimage") := "double/2C7#", ("sections") := [ "double/C7#" ] ),
      rec( ("preimage") := "double/2C8#", ("sections") := [] ),
      rec( ("preimage") := "double/2C9#", ("sections") := [ "double/C9#" ] ),
      rec( ("preimage") := "double/2C10#", ("sections") := [] ),
      rec( ("preimage") := "double/2C11#", ("sections") := [ "double/C11#" ] ),
      rec( ("preimage") := "double/2C12#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D1-C1#",
        ("sections") := [ "magnetic-double/D1-C1#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D2-C2#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D3-C3#",
        ("sections") := [ "magnetic-double/D3-C3#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D4-C4#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D5-C5#",
        ("sections") := [ "magnetic-double/D5-C5#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D6-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D7-C7#",
        ("sections") := [ "magnetic-double/D7-C7#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D8-C8#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D9-C9#",
        ("sections") := [ "magnetic-double/D9-C9#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D10-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D11-C11#",
        ("sections") := [ "magnetic-double/D11-C11#" ]
      ),
      rec( ("preimage") := "magnetic-double/2D12-C12#", ("sections") := [] )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1Eh",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Eh", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E", ("index") := "2n", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2Eh",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "2Eh", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E", ("index") := "2n", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2Cinf#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/Dinf-Cinf#/corepresentations",
  ("vector_products") := "magnetic/Dinf-Cinf#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "2Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "2Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "2Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "2Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 10, ("1,3") := 9, ("2,1") := 6, ("2,2") := 18, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 10, ("1,3") := 13, ("2,1") := 10, ("2,2") := 18, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 10, ("1,3") := 13, ("2,1") := 10, ("2,2") := 18, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 6, ("1,3") := 9, ("2,1") := 10, ("2,2") := 18, ("3,1") := 9 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 29,
            ("1,3") := 33,
            ("2,1") := 21,
            ("2,2") := 54,
            ("3,1") := 33
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 29,
            ("1,3") := 41,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 41
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 29,
            ("1,3") := 41,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 41
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 21,
            ("1,3") := 33,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 33
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 3, 5, 3, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 3, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 4, 3, 5, 3, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 4, 3, 2, 1 ] )
      )
    )
  ]
);
