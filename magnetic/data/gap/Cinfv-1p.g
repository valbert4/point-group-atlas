# Cinfv-1p (C_infv1'): data/json/Cinfv-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("class_space") := "rotation/Cinfv#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E" ],
    ("group") := "C_infv1'",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "A1" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "A2" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A2" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "n" ),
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
        ("b") := rec( ("corepresentation") := "A2" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "n" ),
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
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] )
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
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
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
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "E", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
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
      "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
      "every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition",
      "the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)",
      "A_1 (x) A_1: A_1 |1> = e1 f1",
      "A_1 (x) A_2: A_2 |1> = e1 f1",
      "A_1 (x) E_n: E_n |1> = e1 f1, |2> = e1 f2",
      "A_2 (x) A_2: A_1 |1> = e1 f1",
      "A_2 (x) E_n: E_n |1> = i e1 f1, |2> = -i e1 f2",
      "E_m (x) E_n, m > n: E_(m-n) |1> = e1 f2, |2> = e2 f1; E_(m+n) |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, m == n: A_1 |1> = (e1 f2 + e2 f1)/sqrt2; A_2 |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2n |1> = e1 f1, |2> = e2 f2",
      "E_m (x) E_n, m < n: E_(n-m) |1> = e2 f1, |2> = e1 f2; E_(m+n) |1> = e1 f1, |2> = e2 f2"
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
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("sv") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        )
      ),
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("sv") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        )
      ),
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 2,
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("sv") := rec( ("f") := "trig", ("terms") := [], ("var") := "phi" )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 2 ] ),
      rec( ("component") := "sv" )
    ],
    ("rows") := [ [ "A1" ], [ "A2" ], [ "E" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A1"
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A2"
    ),
    rec(
      ("N") := rec( ("antidiag") := [ "1", "1" ], ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "E",
      ("index") := "n"
    )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A1", "A2", "E" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "A1" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "A2" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "E", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2" ),
        ("b") := rec( ("corepresentation") := "A2" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "E", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "E", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "E", ("index") := "n" ),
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
    ("G") := "rotation/Cinfv#",
    ("abstract_type") := "O(2) x Z_2",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "C_infv x Z_2^T" ) ],
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "C_2h1'"
    ),
    ("gap_smallgroup_id") := "rotation/Cinfv#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "infm1'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinf#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinfh#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Cinfv#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinfh#"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "D_infh1'" ),
    ("preimage") := "magnetic-double/2Cinfv-1p#",
    ("symbol") := "C_infv1'",
    ("symmetry_number") := "rotation/Cinfv#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Cinfv#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "A1",
        ("dim") := 1,
        ("generator_degrees") := [ 1 ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "A2",
        ("dim") := 1,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "E",
        ("dim") := 2,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("index") := "n"
      )
    ],
    ("every_rank") := rec( ("electric") := "1", ("electric-toroidal") := "0" ),
    ("multipoles") := [
      rec( ("J") := 0, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 1, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 2, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 3, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 4, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 0, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 1, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 4, ("kind") := "electric-toroidal", ("multiplicity") := 0 )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/Dinf#/invariants",
      ("axial_odd") := "rotation/Dinfh#/invariants",
      ("polar_even") := "rotation/Cinfv#/invariants",
      ("polar_odd") := "rotation/Dinfh#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 5 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 7 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec(
          ("a") := 1,
          ("b") := 2,
          ("basis") := [
            rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
            rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
            rec( ("0,0,1;0,0,2") := 1 )
          ]
        ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/Cinfv#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 5 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 7 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Cinfv#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 3 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 )
            ]
          ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Cinfv#/invariants/vector_pairs/1/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Cinfv#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "A1",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "A2",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "E",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J < 2n", ("count") := 1 ),
            rec( ("condition") := "J >= 2n", ("count") := 2 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J < 2n", ("count") := 0 ),
            rec( ("condition") := "J >= 2n", ("count") := 1 )
          ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      )
    ],
    ("file") := "data/level_couplings/Cinfv-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Sigma^+",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Sigma^-",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Pi",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1",
        ("kramers") := true,
        ("level") := "E",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 2, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Delta",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "2",
        ("kramers") := true,
        ("level") := "E",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Phi",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "3",
        ("kramers") := true,
        ("level") := "E",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 6, ("odd") := 0 ),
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
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "4",
        ("kramers") := true,
        ("level") := "E",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "8", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 8, ("odd") := 0 ),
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
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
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
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 3 ),
            rec( ("corepresentation") := "E", ("index") := "1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E", ("index") := "4", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 3, 5, 7, 8, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 4, 5, 6 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 5, 6, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 3, 4, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 3, 2, 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 2, 2, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 2, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 2, 1, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("schema") := "point-group-atlas/magnetic/group-continuous/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 6, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | C_infv1' = [A_1 if p(-1)^J = +1 else A_2] + sum_{n=1..J} E_n",
    ("u") := [
      [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := 6, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subduction_o3") := "rotation/Cinfv#/subduction_o3",
  ("subgroup_classes") := rec(
    ("classes") := "rotation/Cinfv#/subduction_subgroups",
    ("continuous") := [
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinf#",
        ("symbol") := "C_inf"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinf-1p#",
        ("symbol") := "C_inf1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinfv#",
        ("symbol") := "C_infv"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinfv-Cinf#",
        ("symbol") := "C_infv(C_inf)"
      )
    ],
    ("edges") := [
      rec( ("lower") := "Cinf", ("upper") := "Cinf-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfv" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfv-Cinf" ),
      rec( ("lower") := "Cinf-1p", ("upper") := "Cinfv-1p" ),
      rec( ("lower") := "Cinfv", ("upper") := "Cinfv-1p" ),
      rec( ("lower") := "Cinfv-Cinf", ("upper") := "Cinfv-1p" )
    ],
    ("finite") := [
      rec(
        ("centralizer") := "C_infv1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "C_infv1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "C_infv1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "C_infv1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "C_infv1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 3,
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 6,
        ("record") := "magnetic/C3-1p#",
        ("symbol") := "C_31'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 4,
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 8,
        ("record") := "magnetic/C4-1p#",
        ("symbol") := "C_41'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 4,
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 5,
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 10,
        ("record") := "magnetic/C5-1p#",
        ("symbol") := "C_51'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 6,
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 12,
        ("record") := "magnetic/C6-1p#",
        ("symbol") := "C_61'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 6,
        ("record") := "magnetic/C6-C3#",
        ("symbol") := "C_6(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 7,
        ("record") := "rotation/C7#",
        ("symbol") := "C_7"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 14,
        ("record") := "magnetic/C7-1p#",
        ("symbol") := "C_71'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 8,
        ("record") := "rotation/C8#",
        ("symbol") := "C_8"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 16,
        ("record") := "magnetic/C8-1p#",
        ("symbol") := "C_81'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 8,
        ("record") := "magnetic/C8-C4#",
        ("symbol") := "C_8(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 9,
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 18,
        ("record") := "magnetic/C9-1p#",
        ("symbol") := "C_91'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 10,
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 20,
        ("record") := "magnetic/C10-1p#",
        ("symbol") := "C_101'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 10,
        ("record") := "magnetic/C10-C5#",
        ("symbol") := "C_10(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 11,
        ("record") := "rotation/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 22,
        ("record") := "magnetic/C11-1p#",
        ("symbol") := "C_111'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 12,
        ("record") := "rotation/C12#",
        ("symbol") := "C_12"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 24,
        ("record") := "magnetic/C12-1p#",
        ("symbol") := "C_121'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "C_infv1'",
        ("order") := 12,
        ("record") := "magnetic/C12-C6#",
        ("symbol") := "C_12(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_2v1'",
        ("order") := 2,
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_2v1'",
        ("order") := 4,
        ("record") := "magnetic/C1v-1p#",
        ("symbol") := "C_1v1'"
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_2v1'",
        ("order") := 2,
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_4v1'",
        ("order") := 4,
        ("record") := "rotation/C2v#",
        ("symbol") := "C_2v"
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_4v1'",
        ("order") := 8,
        ("record") := "magnetic/C2v-1p#",
        ("symbol") := "C_2v1'"
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_4v1'",
        ("order") := 4,
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2v1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_2v1'",
        ("order") := 4,
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_6v1'",
        ("order") := 6,
        ("record") := "rotation/C3v#",
        ("symbol") := "C_3v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_6v1'",
        ("order") := 12,
        ("record") := "magnetic/C3v-1p#",
        ("symbol") := "C_3v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_6v1'",
        ("order") := 6,
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_8v1'",
        ("order") := 8,
        ("record") := "rotation/C4v#",
        ("symbol") := "C_4v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_8v1'",
        ("order") := 16,
        ("record") := "magnetic/C4v-1p#",
        ("symbol") := "C_4v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_8v1'",
        ("order") := 8,
        ("record") := "magnetic/C4v-C4#",
        ("symbol") := "C_4v(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_4v1'",
        ("order") := 8,
        ("record") := "magnetic/C4v-C2v#",
        ("symbol") := "C_4v(C_2v)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_10v1'",
        ("order") := 10,
        ("record") := "rotation/C5v#",
        ("symbol") := "C_5v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_10v1'",
        ("order") := 20,
        ("record") := "magnetic/C5v-1p#",
        ("symbol") := "C_5v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_10v1'",
        ("order") := 10,
        ("record") := "magnetic/C5v-C5#",
        ("symbol") := "C_5v(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_12v1'",
        ("order") := 12,
        ("record") := "rotation/C6v#",
        ("symbol") := "C_6v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_12v1'",
        ("order") := 24,
        ("record") := "magnetic/C6v-1p#",
        ("symbol") := "C_6v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_12v1'",
        ("order") := 12,
        ("record") := "magnetic/C6v-C6#",
        ("symbol") := "C_6v(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_6v1'",
        ("order") := 12,
        ("record") := "magnetic/C6v-C3v#",
        ("symbol") := "C_6v(C_3v)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_14v1'",
        ("order") := 14,
        ("record") := "rotation/C7v#",
        ("symbol") := "C_7v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_14v1'",
        ("order") := 28,
        ("record") := "magnetic/C7v-1p#",
        ("symbol") := "C_7v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_14v1'",
        ("order") := 14,
        ("record") := "magnetic/C7v-C7#",
        ("symbol") := "C_7v(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_16v1'",
        ("order") := 16,
        ("record") := "rotation/C8v#",
        ("symbol") := "C_8v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_16v1'",
        ("order") := 32,
        ("record") := "magnetic/C8v-1p#",
        ("symbol") := "C_8v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_16v1'",
        ("order") := 16,
        ("record") := "magnetic/C8v-C8#",
        ("symbol") := "C_8v(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_8v1'",
        ("order") := 16,
        ("record") := "magnetic/C8v-C4v#",
        ("symbol") := "C_8v(C_4v)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_18v1'",
        ("order") := 18,
        ("record") := "rotation/C9v#",
        ("symbol") := "C_9v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_18v1'",
        ("order") := 36,
        ("record") := "magnetic/C9v-1p#",
        ("symbol") := "C_9v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_18v1'",
        ("order") := 18,
        ("record") := "magnetic/C9v-C9#",
        ("symbol") := "C_9v(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_20v1'",
        ("order") := 20,
        ("record") := "rotation/C10v#",
        ("symbol") := "C_10v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_20v1'",
        ("order") := 40,
        ("record") := "magnetic/C10v-1p#",
        ("symbol") := "C_10v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_20v1'",
        ("order") := 20,
        ("record") := "magnetic/C10v-C10#",
        ("symbol") := "C_10v(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_10v1'",
        ("order") := 20,
        ("record") := "magnetic/C10v-C5v#",
        ("symbol") := "C_10v(C_5v)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_22v1'",
        ("order") := 22,
        ("record") := "rotation/C11v#",
        ("symbol") := "C_11v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_22v1'",
        ("order") := 44,
        ("record") := "magnetic/C11v-1p#",
        ("symbol") := "C_11v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_22v1'",
        ("order") := 22,
        ("record") := "magnetic/C11v-C11#",
        ("symbol") := "C_11v(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "C_24v1'",
        ("order") := 24,
        ("record") := "rotation/C12v#",
        ("symbol") := "C_12v"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "C_24v1'",
        ("order") := 48,
        ("record") := "magnetic/C12v-1p#",
        ("symbol") := "C_12v1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_24v1'",
        ("order") := 24,
        ("record") := "magnetic/C12v-C12#",
        ("symbol") := "C_12v(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "C_12v1'",
        ("order") := 24,
        ("record") := "magnetic/C12v-C6v#",
        ("symbol") := "C_12v(C_6v)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnv" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/Cinfv#/character_functions/irrep_families",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 5, ("2,2") := 11, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 8, ("2,1") := 3, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 6, ("2,1") := 3, ("2,2") := 11, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 2, ("2,1") := 1, ("2,2") := 11, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1",
      ("level") := "E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 7, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 3, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 3, ("2,1") := 3, ("2,2") := 7, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 7, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "2",
      ("level") := "E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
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
      ("index") := "3",
      ("level") := "E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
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
      ("index") := "4",
      ("level") := "E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 9, ("2,1") := 12, ("2,2") := 23, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 7, ("1,3") := 17, ("2,1") := 7, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 5, ("1,3") := 13, ("2,1") := 7, ("2,2") := 23, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 7, ("2,1") := 5, ("2,2") := 23, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 17, ("1,3") := 24, ("2,1") := 22, ("2,2") := 43, ("3,1") := 24 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 17,
            ("1,3") := 33,
            ("2,1") := 17,
            ("2,2") := 43,
            ("3,1") := 33
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 13, ("1,3") := 27, ("2,1") := 17, ("2,2") := 43, ("3,1") := 27 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 22, ("1,3") := 20, ("2,1") := 13, ("2,2") := 43, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 4, 3, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 4, 4, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 3, 2, 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 4, 2, 2 ] )
      )
    )
  ]
);
