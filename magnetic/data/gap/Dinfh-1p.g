# Dinfh-1p (D_infh1'): data/json/Dinfh-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("class_space") := "rotation/Dinfh#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1g", "A2g", "Eg", "A1u", "A2u", "Eu" ],
    ("group") := "D_infh1'",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A1g" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A2g" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A2g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1u" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A2u" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A2g" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A2u" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1u" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A1g" ),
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
            ("c") := rec( ("corepresentation") := "A2g" ),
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
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A1u" ),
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
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A2u" ),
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
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A2g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "A2u" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "A1g" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2u" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "A1g" ),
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
            ("c") := rec( ("corepresentation") := "A2g" ),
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
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Eg", ("index") := "m+n" ),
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
      "A_1g (x) A_1g: A_1g |1> = e1 f1",
      "A_1g (x) A_2g: A_2g |1> = e1 f1",
      "A_1g (x) E_ng: E_ng |1> = e1 f1, |2> = e1 f2",
      "A_1g (x) A_1u: A_1u |1> = e1 f1",
      "A_1g (x) A_2u: A_2u |1> = e1 f1",
      "A_1g (x) E_nu: E_nu |1> = e1 f1, |2> = e1 f2",
      "A_2g (x) A_2g: A_1g |1> = e1 f1",
      "A_2g (x) E_ng: E_ng |1> = i e1 f1, |2> = -i e1 f2",
      "A_2g (x) A_1u: A_2u |1> = e1 f1",
      "A_2g (x) A_2u: A_1u |1> = e1 f1",
      "A_2g (x) E_nu: E_nu |1> = i e1 f1, |2> = -i e1 f2",
      "E_mg (x) E_ng, m > n: E_(m-n)g |1> = e1 f2, |2> = e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "E_mg (x) E_ng, m == n: A_1g |1> = (e1 f2 + e2 f1)/sqrt2; A_2g |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2",
      "E_mg (x) E_ng, m < n: E_(n-m)g |1> = e2 f1, |2> = e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "E_mg (x) A_1u: E_mu |1> = i e1 f1, |2> = -i e2 f1",
      "E_mg (x) A_2u: E_mu |1> = e1 f1, |2> = e2 f1",
      "E_mg (x) E_nu, m > n: E_(m-n)u |1> = e1 f2, |2> = e2 f1; E_(m+n)u |1> = e1 f1, |2> = e2 f2",
      "E_mg (x) E_nu, m == n: A_1u |1> = (i e1 f2 - i e2 f1)/sqrt2; A_2u |1> = (e1 f2 + e2 f1)/sqrt2; E_2nu |1> = e1 f1, |2> = e2 f2",
      "E_mg (x) E_nu, m < n: E_(n-m)u |1> = e2 f1, |2> = e1 f2; E_(m+n)u |1> = e1 f1, |2> = e2 f2",
      "A_1u (x) A_1u: A_1g |1> = e1 f1",
      "A_1u (x) A_2u: A_2g |1> = e1 f1",
      "A_1u (x) E_nu: E_ng |1> = i e1 f1, |2> = -i e1 f2",
      "A_2u (x) A_2u: A_1g |1> = e1 f1",
      "A_2u (x) E_nu: E_ng |1> = e1 f1, |2> = e1 f2",
      "E_mu (x) E_nu, m > n: E_(m-n)g |1> = e1 f2, |2> = e2 f1; E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "E_mu (x) E_nu, m == n: A_1g |1> = (e1 f2 + e2 f1)/sqrt2; A_2g |1> = (i e1 f2 - i e2 f1)/sqrt2; E_2ng |1> = e1 f1, |2> = e2 f2",
      "E_mu (x) E_nu, m < n: E_(n-m)g |1> = e2 f1, |2> = e1 f2; E_(m+n)g |1> = e1 f1, |2> = e2 f2"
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
        ("c2p") := rec(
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
        ("iCphi") := rec(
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
        ("c2p") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("iCphi") := rec(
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
        ("c2p") := rec( ("f") := "trig", ("terms") := [], ("var") := "phi" ),
        ("iCphi") := rec(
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
        ("c2p") := rec(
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
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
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
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("c2p") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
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
              ("cos") := 2,
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        ),
        ("c2p") := rec( ("f") := "trig", ("terms") := [], ("var") := "phi" ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -2,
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
      rec( ("component") := "c2p" ),
      rec( ("component") := "iCphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 2 ] ),
      rec( ("component") := "sv" )
    ],
    ("rows") := [ [ "A1g" ], [ "A2g" ], [ "Eg" ], [ "A1u" ], [ "A2u" ], [ "Eu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A1g"
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A2g"
    ),
    rec(
      ("N") := rec( ("antidiag") := [ "1", "1" ], ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Eg",
      ("index") := "n"
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A1u"
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "A2u"
    ),
    rec(
      ("N") := rec( ("antidiag") := [ "1", "1" ], ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "Eu",
      ("index") := "n"
    )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "A1g", "A2g", "Eg", "A1u", "A2u", "Eu" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A1g" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A2g" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1g" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eu", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A2g" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2g" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eu", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "Eg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eg", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eg", ("index") := "2n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eu", ("index") := "m", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eu", ("index") := "m", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "Eu", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eu", ("index") := "2n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "A1u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A1u" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2u" ),
        ("b") := rec( ("corepresentation") := "A2u" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "A2u" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "Eg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Eg", ("index") := "2n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/Dinfh#",
    ("abstract_type") := "O(2) x Z_2 x Z_2",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "D_infh x Z_2^T" ) ],
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "C_2h1'"
    ),
    ("gap_smallgroup_id") := "rotation/Dinfh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "inf/mm1'",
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
        ("record") := "rotation/Dinfh#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinfh#"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 1, ("symbol") := "D_infh1'" ),
    ("preimage") := "magnetic-double/2Dinfh-1p#",
    ("symbol") := "D_infh1'",
    ("symmetry_number") := "rotation/Dinfh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Dinfh#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "A1g",
        ("dim") := 1,
        ("generator_degrees") := [ 1 ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "A2g",
        ("dim") := 1,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "Eg",
        ("dim") := 2,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("index") := "n"
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "A1u",
        ("dim") := 1,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "A2u",
        ("dim") := 1,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "Eu",
        ("dim") := 2,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("index") := "n"
      )
    ],
    ("every_rank") := rec( ("electric") := "1 for J even", ("electric-toroidal") := "0" ),
    ("multipoles") := [
      rec( ("J") := 0, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 1, ("kind") := "electric", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 3, ("kind") := "electric", ("multiplicity") := 0 ),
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
      ("polar_even") := "rotation/Dinfh#/invariants",
      ("polar_odd") := "rotation/Dinfh#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/Dinfh#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Dinfh#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/1/polynomials"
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
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Dinfh#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Dinfh#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/Dinfh#/invariants/vector_pairs/2/polynomials"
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
          "rotation/Dinfh#/invariants/vector_pairs/2/polynomials/4",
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
        ("family") := "A1g",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "A2g",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "Eg",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 2 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 0 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 1 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "A1u",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "A2u",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "Eu",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 2 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 0 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 1 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      )
    ],
    ("file") := "data/level_couplings/Dinfh-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Sigma_g^+",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1g",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Sigma_g^-",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2g",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Pi_g",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1",
        ("kramers") := true,
        ("level") := "Eg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Delta_g",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "2",
        ("kramers") := true,
        ("level") := "Eg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Phi_g",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "3",
        ("kramers") := true,
        ("level") := "Eg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 6, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "4",
        ("kramers") := true,
        ("level") := "Eg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "8", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 8, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Sigma_u^-",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1u",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Sigma_u^+",
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2u",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Pi_u",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "1",
        ("kramers") := true,
        ("level") := "Eu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Delta_u",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "2",
        ("kramers") := true,
        ("level") := "Eu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "Phi_u",
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "3",
        ("kramers") := true,
        ("level") := "Eu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 6, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("index") := "4",
        ("kramers") := true,
        ("level") := "Eu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "8", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 8, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Eg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 4, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 3 ),
            rec( ("corepresentation") := "Eg", ("index") := "1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Eg", ("index") := "2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Eg", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Eg", ("index") := "1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "Eg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Eg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 0, 7, 0, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 0, 5, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 6, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 0, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 3, 0, 4, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 2, 0, 3, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 4, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 3, 0, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("schema") := "point-group-atlas/magnetic/group-continuous/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := 6, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | D_infh1' = [A_1x if J even else A_2x] + sum_{n=1..J} E_nx,  x = g if p=+1 else u",
    ("u") := [
      [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := 6, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subduction_o3") := "rotation/Dinfh#/subduction_o3",
  ("subgroup_classes") := rec(
    ("classes") := "rotation/Dinfh#/subduction_subgroups",
    ("continuous") := [
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinf#",
        ("symbol") := "C_inf"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinf-1p#",
        ("symbol") := "C_inf1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinfh#",
        ("symbol") := "C_infh"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinfh-1p#",
        ("symbol") := "C_infh1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinfh-Cinf#",
        ("symbol") := "C_infh(C_inf)"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinfv#",
        ("symbol") := "C_infv"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinfv-1p#",
        ("symbol") := "C_infv1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinfv-Cinf#",
        ("symbol") := "C_infv(C_inf)"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Dinf#",
        ("symbol") := "D_inf"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinf-1p#",
        ("symbol") := "D_inf1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinf-Cinf#",
        ("symbol") := "D_inf(C_inf)"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Dinfh#",
        ("symbol") := "D_infh"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinfh-Dinf#",
        ("symbol") := "D_infh(D_inf)"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinfh-Cinfh#",
        ("symbol") := "D_infh(C_infh)"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := 1,
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinfh-Cinfv#",
        ("symbol") := "D_infh(C_infv)"
      )
    ],
    ("edges") := [
      rec( ("lower") := "Cinf", ("upper") := "Cinf-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfh" ),
      rec( ("lower") := "Cinf-1p", ("upper") := "Cinfh-1p" ),
      rec( ("lower") := "Cinfh", ("upper") := "Cinfh-1p" ),
      rec( ("lower") := "Cinfh-Cinf", ("upper") := "Cinfh-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfh-Cinf" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfv" ),
      rec( ("lower") := "Cinf-1p", ("upper") := "Cinfv-1p" ),
      rec( ("lower") := "Cinfv", ("upper") := "Cinfv-1p" ),
      rec( ("lower") := "Cinfv-Cinf", ("upper") := "Cinfv-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfv-Cinf" ),
      rec( ("lower") := "Cinf", ("upper") := "Dinf" ),
      rec( ("lower") := "Cinf-1p", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Dinf", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Dinf-Cinf", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Dinf-Cinf" ),
      rec( ("lower") := "Cinfh", ("upper") := "Dinfh" ),
      rec( ("lower") := "Cinfv", ("upper") := "Dinfh" ),
      rec( ("lower") := "Dinf", ("upper") := "Dinfh" ),
      rec( ("lower") := "Cinfh-Cinf", ("upper") := "Dinfh-Dinf" ),
      rec( ("lower") := "Cinfv-Cinf", ("upper") := "Dinfh-Dinf" ),
      rec( ("lower") := "Dinf", ("upper") := "Dinfh-Dinf" ),
      rec( ("lower") := "Cinfh", ("upper") := "Dinfh-Cinfh" ),
      rec( ("lower") := "Cinfv-Cinf", ("upper") := "Dinfh-Cinfh" ),
      rec( ("lower") := "Dinf-Cinf", ("upper") := "Dinfh-Cinfh" ),
      rec( ("lower") := "Cinfh-Cinf", ("upper") := "Dinfh-Cinfv" ),
      rec( ("lower") := "Cinfv", ("upper") := "Dinfh-Cinfv" ),
      rec( ("lower") := "Dinf-Cinf", ("upper") := "Dinfh-Cinfv" ),
      rec( ("lower") := "Cinfh-1p", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Cinfv-1p", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Dinf-1p", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Dinfh", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Dinfh-Dinf", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Dinfh-Cinfh", ("upper") := "Dinfh-1p" ),
      rec( ("lower") := "Dinfh-Cinfv", ("upper") := "Dinfh-1p" )
    ],
    ("finite") := [
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 3,
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "magnetic/C3-1p#",
        ("symbol") := "C_31'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C4-1p#",
        ("symbol") := "C_41'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 5,
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "magnetic/C5-1p#",
        ("symbol") := "C_51'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C6-1p#",
        ("symbol") := "C_61'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "magnetic/C6-C3#",
        ("symbol") := "C_6(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 7,
        ("record") := "rotation/C7#",
        ("symbol") := "C_7"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 14,
        ("record") := "magnetic/C7-1p#",
        ("symbol") := "C_71'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "rotation/C8#",
        ("symbol") := "C_8"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/C8-1p#",
        ("symbol") := "C_81'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C8-C4#",
        ("symbol") := "C_8(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 9,
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 18,
        ("record") := "magnetic/C9-1p#",
        ("symbol") := "C_91'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/C10-1p#",
        ("symbol") := "C_101'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "magnetic/C10-C5#",
        ("symbol") := "C_10(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 11,
        ("record") := "rotation/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 22,
        ("record") := "magnetic/C11-1p#",
        ("symbol") := "C_111'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "rotation/C12#",
        ("symbol") := "C_12"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/C12-1p#",
        ("symbol") := "C_121'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C12-C6#",
        ("symbol") := "C_12(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/S2-1p#",
        ("symbol") := "S_21'"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "magnetic/S2-C1#",
        ("symbol") := "S_2(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "rotation/S4#",
        ("symbol") := "S_4"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/S4-1p#",
        ("symbol") := "S_41'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/S4-C2#",
        ("symbol") := "S_4(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "rotation/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/S6-1p#",
        ("symbol") := "S_61'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "magnetic/S6-C3#",
        ("symbol") := "S_6(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "rotation/S8#",
        ("symbol") := "S_8"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/S8-1p#",
        ("symbol") := "S_81'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/S8-C4#",
        ("symbol") := "S_8(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "rotation/S10#",
        ("symbol") := "S_10"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/S10-1p#",
        ("symbol") := "S_101'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "magnetic/S10-C5#",
        ("symbol") := "S_10(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "rotation/S12#",
        ("symbol") := "S_12"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/S12-1p#",
        ("symbol") := "S_121'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/S12-C6#",
        ("symbol") := "S_12(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 14,
        ("record") := "rotation/S14#",
        ("symbol") := "S_14"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 28,
        ("record") := "magnetic/S14-1p#",
        ("symbol") := "S_141'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 14,
        ("record") := "magnetic/S14-C7#",
        ("symbol") := "S_14(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "rotation/S16#",
        ("symbol") := "S_16"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 32,
        ("record") := "magnetic/S16-1p#",
        ("symbol") := "S_161'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/S16-C8#",
        ("symbol") := "S_16(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 18,
        ("record") := "rotation/S18#",
        ("symbol") := "S_18"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 36,
        ("record") := "magnetic/S18-1p#",
        ("symbol") := "S_181'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 18,
        ("record") := "magnetic/S18-C9#",
        ("symbol") := "S_18(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "rotation/S20#",
        ("symbol") := "S_20"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 40,
        ("record") := "magnetic/S20-1p#",
        ("symbol") := "S_201'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/S20-C10#",
        ("symbol") := "S_20(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 22,
        ("record") := "rotation/S22#",
        ("symbol") := "S_22"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 44,
        ("record") := "magnetic/S22-1p#",
        ("symbol") := "S_221'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 22,
        ("record") := "magnetic/S22-C11#",
        ("symbol") := "S_22(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "S2n" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "rotation/S24#",
        ("symbol") := "S_24"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "S2n" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 48,
        ("record") := "magnetic/S24-1p#",
        ("symbol") := "S_241'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "S2n" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/S24-C12#",
        ("symbol") := "S_24(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "rotation/C1h#",
        ("symbol") := "C_1h"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C1h-1p#",
        ("symbol") := "C_1h1'"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 2,
        ("record") := "magnetic/C1h-C1#",
        ("symbol") := "C_1h(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "rotation/C2h#",
        ("symbol") := "C_2h"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C2h-1p#",
        ("symbol") := "C_2h1'"
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C2h-C2#",
        ("symbol") := "C_2h(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C2h-C1v#",
        ("symbol") := "C_2h(C_1h)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "D_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 2, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 4,
        ("record") := "magnetic/C2h-S2#",
        ("symbol") := "C_2h(S_2)",
        ("unitary") := rec( ("N") := 1, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "rotation/C3h#",
        ("symbol") := "C_3h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C3h-1p#",
        ("symbol") := "C_3h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 3, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 6,
        ("record") := "magnetic/C3h-C3#",
        ("symbol") := "C_3h(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "rotation/C4h#",
        ("symbol") := "C_4h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/C4h-1p#",
        ("symbol") := "C_4h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C4h-C4#",
        ("symbol") := "C_4h(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C4h-C2h#",
        ("symbol") := "C_4h(C_2h)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 4, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 8,
        ("record") := "magnetic/C4h-S4#",
        ("symbol") := "C_4h(S_4)",
        ("unitary") := rec( ("N") := 2, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "rotation/C5h#",
        ("symbol") := "C_5h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/C5h-1p#",
        ("symbol") := "C_5h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 5, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 10,
        ("record") := "magnetic/C5h-C5#",
        ("symbol") := "C_5h(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "rotation/C6h#",
        ("symbol") := "C_6h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/C6h-1p#",
        ("symbol") := "C_6h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C6h-C6#",
        ("symbol") := "C_6h(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C6h-C3h#",
        ("symbol") := "C_6h(C_3h)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 6, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 12,
        ("record") := "magnetic/C6h-S6#",
        ("symbol") := "C_6h(S_6)",
        ("unitary") := rec( ("N") := 3, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 14,
        ("record") := "rotation/C7h#",
        ("symbol") := "C_7h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 28,
        ("record") := "magnetic/C7h-1p#",
        ("symbol") := "C_7h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 7, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 14,
        ("record") := "magnetic/C7h-C7#",
        ("symbol") := "C_7h(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "rotation/C8h#",
        ("symbol") := "C_8h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 32,
        ("record") := "magnetic/C8h-1p#",
        ("symbol") := "C_8h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/C8h-C8#",
        ("symbol") := "C_8h(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/C8h-C4h#",
        ("symbol") := "C_8h(C_4h)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 8, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 16,
        ("record") := "magnetic/C8h-S8#",
        ("symbol") := "C_8h(S_8)",
        ("unitary") := rec( ("N") := 4, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 18,
        ("record") := "rotation/C9h#",
        ("symbol") := "C_9h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 36,
        ("record") := "magnetic/C9h-1p#",
        ("symbol") := "C_9h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 9, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 18,
        ("record") := "magnetic/C9h-C9#",
        ("symbol") := "C_9h(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "rotation/C10h#",
        ("symbol") := "C_10h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 40,
        ("record") := "magnetic/C10h-1p#",
        ("symbol") := "C_10h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/C10h-C10#",
        ("symbol") := "C_10h(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/C10h-C5h#",
        ("symbol") := "C_10h(C_5h)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 10, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 20,
        ("record") := "magnetic/C10h-S10#",
        ("symbol") := "C_10h(S_10)",
        ("unitary") := rec( ("N") := 5, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 22,
        ("record") := "rotation/C11h#",
        ("symbol") := "C_11h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 44,
        ("record") := "magnetic/C11h-1p#",
        ("symbol") := "C_11h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 11, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 22,
        ("record") := "magnetic/C11h-C11#",
        ("symbol") := "C_11h(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cnh" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "rotation/C12h#",
        ("symbol") := "C_12h"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cnh" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 48,
        ("record") := "magnetic/C12h-1p#",
        ("symbol") := "C_12h1'"
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/C12h-C12#",
        ("symbol") := "C_12h(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/C12h-C6h#",
        ("symbol") := "C_12h(C_6h)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_infh1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 12, ("family") := "Cnh" ),
        ("magnetic_type") := "III",
        ("normal") := true,
        ("normalizer") := "D_infh1'",
        ("order") := 24,
        ("record") := "magnetic/C12h-S12#",
        ("symbol") := "C_12h(S_12)",
        ("unitary") := rec( ("N") := 6, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 2,
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/C1v-1p#",
        ("symbol") := "C_1v1'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 2,
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 4,
        ("record") := "rotation/C2v#",
        ("symbol") := "C_2v"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/C2v-1p#",
        ("symbol") := "C_2v1'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 4,
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 6,
        ("record") := "rotation/C3v#",
        ("symbol") := "C_3v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/C3v-1p#",
        ("symbol") := "C_3v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 6,
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 8,
        ("record") := "rotation/C4v#",
        ("symbol") := "C_4v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/C4v-1p#",
        ("symbol") := "C_4v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 8,
        ("record") := "magnetic/C4v-C4#",
        ("symbol") := "C_4v(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/C4v-C2v#",
        ("symbol") := "C_4v(C_2v)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 10,
        ("record") := "rotation/C5v#",
        ("symbol") := "C_5v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/C5v-1p#",
        ("symbol") := "C_5v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 10,
        ("record") := "magnetic/C5v-C5#",
        ("symbol") := "C_5v(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 12,
        ("record") := "rotation/C6v#",
        ("symbol") := "C_6v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/C6v-1p#",
        ("symbol") := "C_6v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 12,
        ("record") := "magnetic/C6v-C6#",
        ("symbol") := "C_6v(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/C6v-C3v#",
        ("symbol") := "C_6v(C_3v)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 14,
        ("record") := "rotation/C7v#",
        ("symbol") := "C_7v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/C7v-1p#",
        ("symbol") := "C_7v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 14,
        ("record") := "magnetic/C7v-C7#",
        ("symbol") := "C_7v(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 16,
        ("record") := "rotation/C8v#",
        ("symbol") := "C_8v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/C8v-1p#",
        ("symbol") := "C_8v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 16,
        ("record") := "magnetic/C8v-C8#",
        ("symbol") := "C_8v(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/C8v-C4v#",
        ("symbol") := "C_8v(C_4v)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 18,
        ("record") := "rotation/C9v#",
        ("symbol") := "C_9v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/C9v-1p#",
        ("symbol") := "C_9v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 18,
        ("record") := "magnetic/C9v-C9#",
        ("symbol") := "C_9v(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 20,
        ("record") := "rotation/C10v#",
        ("symbol") := "C_10v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/C10v-1p#",
        ("symbol") := "C_10v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 20,
        ("record") := "magnetic/C10v-C10#",
        ("symbol") := "C_10v(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/C10v-C5v#",
        ("symbol") := "C_10v(C_5v)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 22,
        ("record") := "rotation/C11v#",
        ("symbol") := "C_11v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/C11v-1p#",
        ("symbol") := "C_11v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 22,
        ("record") := "magnetic/C11v-C11#",
        ("symbol") := "C_11v(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 24,
        ("record") := "rotation/C12v#",
        ("symbol") := "C_12v"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/C12v-1p#",
        ("symbol") := "C_12v1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 24,
        ("record") := "magnetic/C12v-C12#",
        ("symbol") := "C_12v(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cnv" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/C12v-C6v#",
        ("symbol") := "C_12v(C_6v)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 2,
        ("record") := "rotation/D1#",
        ("symbol") := "D_1"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1-1p#",
        ("symbol") := "D_11'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 2,
        ("record") := "magnetic/D1-C1#",
        ("symbol") := "D_1(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 4,
        ("record") := "rotation/D2#",
        ("symbol") := "D_2"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2-1p#",
        ("symbol") := "D_21'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 4,
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(D_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 6,
        ("record") := "rotation/D3#",
        ("symbol") := "D_3"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3-1p#",
        ("symbol") := "D_31'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 6,
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 8,
        ("record") := "rotation/D4#",
        ("symbol") := "D_4"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4-1p#",
        ("symbol") := "D_41'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 8,
        ("record") := "magnetic/D4-C4#",
        ("symbol") := "D_4(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D4-D2#",
        ("symbol") := "D_4(D_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 10,
        ("record") := "rotation/D5#",
        ("symbol") := "D_5"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5-1p#",
        ("symbol") := "D_51'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 10,
        ("record") := "magnetic/D5-C5#",
        ("symbol") := "D_5(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 12,
        ("record") := "rotation/D6#",
        ("symbol") := "D_6"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6-1p#",
        ("symbol") := "D_61'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 12,
        ("record") := "magnetic/D6-C6#",
        ("symbol") := "D_6(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D6-D3#",
        ("symbol") := "D_6(D_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 14,
        ("record") := "rotation/D7#",
        ("symbol") := "D_7"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7-1p#",
        ("symbol") := "D_71'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 14,
        ("record") := "magnetic/D7-C7#",
        ("symbol") := "D_7(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 16,
        ("record") := "rotation/D8#",
        ("symbol") := "D_8"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8-1p#",
        ("symbol") := "D_81'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 16,
        ("record") := "magnetic/D8-C8#",
        ("symbol") := "D_8(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D8-D4#",
        ("symbol") := "D_8(D_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 18,
        ("record") := "rotation/D9#",
        ("symbol") := "D_9"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9-1p#",
        ("symbol") := "D_91'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 18,
        ("record") := "magnetic/D9-C9#",
        ("symbol") := "D_9(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 20,
        ("record") := "rotation/D10#",
        ("symbol") := "D_10"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10-1p#",
        ("symbol") := "D_101'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 20,
        ("record") := "magnetic/D10-C10#",
        ("symbol") := "D_10(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D10-D5#",
        ("symbol") := "D_10(D_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 22,
        ("record") := "rotation/D11#",
        ("symbol") := "D_11"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11-1p#",
        ("symbol") := "D_111'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 22,
        ("record") := "magnetic/D11-C11#",
        ("symbol") := "D_11(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 24,
        ("record") := "rotation/D12#",
        ("symbol") := "D_12"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12-1p#",
        ("symbol") := "D_121'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 24,
        ("record") := "magnetic/D12-C12#",
        ("symbol") := "D_12(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D12-D6#",
        ("symbol") := "D_12(D_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "rotation/D1h#",
        ("symbol") := "D_1h"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 8,
        ("record") := "magnetic/D1h-1p#",
        ("symbol") := "D_1h1'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1h-C2#",
        ("symbol") := "D_1h(D_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1h-C1v#",
        ("symbol") := "D_1h(C_1h)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1h-C1v#",
        ("symbol") := "D_1h(C_1v)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "rotation/D2h#",
        ("symbol") := "D_2h"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 16,
        ("record") := "magnetic/D2h-1p#",
        ("symbol") := "D_2h1'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2h-D2#",
        ("symbol") := "D_2h(D_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2h-C2h#",
        ("symbol") := "D_2h(C_2h)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2h-C2v#",
        ("symbol") := "D_2h(C_2v)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 8,
        ("record") := "magnetic/D2h-C2v#",
        ("symbol") := "D_2h(D_1h)",
        ("unitary") := rec( ("N") := 1, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 8,
        ("record") := "magnetic/D2h-C2h#",
        ("symbol") := "D_2h(D_1d)",
        ("unitary") := rec( ("N") := 1, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "rotation/D3h#",
        ("symbol") := "D_3h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 24,
        ("record") := "magnetic/D3h-1p#",
        ("symbol") := "D_3h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3h-D3#",
        ("symbol") := "D_3h(D_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3h-C3h#",
        ("symbol") := "D_3h(C_3h)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3h-C3v#",
        ("symbol") := "D_3h(C_3v)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "rotation/D4h#",
        ("symbol") := "D_4h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 32,
        ("record") := "magnetic/D4h-1p#",
        ("symbol") := "D_4h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4h-D4#",
        ("symbol") := "D_4h(D_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4h-C4h#",
        ("symbol") := "D_4h(C_4h)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4h-C4v#",
        ("symbol") := "D_4h(C_4v)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 16,
        ("record") := "magnetic/D4h-D2h#",
        ("symbol") := "D_4h(D_2h)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 16,
        ("record") := "magnetic/D4h-D2d#",
        ("symbol") := "D_4h(D_2d)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "rotation/D5h#",
        ("symbol") := "D_5h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 40,
        ("record") := "magnetic/D5h-1p#",
        ("symbol") := "D_5h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5h-D5#",
        ("symbol") := "D_5h(D_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5h-C5h#",
        ("symbol") := "D_5h(C_5h)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5h-C5v#",
        ("symbol") := "D_5h(C_5v)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "rotation/D6h#",
        ("symbol") := "D_6h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 48,
        ("record") := "magnetic/D6h-1p#",
        ("symbol") := "D_6h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6h-D6#",
        ("symbol") := "D_6h(D_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6h-C6h#",
        ("symbol") := "D_6h(C_6h)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6h-C6v#",
        ("symbol") := "D_6h(C_6v)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 24,
        ("record") := "magnetic/D6h-D3h#",
        ("symbol") := "D_6h(D_3h)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 24,
        ("record") := "magnetic/D6h-D3d#",
        ("symbol") := "D_6h(D_3d)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "rotation/D7h#",
        ("symbol") := "D_7h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 56,
        ("record") := "magnetic/D7h-1p#",
        ("symbol") := "D_7h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7h-D7#",
        ("symbol") := "D_7h(D_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7h-C7h#",
        ("symbol") := "D_7h(C_7h)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7h-C7v#",
        ("symbol") := "D_7h(C_7v)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "rotation/D8h#",
        ("symbol") := "D_8h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 64,
        ("record") := "magnetic/D8h-1p#",
        ("symbol") := "D_8h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8h-D8#",
        ("symbol") := "D_8h(D_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8h-C8h#",
        ("symbol") := "D_8h(C_8h)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8h-C8v#",
        ("symbol") := "D_8h(C_8v)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 32,
        ("record") := "magnetic/D8h-D4h#",
        ("symbol") := "D_8h(D_4h)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 32,
        ("record") := "magnetic/D8h-D4d#",
        ("symbol") := "D_8h(D_4d)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "rotation/D9h#",
        ("symbol") := "D_9h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 72,
        ("record") := "magnetic/D9h-1p#",
        ("symbol") := "D_9h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9h-D9#",
        ("symbol") := "D_9h(D_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9h-C9h#",
        ("symbol") := "D_9h(C_9h)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9h-C9v#",
        ("symbol") := "D_9h(C_9v)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "rotation/D10h#",
        ("symbol") := "D_10h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 80,
        ("record") := "magnetic/D10h-1p#",
        ("symbol") := "D_10h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10h-D10#",
        ("symbol") := "D_10h(D_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10h-C10h#",
        ("symbol") := "D_10h(C_10h)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10h-C10v#",
        ("symbol") := "D_10h(C_10v)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 40,
        ("record") := "magnetic/D10h-D5h#",
        ("symbol") := "D_10h(D_5h)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 40,
        ("record") := "magnetic/D10h-D5d#",
        ("symbol") := "D_10h(D_5d)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "rotation/D11h#",
        ("symbol") := "D_11h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 88,
        ("record") := "magnetic/D11h-1p#",
        ("symbol") := "D_11h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11h-D11#",
        ("symbol") := "D_11h(D_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11h-C11h#",
        ("symbol") := "D_11h(C_11h)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11h-C11v#",
        ("symbol") := "D_11h(C_11v)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "rotation/D12h#",
        ("symbol") := "D_12h"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 96,
        ("record") := "magnetic/D12h-1p#",
        ("symbol") := "D_12h1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12h-D12#",
        ("symbol") := "D_12h(D_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12h-C12h#",
        ("symbol") := "D_12h(C_12h)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12h-C12v#",
        ("symbol") := "D_12h(C_12v)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 48,
        ("record") := "magnetic/D12h-D6h#",
        ("symbol") := "D_12h(D_6h)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dnh" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnh" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 48,
        ("record") := "magnetic/D12h-D6d#",
        ("symbol") := "D_12h(D_6d)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dnd" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "rotation/D1d#",
        ("symbol") := "D_1d"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 8,
        ("record") := "magnetic/D1d-1p#",
        ("symbol") := "D_1d1'"
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1d-C2#",
        ("symbol") := "D_1d(D_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1d-S2#",
        ("symbol") := "D_1d(S_2)",
        ("unitary") := rec( ("N") := 1, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "D_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 1, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_2h1'",
        ("order") := 4,
        ("record") := "magnetic/D1d-C1v#",
        ("symbol") := "D_1d(C_1v)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "rotation/D2d#",
        ("symbol") := "D_2d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 16,
        ("record") := "magnetic/D2d-1p#",
        ("symbol") := "D_2d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2d-D2#",
        ("symbol") := "D_2d(D_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2d-S4#",
        ("symbol") := "D_2d(S_4)",
        ("unitary") := rec( ("N") := 2, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_4h1'",
        ("order") := 8,
        ("record") := "magnetic/D2d-C2v#",
        ("symbol") := "D_2d(C_2v)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "rotation/D3d#",
        ("symbol") := "D_3d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 24,
        ("record") := "magnetic/D3d-1p#",
        ("symbol") := "D_3d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3d-D3#",
        ("symbol") := "D_3d(D_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3d-S6#",
        ("symbol") := "D_3d(S_6)",
        ("unitary") := rec( ("N") := 3, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_6h1'",
        ("order") := 12,
        ("record") := "magnetic/D3d-C3v#",
        ("symbol") := "D_3d(C_3v)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "rotation/D4d#",
        ("symbol") := "D_4d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 32,
        ("record") := "magnetic/D4d-1p#",
        ("symbol") := "D_4d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4d-D4#",
        ("symbol") := "D_4d(D_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4d-S8#",
        ("symbol") := "D_4d(S_8)",
        ("unitary") := rec( ("N") := 4, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_8h1'",
        ("order") := 16,
        ("record") := "magnetic/D4d-C4v#",
        ("symbol") := "D_4d(C_4v)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "rotation/D5d#",
        ("symbol") := "D_5d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 40,
        ("record") := "magnetic/D5d-1p#",
        ("symbol") := "D_5d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5d-D5#",
        ("symbol") := "D_5d(D_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5d-S10#",
        ("symbol") := "D_5d(S_10)",
        ("unitary") := rec( ("N") := 5, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_10h1'",
        ("order") := 20,
        ("record") := "magnetic/D5d-C5v#",
        ("symbol") := "D_5d(C_5v)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "rotation/D6d#",
        ("symbol") := "D_6d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 48,
        ("record") := "magnetic/D6d-1p#",
        ("symbol") := "D_6d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6d-D6#",
        ("symbol") := "D_6d(D_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6d-S12#",
        ("symbol") := "D_6d(S_12)",
        ("unitary") := rec( ("N") := 6, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_12h1'",
        ("order") := 24,
        ("record") := "magnetic/D6d-C6v#",
        ("symbol") := "D_6d(C_6v)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "rotation/D7d#",
        ("symbol") := "D_7d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 56,
        ("record") := "magnetic/D7d-1p#",
        ("symbol") := "D_7d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7d-D7#",
        ("symbol") := "D_7d(D_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7d-S14#",
        ("symbol") := "D_7d(S_14)",
        ("unitary") := rec( ("N") := 7, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_14h1'",
        ("order") := 28,
        ("record") := "magnetic/D7d-C7v#",
        ("symbol") := "D_7d(C_7v)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "rotation/D8d#",
        ("symbol") := "D_8d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 64,
        ("record") := "magnetic/D8d-1p#",
        ("symbol") := "D_8d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8d-D8#",
        ("symbol") := "D_8d(D_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8d-S16#",
        ("symbol") := "D_8d(S_16)",
        ("unitary") := rec( ("N") := 8, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_16h1'",
        ("order") := 32,
        ("record") := "magnetic/D8d-C8v#",
        ("symbol") := "D_8d(C_8v)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "rotation/D9d#",
        ("symbol") := "D_9d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 72,
        ("record") := "magnetic/D9d-1p#",
        ("symbol") := "D_9d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9d-D9#",
        ("symbol") := "D_9d(D_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9d-S18#",
        ("symbol") := "D_9d(S_18)",
        ("unitary") := rec( ("N") := 9, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_18h1'",
        ("order") := 36,
        ("record") := "magnetic/D9d-C9v#",
        ("symbol") := "D_9d(C_9v)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "rotation/D10d#",
        ("symbol") := "D_10d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 80,
        ("record") := "magnetic/D10d-1p#",
        ("symbol") := "D_10d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10d-D10#",
        ("symbol") := "D_10d(D_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10d-S20#",
        ("symbol") := "D_10d(S_20)",
        ("unitary") := rec( ("N") := 10, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_20h1'",
        ("order") := 40,
        ("record") := "magnetic/D10d-C10v#",
        ("symbol") := "D_10d(C_10v)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "rotation/D11d#",
        ("symbol") := "D_11d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 88,
        ("record") := "magnetic/D11d-1p#",
        ("symbol") := "D_11d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11d-D11#",
        ("symbol") := "D_11d(D_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11d-S22#",
        ("symbol") := "D_11d(S_22)",
        ("unitary") := rec( ("N") := 11, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_22h1'",
        ("order") := 44,
        ("record") := "magnetic/D11d-C11v#",
        ("symbol") := "D_11d(C_11v)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cnv" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnd" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "rotation/D12d#",
        ("symbol") := "D_12d"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnd" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 96,
        ("record") := "magnetic/D12d-1p#",
        ("symbol") := "D_12d1'"
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12d-D12#",
        ("symbol") := "D_12d(D_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12d-S24#",
        ("symbol") := "D_12d(S_24)",
        ("unitary") := rec( ("N") := 12, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dnd" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_24h1'",
        ("order") := 48,
        ("record") := "magnetic/D12d-C12v#",
        ("symbol") := "D_12d(C_12v)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cnv" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1g",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2g",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Eg",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Eg", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1u",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2u",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Eu",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Eu", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eu", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/Dinfh#/character_functions/irrep_families",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1g",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A2g",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 8, ("2,1") := 3, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 11, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1",
      ("level") := "Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 3, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 7, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "2",
      ("level") := "Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3",
      ("level") := "Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "4",
      ("level") := "Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1u",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A2u",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 8, ("2,1") := 3, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 11, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1",
      ("level") := "Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 3, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 7, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "2",
      ("level") := "Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3",
      ("level") := "Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "4",
      ("level") := "Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 7, ("1,3") := 17, ("2,1") := 7, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 23, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 1, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 17, ("1,3") := 0, ("2,1") := 0, ("2,2") := 43, ("3,1") := 0 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 17, ("2,2") := 43, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 20, ("2,1") := 0, ("2,2") := 43, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 4, 3, 2, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 4, 4, 2, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 4, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 4, 0, 2 ] )
      )
    )
  ]
);
