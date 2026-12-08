# 2Cinfh-Cinf (2C_infh(C_inf)): data/json/2Cinfh-Cinf.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "iCphi",
      ("inverse") := rec( ("component") := "iCphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    )
  ],
  ("class_space") := "double/2Cinf#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "1Eh" ],
    ("group") := "2C_infh(C_inf)",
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
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eh", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A" ),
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
            ("c") := rec( ("corepresentation") := "A" ),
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
            ("c") := rec( ("corepresentation") := "1E", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "m+n" ),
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
      "every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in 2H and (U1 (x) U2) C = C* U for the representative, U = N in case (a) and ((0, D(a^2)), (1, 0)) on the two irreps of a pair in case (c), D(a^2) = -1 on a spinor pair and +1 on a vector pair; its rows and coefficients are the same at every index pair of its condition",
      "the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)",
      "A (x) 1E_n 2E_n, a vector and a spinor factor: 1E_n 2E_n |1> = e1 f1, |2> = e1 f2",
      "1E_m 2E_m (x) 1E_n 2E_n, a vector and a spinor factor, m > n: 1E_(m-n) 2E_(m-n) |1> = e1 f2, |2> = -e2 f1; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "1E_m 2E_m (x) 1E_n 2E_n, a vector and a spinor factor, m < n: 1E_(n-m) 2E_(n-m) |1> = e2 f1, |2> = e1 f2; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m > n: 1E_(m-n) 2E_(m-n) |1> = e1 f2, |2> = -e2 f1; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m == n: A (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2n 2E_2n |1> = e1 f1, |2> = e2 f2",
      "1E_m 2E_m (x) 1E_n 2E_n, two spinor factors, m < n: 1E_(n-m) 2E_(n-m) |1> = e2 f1, |2> = -e1 f2; 1E_(m+n) 2E_(m+n) |1> = e1 f1, |2> = e2 f2"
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
        )
      )
    ],
    ("classes") := [ rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ) ],
    ("rows") := [ [ "1Eh", "2Eh" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("case") := "c",
      ("family") := "1Eh",
      ("index") := "n",
      ("indicator") := rec(
        ("integral") := [
          rec(
            ("chi") := rec(
              ("f") := "trig",
              ("terms") := [
                rec(
                  ("cos") := -1,
                  ("harmonic") := rec( ("coefficient") := 4, ("constant") := 0, ("index_symbol") := "n" ),
                  ("sin") := -1*E(4)
                )
              ],
              ("var") := "psi"
            ),
            ("component") := "iCphi",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 0
      ),
      ("partner") := "2Eh"
    )
  ],
  ("domain") := "continuous",
  ("frame") := "magnetic/Cinfh-Cinf#/frame",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A", "1E", "1Eh" ],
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
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Eh", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eh", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eh", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E", ("index") := "2n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Cinfh#",
    ("H") := "double/2Cinf#",
    ("abstract_type") := "double/2Cinfh#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/Cinfh-Cinf#",
    ("gap_smallgroup_id") := "double/2Cinfh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinf/m'",
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_infh1'" ),
    ("subgroup") := "double/2Cinfh#/subduction_subgroups/continuous/0",
    ("symbol") := "2C_infh(C_inf)",
    ("symmetry_number") := "rotation/Cinfh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 )
      ],
      ("ring") := "double/2Cinf#/invariants/binary"
    ),
    ("molien") := rec(
      ("families") := "double/2Cinf#/invariants/molien/families",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1Eh",
          ("hilbert_series") := "double/2Cinf#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1Eh", "2Eh" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/Cinfh-Cinf#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Cinfh-Cinf#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "c",
        ("family") := "1Eh",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 3 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 3 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 3 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 3 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/2Cinfh-Cinf.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Omega = 1/2",
        ("blocks") := [ "1Eh", "2Eh" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "1Eh",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("index") := "1", ("irrep") := "1Eu", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 3/2",
        ("blocks") := [ "1Eh", "2Eh" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "1Eh",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("index") := "3", ("irrep") := "1Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 5/2",
        ("blocks") := [ "1Eh", "2Eh" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "1Eh",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("index") := "5", ("irrep") := "1Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega = 7/2",
        ("blocks") := [ "1Eh", "2Eh" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "1Eh",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("index") := "7", ("irrep") := "1Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 2 ] )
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
            rec( ("index") := "1", ("irrep") := "1Eu", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 2 ),
            rec( ("index") := "1", ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("index") := "2", ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 2 ),
            rec( ("index") := "1", ("irrep") := "1Eu", ("multiplicity") := 2 ),
            rec( ("index") := "2", ("irrep") := "1Eu", ("multiplicity") := 1 ),
            rec( ("index") := "3", ("irrep") := "1Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 6, 6, 10, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 4, 8, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 2, 6, 6, 10, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 4, 8, 6, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 6, 4, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 4, 6, 2, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 6, 4, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 4, 6, 2, 2 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1Eh",
      ("index") := "n",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Au", ("multiplicity") := 1 ),
        rec( ("index") := "2n", ("irrep") := "1Eu", ("multiplicity") := 1 )
      ]
    )
  ],
  ("representative") := rec( ("component") := "iCphi", ("turn") := [ 0, 1 ] ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("signs") := [
    rec( ("component") := "Cphi", ("sign") := 1 ),
    rec( ("component") := "iCphi", ("sign") := -1 )
  ],
  ("spin_orbitals") := "double/2Cinfh#/spin_orbitals",
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [
                rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
                rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
              ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1Eh",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "1Ehg",
      ("terms") := [ rec( ("corepresentation") := "1Eh", ("index") := "n", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [
                rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
                rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2 ) ] )
              ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1Eh",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "1Ehu",
      ("terms") := [ rec( ("corepresentation") := "1Eh", ("index") := "n", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 10,
      ("blocks") := [
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "5/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "5/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "7/2", ("irrep") := "1Ehg", ("kappa") := 1 ),
          ("index") := "7/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 7,
      ("twoJ_min") := 1,
      ("vector_count") := 20
    ),
    ("from") := "double/2Cinfh#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      [ rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | 2C_infh(C_inf) = sum_{n=1/2..J} 1E_n 2E_n   [independent of p]",
    ("twoJ_max") := 13,
    ("u") := [
      [ rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Eh", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subgroup_classes") := rec(
    ("classes") := "magnetic/Cinfh-Cinf#/subgroup_classes",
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
      rec( ("preimage") := "magnetic-double/2S2-C1#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S4-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S6-C3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S8-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S10-C5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S12-C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S14-C7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S16-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S18-C9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S20-C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S22-C11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S24-C12#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C1h-C1#",
        ("sections") := [ "magnetic-double/C1h-C1#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C2h-C2#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C3h-C3#",
        ("sections") := [ "magnetic-double/C3h-C3#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C4h-C4#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C5h-C5#",
        ("sections") := [ "magnetic-double/C5h-C5#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C6h-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C7h-C7#",
        ("sections") := [ "magnetic-double/C7h-C7#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C8h-C8#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C9h-C9#",
        ("sections") := [ "magnetic-double/C9h-C9#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C10h-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C11h-C11#",
        ("sections") := [ "magnetic-double/C11h-C11#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C12h-C12#", ("sections") := [] )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1Eh",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Eh", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eh", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2Cinf#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/Cinfh-Cinf#/corepresentations",
  ("vector_products") := "magnetic/Cinfh-Cinf#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 10, ("2,1") := 6, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 10, ("2,1") := 4, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "1Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 30,
            ("1,3") := 30,
            ("2,1") := 30,
            ("2,2") := 38,
            ("3,1") := 30
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 30,
            ("1,3") := 30,
            ("2,1") := 30,
            ("2,2") := 38,
            ("3,1") := 30
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 20,
            ("1,3") := 44,
            ("2,1") := 30,
            ("2,2") := 38,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 30,
            ("1,3") := 44,
            ("2,1") := 20,
            ("2,2") := 38,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 2, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 6, 4, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 6, 4, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 2, 2 ] )
      )
    )
  ]
);
