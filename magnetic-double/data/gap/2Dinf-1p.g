# 2Dinf-1p (2D_inf1'): data/json/2Dinf-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "Cphi",
      ("inverse") := rec( ("component") := "Cphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    ),
    rec(
      ("component") := "c2p",
      ("inverse") := rec( ("component") := "c2p", ("same") := true ),
      ("square") := rec( ("component") := "Cphi", ("turn") := [ 0, 1 ] )
    )
  ],
  ("class_space") := "double/2Dinf#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E", "Eh" ],
    ("group") := "2D_inf1'",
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
    ("G") := "double/2Dinf#",
    ("abstract_type") := "Pin^-(2) o Z_4",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2C_i1'"
    ),
    ("cover_of") := "magnetic/Dinf-1p#",
    ("gap_smallgroup_id") := "double/2Dinf#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinf21'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_infh1'" ),
    ("symbol") := "2D_inf1'"
  ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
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
    ("rule") := "D^(J,p) | 2D_inf1' = sum_{n=1/2..J} E_n   [independent of p]",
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
    ("classes") := "magnetic/Dinf-1p#/subgroup_classes",
    ("continuous") := [
      rec( ("preimage") := "double/2Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinf-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Dinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Dinf-Cinf#", ("sections") := [] )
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
      rec( ("preimage") := "double/2D1#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D1-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D1-C1#",
        ("sections") := [ "magnetic-double/D1-C1#" ]
      ),
      rec( ("preimage") := "double/2D2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D2-C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2D3#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D3-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D3-C3#",
        ("sections") := [ "magnetic-double/D3-C3#" ]
      ),
      rec( ("preimage") := "double/2D4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D4-D2#", ("sections") := [] ),
      rec( ("preimage") := "double/2D5#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D5-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D5-C5#",
        ("sections") := [ "magnetic-double/D5-C5#" ]
      ),
      rec( ("preimage") := "double/2D6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D6-D3#", ("sections") := [] ),
      rec( ("preimage") := "double/2D7#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D7-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D7-C7#",
        ("sections") := [ "magnetic-double/D7-C7#" ]
      ),
      rec( ("preimage") := "double/2D8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D8-D4#", ("sections") := [] ),
      rec( ("preimage") := "double/2D9#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D9-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D9-C9#",
        ("sections") := [ "magnetic-double/D9-C9#" ]
      ),
      rec( ("preimage") := "double/2D10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D10-D5#", ("sections") := [] ),
      rec( ("preimage") := "double/2D11#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D11-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2D11-C11#",
        ("sections") := [ "magnetic-double/D11-C11#" ]
      ),
      rec( ("preimage") := "double/2D12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2D12-D6#", ("sections") := [] )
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
  ("vector_corepresentations") := "magnetic/Dinf-1p#/corepresentations",
  ("vector_products") := "magnetic/Dinf-1p#/fusion"
);
