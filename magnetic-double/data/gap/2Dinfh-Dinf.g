# 2Dinfh-Dinf (2D_infh(D_inf)): data/json/2Dinfh-Dinf.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "iCphi",
      ("inverse") := rec( ("component") := "iCphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    ),
    rec(
      ("component") := "sv",
      ("inverse") := rec( ("component") := "sv", ("same") := true ),
      ("square") := rec( ("component") := "Cphi", ("turn") := [ 0, 1 ] )
    )
  ],
  ("class_space") := "double/2Dinf#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E", "Eh" ],
    ("group") := "2D_infh(D_inf)",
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
        ("condition") := "m > n, m even",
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
        ("condition") := "m < n, m even",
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
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m > n, m odd",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m < n, m odd",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eh", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m > n, m+n even",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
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
        ("condition") := "m < n, m+n even",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] )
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
        ("condition") := "m > n, m+n odd",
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
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ) ] )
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
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eh", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eh", ("index") := "n" ),
        ("condition") := "m < n, m+n odd",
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
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ) ] )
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
      "E_m (x) E_n, a vector and a spinor factor, m > n, m even: E_(m-n) |1> = e1 f2, |2> = -e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, a vector and a spinor factor, m < n, m even: E_(n-m) |1> = e2 f1, |2> = e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, a vector and a spinor factor, m > n, m odd: E_(m-n) |1> = i e1 f2, |2> = i e2 f1; E_(m+n) |1> = i e1 f1, |2> = -i e2 f2",
      "E_m (x) E_n, a vector and a spinor factor, m < n, m odd: E_(n-m) |1> = i e2 f1, |2> = -i e1 f2; E_(m+n) |1> = i e1 f1, |2> = -i e2 f2",
      "E_m (x) E_n, two spinor factors, m > n, m+n even: E_(m-n) |1> = i e1 f2, |2> = i e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, two spinor factors, m < n, m+n even: E_(n-m) |1> = i e2 f1, |2> = i e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, two spinor factors, m > n, m+n odd: E_(m-n) |1> = e1 f2, |2> = -e2 f1; E_(m+n) |1> = i e1 f1, |2> = -i e2 f2",
      "E_m (x) E_n, two spinor factors, m == n: A_1 |1> = (e1 f2 - e2 f1)/sqrt2; A_2 |1> = (i e1 f2 + i e2 f1)/sqrt2; E_2n |1> = i e1 f1, |2> = -i e2 f2",
      "E_m (x) E_n, two spinor factors, m < n, m+n odd: E_(n-m) |1> = e2 f1, |2> = -e1 f2; E_(m+n) |1> = i e1 f1, |2> = -i e2 f2"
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
        ("c2p") := rec( ("f") := "trig", ("terms") := [], ("var") := "psi" )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ),
      rec( ("component") := "c2p" )
    ],
    ("rows") := [ [ "Eh" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("antidiag") := [ "1", "-1" ], ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Eh",
      ("index") := "n",
      ("indicator") := rec(
        ("integral") := [
          rec(
            ("chi") := rec(
              ("f") := "trig",
              ("terms") := [
                rec(
                  ("cos") := -2,
                  ("harmonic") := rec( ("coefficient") := 4, ("constant") := 0, ("index_symbol") := "n" ),
                  ("sin") := 0
                )
              ],
              ("var") := "psi"
            ),
            ("component") := "iCphi",
            ("mass") := [ 1, 2 ]
          ),
          rec(
            ("chi") := rec(
              ("f") := "trig",
              ("terms") := [
                rec(
                  ("cos") := 2,
                  ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
                  ("sin") := 0
                )
              ],
              ("var") := "psi"
            ),
            ("component") := "sv",
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    )
  ],
  ("domain") := "continuous",
  ("frame") := "magnetic/Dinfh-Dinf#/frame",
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
    ("G") := "double/2Dinfh#",
    ("H") := "double/2Dinf#",
    ("abstract_type") := "Pin^-(2) o Z_4",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_i1'"
    ),
    ("cover_of") := "magnetic/Dinfh-Dinf#",
    ("gap_smallgroup_id") := "double/2Dinfh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinf/m'm'",
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_infh1'" ),
    ("subgroup") := "double/2Dinfh#/subduction_subgroups/continuous/3",
    ("symbol") := "2D_infh(D_inf)",
    ("symmetry_number") := "rotation/Dinfh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 )
      ],
      ("ring") := "double/2Dinf#/invariants/binary"
    ),
    ("molien") := rec( ("families") := "double/2Dinf#/invariants/molien/families", ("levels") := [] ),
    ("two_vectors") := "magnetic/Dinfh-Dinf#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Dinfh-Dinf#/invariants/vector_pairs"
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
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 2 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 0 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 2 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 0 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/2Dinfh-Dinf.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Omega = 1/2",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "Eh",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("index") := "1", ("irrep") := "Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 1 ] )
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
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("index") := "3", ("irrep") := "Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 1 ] )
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
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("index") := "5", ("irrep") := "Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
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
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("index") := "7", ("irrep") := "Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("index") := "1", ("irrep") := "Eu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 2 ),
            rec( ("index") := "1", ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("index") := "2", ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 2 ),
            rec( ("index") := "1", ("irrep") := "Eu", ("multiplicity") := 2 ),
            rec( ("index") := "2", ("irrep") := "Eu", ("multiplicity") := 1 ),
            rec( ("index") := "3", ("irrep") := "Eu", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 2, 4, 4, 6, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 3, 2, 4 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 4, 6, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 3, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 4, 2, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 3, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 4, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 3, 1, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "Eh",
      ("index") := "n",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
        rec( ("index") := "2n", ("irrep") := "Eu", ("multiplicity") := 1 )
      ]
    )
  ],
  ("representative") := rec( ("component") := "iCphi", ("turn") := [ 0, 1 ] ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("signs") := [
    rec( ("component") := "Cphi", ("sign") := 1 ),
    rec( ("component") := "c2p", ("sign") := 1 ),
    rec( ("component") := "iCphi", ("sign") := -1 ),
    rec( ("component") := "sv", ("sign") := -1 )
  ],
  ("spin_orbitals") := "double/2Dinfh#/spin_orbitals",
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
          ("corepresentation") := "Eh",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "Ehg",
      ("terms") := [ rec( ("corepresentation") := "Eh", ("index") := "n", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [
                rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
                rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
              ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "Eh",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "Ehu",
      ("terms") := [ rec( ("corepresentation") := "Eh", ("index") := "n", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 10,
      ("blocks") := [
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "1/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "1/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "3/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "3/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "5/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "5/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "Eh",
          ("dim") := 2,
          ("from") := rec( ("index") := "7/2", ("irrep") := "Ehg", ("kappa") := 1 ),
          ("index") := "7/2",
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 7,
      ("twoJ_min") := 1,
      ("vector_count") := 20
    ),
    ("from") := "double/2Dinfh#/subduction_basis",
    ("status") := "split"
  ),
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
    ("rule") := "D^(J,p) | 2D_infh(D_inf) = sum_{n=1/2..J} E_n   [independent of p]",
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
    ("classes") := "magnetic/Dinfh-Dinf#/subgroup_classes",
    ("continuous") := [
      rec( ("preimage") := "double/2Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfh-Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfv-Cinf#", ("sections") := [] ),
      rec( ("preimage") := "double/2Dinf#", ("sections") := [] )
    ],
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
      rec( ("preimage") := "magnetic-double/2C12h-C12#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C1v-C1#",
        ("sections") := [ "magnetic-double/C1v-C1#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C2v-C2#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C3v-C3#",
        ("sections") := [ "magnetic-double/C3v-C3#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C4v-C4#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C5v-C5#",
        ("sections") := [ "magnetic-double/C5v-C5#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C6v-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C7v-C7#",
        ("sections") := [ "magnetic-double/C7v-C7#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C8v-C8#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C9v-C9#",
        ("sections") := [ "magnetic-double/C9v-C9#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C10v-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C11v-C11#",
        ("sections") := [ "magnetic-double/C11v-C11#" ]
      ),
      rec( ("preimage") := "magnetic-double/2C12v-C12#", ("sections") := [] ),
      rec( ("preimage") := "double/2D1#", ("sections") := [] ),
      rec( ("preimage") := "double/2D2#", ("sections") := [] ),
      rec( ("preimage") := "double/2D3#", ("sections") := [] ),
      rec( ("preimage") := "double/2D4#", ("sections") := [] ),
      rec( ("preimage") := "double/2D5#", ("sections") := [] ),
      rec( ("preimage") := "double/2D6#", ("sections") := [] ),
      rec( ("preimage") := "double/2D7#", ("sections") := [] ),
      rec( ("preimage") := "double/2D8#", ("sections") := [] ),
      rec( ("preimage") := "double/2D9#", ("sections") := [] ),
      rec( ("preimage") := "double/2D10#", ("sections") := [] ),
      rec( ("preimage") := "double/2D11#", ("sections") := [] ),
      rec( ("preimage") := "double/2D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D1h-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2h-D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3h-D3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4h-D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5h-D5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6h-D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7h-D7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8h-D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9h-D9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10h-D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11h-D11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12h-D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D1d-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2d-D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3d-D3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4d-D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5d-D5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6d-D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7d-D7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8d-D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9d-D9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10d-D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11d-D11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12d-D12#", ("sections") := [] )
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
  ("unitary_irreps") := "double/2Dinf#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/Dinfh-Dinf#/corepresentations",
  ("vector_products") := "magnetic/Dinfh-Dinf#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "Eh",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 20, ("2,1") := 17, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 20, ("2,1") := 8, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 4, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 4, 2, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2, 1 ] )
      )
    )
  ]
);
