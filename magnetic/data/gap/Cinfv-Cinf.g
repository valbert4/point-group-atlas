# Cinfv-Cinf (C_infv(C_inf)): data/json/Cinfv-Cinf.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("class_space") := "rotation/Cinf#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "2E" ],
    ("group") := "C_infv(C_inf)",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "A" ),
        ("condition") := "always",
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
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "1E", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1E", ("index") := "n" ),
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
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2E", ("index") := "n" ),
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
        ("b") := rec( ("corepresentation") := "1E", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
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
      "e1, e2 and f1, f2: the bases of the two factors in the stored form (the rotation-diagonal basis of section 9, or the two irreps of a pair, section 37.2); |1>, |2>: the partners of the result, C = E/sqrt(N) (section 38)",
      "every block satisfies (D1(h) (x) D2(h)) C = C D(h) for h in H and (U1 (x) U2) C = C* U for the representative, U = N in case (a); its rows and coefficients are the same at every index pair of its condition",
      "the rule of section 38: in a square the exchange-symmetric copies first, then the antisymmetric ones; otherwise row order; at multiplicity 1 the first nonzero entry of column 1 has a positive real part or is i times a positive number (case a), or is positive (case c)",
      "A (x) A: A |1> = e1 f1",
      "A (x) 1E_n: 1E_n |1> = e1 f1",
      "A (x) 2E_n: 2E_n |1> = e1 f1",
      "1E_m (x) 1E_n: 1E_(m+n) |1> = e1 f1",
      "1E_m (x) 2E_n, m > n: 1E_(m-n) |1> = e1 f1",
      "1E_m (x) 2E_n, m == n: A |1> = e1 f1",
      "1E_m (x) 2E_n, m < n: 2E_(n-m) |1> = e1 f1",
      "2E_m (x) 2E_n: 2E_(m+n) |1> = e1 f1"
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
        )
      ),
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := E(4)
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
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := -1*E(4)
            )
          ],
          ("var") := "phi"
        )
      )
    ],
    ("classes") := [ rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ) ],
    ("rows") := [ [ "A" ], [ "1E" ], [ "2E" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A",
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
              ("var") := "phi"
            ),
            ("component") := "sv",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "1E",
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
              ("var") := "phi"
            ),
            ("component") := "sv",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "2E",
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
              ("var") := "phi"
            ),
            ("component") := "sv",
            ("mass") := [ 1, 1 ]
          )
        ],
        ("value") := 1
      )
    )
  ],
  ("domain") := "continuous",
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ] ),
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A", "1E", "2E" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "A" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "1E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1E", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2E", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2E", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2E", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/Cinfv#",
    ("H") := "rotation/Cinf#",
    ("abstract_type") := "rotation/Cinfv#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
      rec(
        ("irrep") := "A1",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A1",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "A2",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "C_2h1'"
    ),
    ("gap_smallgroup_id") := "rotation/Cinfv#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "infm'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinf#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Cinfv#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Cinfv#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinf#"
      )
    ),
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "D_infh1'" ),
    ("preimage") := "magnetic-double/2Cinfv-Cinf#",
    ("subgroup") := "rotation/Cinfv#/subduction_subgroups/continuous/0",
    ("symbol") := "C_infv(C_inf)",
    ("symmetry_number") := "rotation/Cinfv#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Cinfv#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "A",
        ("dim") := 1,
        ("generator_degrees") := [ 1 ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "1E",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "2E",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      )
    ],
    ("every_rank") := rec(
      ("electric") := "1",
      ("electric-toroidal") := "0",
      ("magnetic") := "1",
      ("magnetic-toroidal") := "0"
    ),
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
      rec( ("J") := 4, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 0, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 1, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 4, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 0, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 1, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 2, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 3, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 4, ("kind") := "magnetic", ("multiplicity") := 1 )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/Dinf#/invariants",
      ("axial_odd") := "rotation/Cinfv#/invariants",
      ("polar_even") := "rotation/Cinfv#/invariants",
      ("polar_odd") := "rotation/Dinf#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := "rotation/Cinfv#/invariants/vector_pairs/0/counts",
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/0/polynomials"
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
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
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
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
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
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
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 3 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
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
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          "rotation/Cinfv#/invariants/vector_pairs/2/polynomials/4",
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
        ("counts") := "rotation/Cinfv#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/Cinfv#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "A",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "1E",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "2E",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 1 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      )
    ],
    ("file") := "data/level_couplings/Cinfv-Cinf.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "2E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "2E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "2E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "2E",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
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
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 3 ),
            rec( ("index") := "1", ("irrep") := "E", ("multiplicity") := 2 ),
            rec( ("index") := "2", ("irrep") := "E", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 7,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 5, 6, 6, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 3, 3, 3 ] ),
          ("magnetic") := rec( ("count") := [ 3, 5, 6, 6, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 3, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 3, 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 3, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 2, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 5 ),
            rec( ("index") := "1", ("irrep") := "E", ("multiplicity") := 4 ),
            rec( ("index") := "2", ("irrep") := "E", ("multiplicity") := 3 ),
            rec( ("index") := "3", ("irrep") := "E", ("multiplicity") := 2 ),
            rec( ("index") := "4", ("irrep") := "E", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 13,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 9, 12, 14, 15 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 7, 9, 10 ] ),
          ("magnetic") := rec( ("count") := [ 5, 9, 12, 14, 15 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 4, 7, 9, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1 ], ("numerator") := [ 5, 4, 3, 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 4, 3, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1 ], ("numerator") := [ 5, 4, 3, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1 ], ("numerator") := [ 0, 4, 3, 2, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("level_operators") := [],
  ("orbit_space") := rec(
    ("G") := "rotation/Cinfv#/orbit_space",
    ("H") := "rotation/Cinf#/orbit_space",
    ("images") := rec(
      ("axial_even") := "rotation/Dinf#/orbit_space",
      ("axial_odd") := "rotation/Cinfv#/orbit_space",
      ("polar_even") := "rotation/Cinfv#/orbit_space",
      ("polar_odd") := "rotation/Dinf#/orbit_space"
    )
  ),
  ("representative") := rec( ("component") := "sv", ("turn") := [ 0, 1 ] ),
  ("schema") := "point-group-atlas/magnetic/group-continuous/1",
  ("signs") := [
    rec( ("component") := "Cphi", ("sign") := 1 ),
    rec( ("component") := "sv", ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "A"
        )
      ],
      ("irrep") := "A1",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "A"
        )
      ],
      ("irrep") := "A2",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1E",
          ("index") := "n"
        ),
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "always",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "2E",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "E",
      ("terms") := [
        rec( ("corepresentation") := "1E", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := "n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 4,
      ("J_min") := 0,
      ("block_count") := 25,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E",
          ("dim") := 1,
          ("from") := rec( ("index") := "4", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "4",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2E",
          ("dim") := 1,
          ("from") := rec( ("index") := "4", ("irrep") := "E", ("kappa") := 1 ),
          ("index") := "4",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        )
      ],
      ("vector_count") := 25
    ),
    ("from") := "rotation/Cinfv#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 6, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 6, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | C_infv(C_inf) = A + sum_{n=1..J} (1E_n + 2E_n)   [independent of p]",
    ("u") := [
      [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("index") := 6, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E", ("index") := 6, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subduction_o3") := "rotation/Cinf#/subduction_o3",
  ("subgroup_classes") := rec(
    ("classes") := "rotation/Cinfv#/subduction_subgroups",
    ("continuous") := [
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/Cinf#",
        ("symbol") := "C_inf"
      )
    ],
    ("edges") := [ rec( ("lower") := "Cinf", ("upper") := "Cinfv-Cinf" ) ],
    ("finite") := [
      rec(
        ("centralizer") := "C_infv(C_inf)",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "C_infv(C_inf)",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C7#",
        ("symbol") := "C_7"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C8#",
        ("symbol") := "C_8"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "C_inf",
        ("magnetic_type") := "I",
        ("normalizer") := "C_infv(C_inf)",
        ("record") := "rotation/C12#",
        ("symbol") := "C_12"
      ),
      rec(
        ("centralizer") := "C_2v(C_2)",
        ("magnetic_type") := "III",
        ("normalizer") := "C_2v(C_2)",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2v(C_2)",
        ("magnetic_type") := "III",
        ("normalizer") := "C_4v(C_4)",
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_6v(C_6)",
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_8v(C_8)",
        ("record") := "magnetic/C4v-C4#",
        ("symbol") := "C_4v(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_10v(C_10)",
        ("record") := "magnetic/C5v-C5#",
        ("symbol") := "C_5v(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_12v(C_12)",
        ("record") := "magnetic/C6v-C6#",
        ("symbol") := "C_6v(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_14v(C_14)",
        ("record") := "magnetic/C7v-C7#",
        ("symbol") := "C_7v(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_16v(C_16)",
        ("record") := "magnetic/C8v-C8#",
        ("symbol") := "C_8v(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_18v(C_18)",
        ("record") := "magnetic/C9v-C9#",
        ("symbol") := "C_9v(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_20v(C_20)",
        ("record") := "magnetic/C10v-C10#",
        ("symbol") := "C_10v(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_22v(C_22)",
        ("record") := "magnetic/C11v-C11#",
        ("symbol") := "C_11v(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2",
        ("magnetic_type") := "III",
        ("normalizer") := "C_24v(C_24)",
        ("record") := "magnetic/C12v-C12#",
        ("symbol") := "C_12v(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E",
      ("index") := "n",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E", ("index") := "3n", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E", ("index") := "2n", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E",
      ("index") := "n",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E", ("index") := "3n", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E", ("index") := "2n", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "rotation/Cinf#/character_functions/irrep_families",
  ("vector_series") := [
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
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "1",
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "2",
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "3",
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "4",
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "1",
      ("level") := "2E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "2",
      ("level") := "2E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "3",
      ("level") := "2E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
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
      ("index") := "4",
      ("level") := "2E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 19,
            ("1,3") := 26,
            ("2,1") := 19,
            ("2,2") := 35,
            ("3,1") := 26
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 19,
            ("1,3") := 26,
            ("2,1") := 19,
            ("2,2") := 35,
            ("3,1") := 26
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 13, ("1,3") := 20, ("2,1") := 19, ("2,2") := 35, ("3,1") := 20 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 19, ("1,3") := 20, ("2,1") := 13, ("2,2") := 35, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 3, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 3, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 3, 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 3, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 39,
            ("1,3") := 57,
            ("2,1") := 39,
            ("2,2") := 74,
            ("3,1") := 57
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 39,
            ("1,3") := 57,
            ("2,1") := 39,
            ("2,2") := 74,
            ("3,1") := 57
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 29,
            ("1,3") := 47,
            ("2,1") := 39,
            ("2,2") := 74,
            ("3,1") := 47
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 39,
            ("1,3") := 47,
            ("2,1") := 29,
            ("2,2") := 74,
            ("3,1") := 47
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 5, 4, 7, 5, 3, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 5, 4, 3, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 5, 4, 3, 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 5, 4, 7, 5, 3, 1 ] )
      )
    )
  ]
);
