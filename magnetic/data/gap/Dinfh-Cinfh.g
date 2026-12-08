# Dinfh-Cinfh (D_infh(C_infh)): data/json/Dinfh-Cinfh.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("class_space") := "rotation/Cinfh#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "2Eg", "Au", "1Eu", "2Eu" ],
    ("group") := "D_infh(C_infh)",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "Ag" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Ag" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Au" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Ag" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Au" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eu", ("index") := "m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Au" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eu", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Ag" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "Ag" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "2Eg", ("index") := "m+n" ),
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
      "A_g (x) A_g: A_g |1> = e1 f1",
      "A_g (x) 1E_ng: 1E_ng |1> = e1 f1",
      "A_g (x) 2E_ng: 2E_ng |1> = e1 f1",
      "A_g (x) A_u: A_u |1> = e1 f1",
      "A_g (x) 1E_nu: 1E_nu |1> = e1 f1",
      "A_g (x) 2E_nu: 2E_nu |1> = e1 f1",
      "1E_mg (x) 1E_ng: 1E_(m+n)g |1> = e1 f1",
      "1E_mg (x) 2E_ng, m > n: 1E_(m-n)g |1> = e1 f1",
      "1E_mg (x) 2E_ng, m == n: A_g |1> = e1 f1",
      "1E_mg (x) 2E_ng, m < n: 2E_(n-m)g |1> = e1 f1",
      "1E_mg (x) A_u: 1E_mu |1> = e1 f1",
      "1E_mg (x) 1E_nu: 1E_(m+n)u |1> = e1 f1",
      "1E_mg (x) 2E_nu, m > n: 1E_(m-n)u |1> = e1 f1",
      "1E_mg (x) 2E_nu, m == n: A_u |1> = e1 f1",
      "1E_mg (x) 2E_nu, m < n: 2E_(n-m)u |1> = e1 f1",
      "2E_mg (x) 2E_ng: 2E_(m+n)g |1> = e1 f1",
      "2E_mg (x) A_u: 2E_mu |1> = e1 f1",
      "2E_mg (x) 1E_nu, m > n: 2E_(m-n)u |1> = e1 f1",
      "2E_mg (x) 1E_nu, m == n: A_u |1> = e1 f1",
      "2E_mg (x) 1E_nu, m < n: 1E_(n-m)u |1> = e1 f1",
      "2E_mg (x) 2E_nu: 2E_(m+n)u |1> = e1 f1",
      "A_u (x) A_u: A_g |1> = e1 f1",
      "A_u (x) 1E_nu: 1E_ng |1> = e1 f1",
      "A_u (x) 2E_nu: 2E_ng |1> = e1 f1",
      "1E_mu (x) 1E_nu: 1E_(m+n)g |1> = e1 f1",
      "1E_mu (x) 2E_nu, m > n: 1E_(m-n)g |1> = e1 f1",
      "1E_mu (x) 2E_nu, m == n: A_g |1> = e1 f1",
      "1E_mu (x) 2E_nu, m < n: 2E_(n-m)g |1> = e1 f1",
      "2E_mu (x) 2E_nu: 2E_(m+n)g |1> = e1 f1"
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
        ),
        ("iCphi") := rec(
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
        ),
        ("iCphi") := rec(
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
        ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := -1*E(4)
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
        ),
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -1,
              ("harmonic") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := E(4)
            )
          ],
          ("var") := "phi"
        )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ),
      rec( ("component") := "iCphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] )
    ],
    ("rows") := [ [ "Ag" ], [ "1Eg" ], [ "2Eg" ], [ "Au" ], [ "1Eu" ], [ "2Eu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "Ag",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "1Eg",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "2Eg",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "Au",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "1Eu",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
          )
        ],
        ("value") := 1
      )
    ),
    rec(
      ("N") := rec( ("diag") := [ "1" ], ("form") := "diagonal" ),
      ("case") := "a",
      ("family") := "2Eu",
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
            ("component") := "c2p",
            ("mass") := [ 1, 2 ]
          ),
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
            ("mass") := [ 1, 2 ]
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
    ("corepresentations") := [ "Ag", "1Eg", "2Eg", "Au", "1Eu", "2Eu" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "Ag" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1Eu", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2Eu", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2Eg", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1Eu", ("index") := "m", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2Eu", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2Eu", ("index") := "m", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "2Eu", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2Eu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "Au" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("index") := "n", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m > n",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "m-n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "m < n",
        ("terms") := [
          rec( ("corepresentation") := "2Eg", ("index") := "n-m", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "2Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "2Eu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "2Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/Dinfh#",
    ("H") := "rotation/Cinfh#",
    ("abstract_type") := "rotation/Dinfh#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "A2g",
        ("jahn") := "aeV",
        ("properties") := [ "the magnetization" ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "a{V2}",
        ("properties") := [
          "the spontaneous Hall effect",
          "the spontaneous Righi\342\200\223Leduc effect",
          "the spontaneous Faraday effect"
        ],
        ("spaces") := [ "axial-1" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2u",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "A2g",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "A2g",
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "C_2h1'"
    ),
    ("gap_smallgroup_id") := "rotation/Dinfh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "inf/mm'",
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
        ("record") := "rotation/Dinfh#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Dinfh#"
      )
    ),
    ("magnetic_type") := "III",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "D_infh1'" ),
    ("preimage") := "magnetic-double/2Dinfh-Cinfh#",
    ("subgroup") := "rotation/Dinfh#/subduction_subgroups/continuous/1",
    ("symbol") := "D_infh(C_infh)",
    ("symmetry_number") := "rotation/Dinfh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Dinfh#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "Ag",
        ("dim") := 1,
        ("generator_degrees") := [ 1 ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "1Eg",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "2Eg",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "Au",
        ("dim") := 1,
        ("generator_degrees") := [ 2 ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "1Eu",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      ),
      rec(
        ("case") := "a",
        ("corepresentation") := "2Eu",
        ("dim") := 1,
        ("generator_degrees") := [],
        ("hilbert_series") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
        ("index") := "n"
      )
    ],
    ("every_rank") := rec(
      ("electric") := "1 for J even",
      ("electric-toroidal") := "0",
      ("magnetic") := "1 for J odd",
      ("magnetic-toroidal") := "0"
    ),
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
      rec( ("J") := 4, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 0, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 1, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 4, ("kind") := "magnetic-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 0, ("kind") := "magnetic", ("multiplicity") := 0 ),
      rec( ("J") := 1, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 2, ("kind") := "magnetic", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "magnetic", ("multiplicity") := 1 ),
      rec( ("J") := 4, ("kind") := "magnetic", ("multiplicity") := 0 )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/Dinf#/invariants",
      ("axial_odd") := "rotation/Cinfv#/invariants",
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
        rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [
            rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
            rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
            rec( ("0,0,2;0,0,1") := 1 )
          ]
        ),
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
        ("kinds") := [ "polar_even", "polar_odd" ],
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
          "rotation/Dinfh#/invariants/vector_pairs/0/polynomials/4",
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
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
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
          "rotation/Dinfh#/invariants/vector_pairs/2/polynomials/4",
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
        ("family") := "Ag",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "1Eg",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "2Eg",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "Au",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "1Eu",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      ),
      rec(
        ("case") := "a",
        ("family") := "2Eu",
        ("from") := "1",
        ("index") := "n",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic-toroidal") := [ rec( ("condition") := "always", ("count") := 0 ) ]
        )
      )
    ],
    ("file") := "data/level_couplings/Dinfh-Cinfh.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Ag",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "1Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "1Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "1Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "1Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "2Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "2Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "2Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "2Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Au",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "1Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "1Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "1Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "1Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "2Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "2Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "2Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "2Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 3 ),
            rec( ("index") := "1", ("irrep") := "Eg", ("multiplicity") := 2 ),
            rec( ("index") := "2", ("irrep") := "Eg", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 7,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 0, 6, 0, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 5, 0, 6, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 5, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 5 ),
            rec( ("index") := "1", ("irrep") := "Eg", ("multiplicity") := 4 ),
            rec( ("index") := "2", ("irrep") := "Eg", ("multiplicity") := 3 ),
            rec( ("index") := "3", ("irrep") := "Eg", ("multiplicity") := 2 ),
            rec( ("index") := "4", ("irrep") := "Eg", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 13,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 0, 12, 0, 15 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 0, 9, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 9, 0, 14, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 7, 0, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 5, 0, 7, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 4, 0, 5, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 9, 0, 5, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 0, 7, 0, 3 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("level_operators") := [],
  ("orbit_space") := rec(
    ("G") := "rotation/Dinfh#/orbit_space",
    ("H") := "rotation/Cinfh#/orbit_space",
    ("images") := rec(
      ("axial_even") := "rotation/Dinf#/orbit_space",
      ("axial_odd") := "rotation/Cinfv#/orbit_space",
      ("polar_even") := "rotation/Dinfh#/orbit_space",
      ("polar_odd") := "rotation/Dinfh#/orbit_space"
    )
  ),
  ("representative") := rec( ("component") := "c2p", ("turn") := [ 0, 1 ] ),
  ("schema") := "point-group-atlas/magnetic/group-continuous/1",
  ("signs") := [
    rec( ("component") := "Cphi", ("sign") := 1 ),
    rec( ("component") := "c2p", ("sign") := -1 ),
    rec( ("component") := "iCphi", ("sign") := 1 ),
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
          ("corepresentation") := "Ag"
        )
      ],
      ("irrep") := "A1g",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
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
          ("corepresentation") := "Ag"
        )
      ],
      ("irrep") := "A2g",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1Eg",
          ("index") := "n"
        ),
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "2Eg",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "Eg",
      ("terms") := [
        rec( ("corepresentation") := "1Eg", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := "n", ("multiplicity") := 1 )
      ]
    ),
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
          ("corepresentation") := "Au"
        )
      ],
      ("irrep") := "A1u",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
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
          ("corepresentation") := "Au"
        )
      ],
      ("irrep") := "A2u",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "1Eu",
          ("index") := "n"
        ),
        rec(
          ("cases") := [
            rec(
              ("N") := 1,
              ("condition") := "n even",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
            ),
            rec(
              ("N") := 1,
              ("condition") := "n odd",
              ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
            )
          ],
          ("copy") := 1,
          ("corepresentation") := "2Eu",
          ("index") := "n"
        )
      ],
      ("index") := "n",
      ("irrep") := "Eu",
      ("terms") := [
        rec( ("corepresentation") := "1Eu", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := "n", ("multiplicity") := 1 )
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
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "Eu", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "4", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "4",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "1", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "1",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "2", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "2",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "3", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "3",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("index") := "4", ("irrep") := "Eg", ("kappa") := 1 ),
          ("index") := "4",
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        )
      ],
      ("vector_count") := 25
    ),
    ("from") := "rotation/Dinfh#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := 6, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("index") := 6, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | D_infh(C_infh) = A_x + sum_{n=1..J} (1E_nx + 2E_nx),  x = g if p=+1 else u",
    ("u") := [
      [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 3, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 4, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 5, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 1, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 3, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 4, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 5, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eu", ("index") := 6, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("index") := 6, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subduction_o3") := "rotation/Cinfh#/subduction_o3",
  ("subgroup_classes") := rec(
    ("classes") := "rotation/Dinfh#/subduction_subgroups",
    ("continuous") := [
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/Cinf#",
        ("symbol") := "C_inf"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/Cinfh#",
        ("symbol") := "C_infh"
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "magnetic/Cinfv-Cinf#",
        ("symbol") := "C_infv(C_inf)"
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "magnetic/Dinf-Cinf#",
        ("symbol") := "D_inf(C_inf)"
      )
    ],
    ("edges") := [
      rec( ("lower") := "Cinf", ("upper") := "Cinfh" ),
      rec( ("lower") := "Cinf", ("upper") := "Cinfv-Cinf" ),
      rec( ("lower") := "Cinf", ("upper") := "Dinf-Cinf" ),
      rec( ("lower") := "Cinfh", ("upper") := "Dinfh-Cinfh" ),
      rec( ("lower") := "Cinfv-Cinf", ("upper") := "Dinfh-Cinfh" ),
      rec( ("lower") := "Dinf-Cinf", ("upper") := "Dinfh-Cinfh" )
    ],
    ("finite") := [
      rec(
        ("centralizer") := "D_infh(C_infh)",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "D_infh(C_infh)",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C7#",
        ("symbol") := "C_7"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C8#",
        ("symbol") := "C_8"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C12#",
        ("symbol") := "C_12"
      ),
      rec(
        ("centralizer") := "D_infh(C_infh)",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S4#",
        ("symbol") := "S_4"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S8#",
        ("symbol") := "S_8"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S10#",
        ("symbol") := "S_10"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S12#",
        ("symbol") := "S_12"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S14#",
        ("symbol") := "S_14"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S16#",
        ("symbol") := "S_16"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S18#",
        ("symbol") := "S_18"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S20#",
        ("symbol") := "S_20"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S22#",
        ("symbol") := "S_22"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/S24#",
        ("symbol") := "S_24"
      ),
      rec(
        ("centralizer") := "D_infh(C_infh)",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C1h#",
        ("symbol") := "C_1h"
      ),
      rec(
        ("centralizer") := "D_infh(C_infh)",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C2h#",
        ("symbol") := "C_2h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C3h#",
        ("symbol") := "C_3h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C4h#",
        ("symbol") := "C_4h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C5h#",
        ("symbol") := "C_5h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C6h#",
        ("symbol") := "C_6h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C7h#",
        ("symbol") := "C_7h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C8h#",
        ("symbol") := "C_8h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C9h#",
        ("symbol") := "C_9h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C10h#",
        ("symbol") := "C_10h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C11h#",
        ("symbol") := "C_11h"
      ),
      rec(
        ("centralizer") := "C_infh",
        ("magnetic_type") := "I",
        ("normalizer") := "D_infh(C_infh)",
        ("record") := "rotation/C12h#",
        ("symbol") := "C_12h"
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_2h(C_2h)",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_4h(C_4h)",
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_6h(C_6h)",
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_8h(C_8h)",
        ("record") := "magnetic/C4v-C4#",
        ("symbol") := "C_4v(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_10h(C_10h)",
        ("record") := "magnetic/C5v-C5#",
        ("symbol") := "C_5v(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_12h(C_12h)",
        ("record") := "magnetic/C6v-C6#",
        ("symbol") := "C_6v(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_14h(C_14h)",
        ("record") := "magnetic/C7v-C7#",
        ("symbol") := "C_7v(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_16h(C_16h)",
        ("record") := "magnetic/C8v-C8#",
        ("symbol") := "C_8v(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_18h(C_18h)",
        ("record") := "magnetic/C9v-C9#",
        ("symbol") := "C_9v(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_20h(C_20h)",
        ("record") := "magnetic/C10v-C10#",
        ("symbol") := "C_10v(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_22h(C_22h)",
        ("record") := "magnetic/C11v-C11#",
        ("symbol") := "C_11v(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_24h(C_24h)",
        ("record") := "magnetic/C12v-C12#",
        ("symbol") := "C_12v(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_2h(C_2h)",
        ("record") := "magnetic/D1-C1#",
        ("symbol") := "D_1(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_4h(C_4h)",
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_6h(C_6h)",
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_8h(C_8h)",
        ("record") := "magnetic/D4-C4#",
        ("symbol") := "D_4(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_10h(C_10h)",
        ("record") := "magnetic/D5-C5#",
        ("symbol") := "D_5(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_12h(C_12h)",
        ("record") := "magnetic/D6-C6#",
        ("symbol") := "D_6(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_14h(C_14h)",
        ("record") := "magnetic/D7-C7#",
        ("symbol") := "D_7(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_16h(C_16h)",
        ("record") := "magnetic/D8-C8#",
        ("symbol") := "D_8(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_18h(C_18h)",
        ("record") := "magnetic/D9-C9#",
        ("symbol") := "D_9(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_20h(C_20h)",
        ("record") := "magnetic/D10-C10#",
        ("symbol") := "D_10(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_22h(C_22h)",
        ("record") := "magnetic/D11-C11#",
        ("symbol") := "D_11(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_24h(C_24h)",
        ("record") := "magnetic/D12-C12#",
        ("symbol") := "D_12(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_2h(C_2h)",
        ("record") := "magnetic/D1h-C1v#",
        ("symbol") := "D_1h(C_1h)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_4h(C_4h)",
        ("record") := "magnetic/D2h-C2h#",
        ("symbol") := "D_2h(C_2h)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_6h(C_6h)",
        ("record") := "magnetic/D3h-C3h#",
        ("symbol") := "D_3h(C_3h)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_8h(C_8h)",
        ("record") := "magnetic/D4h-C4h#",
        ("symbol") := "D_4h(C_4h)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_10h(C_10h)",
        ("record") := "magnetic/D5h-C5h#",
        ("symbol") := "D_5h(C_5h)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_12h(C_12h)",
        ("record") := "magnetic/D6h-C6h#",
        ("symbol") := "D_6h(C_6h)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_14h(C_14h)",
        ("record") := "magnetic/D7h-C7h#",
        ("symbol") := "D_7h(C_7h)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_16h(C_16h)",
        ("record") := "magnetic/D8h-C8h#",
        ("symbol") := "D_8h(C_8h)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_18h(C_18h)",
        ("record") := "magnetic/D9h-C9h#",
        ("symbol") := "D_9h(C_9h)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_20h(C_20h)",
        ("record") := "magnetic/D10h-C10h#",
        ("symbol") := "D_10h(C_10h)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_22h(C_22h)",
        ("record") := "magnetic/D11h-C11h#",
        ("symbol") := "D_11h(C_11h)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_24h(C_24h)",
        ("record") := "magnetic/D12h-C12h#",
        ("symbol") := "D_12h(C_12h)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cnh" )
      ),
      rec(
        ("centralizer") := "D_2h(C_2h)",
        ("magnetic_type") := "III",
        ("normalizer") := "D_2h(C_2h)",
        ("record") := "magnetic/D1d-S2#",
        ("symbol") := "D_1d(S_2)",
        ("unitary") := rec( ("N") := 1, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_4h(C_4h)",
        ("record") := "magnetic/D2d-S4#",
        ("symbol") := "D_2d(S_4)",
        ("unitary") := rec( ("N") := 2, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_6h(C_6h)",
        ("record") := "magnetic/D3d-S6#",
        ("symbol") := "D_3d(S_6)",
        ("unitary") := rec( ("N") := 3, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_8h(C_8h)",
        ("record") := "magnetic/D4d-S8#",
        ("symbol") := "D_4d(S_8)",
        ("unitary") := rec( ("N") := 4, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_10h(C_10h)",
        ("record") := "magnetic/D5d-S10#",
        ("symbol") := "D_5d(S_10)",
        ("unitary") := rec( ("N") := 5, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_12h(C_12h)",
        ("record") := "magnetic/D6d-S12#",
        ("symbol") := "D_6d(S_12)",
        ("unitary") := rec( ("N") := 6, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_14h(C_14h)",
        ("record") := "magnetic/D7d-S14#",
        ("symbol") := "D_7d(S_14)",
        ("unitary") := rec( ("N") := 7, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_16h(C_16h)",
        ("record") := "magnetic/D8d-S16#",
        ("symbol") := "D_8d(S_16)",
        ("unitary") := rec( ("N") := 8, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_18h(C_18h)",
        ("record") := "magnetic/D9d-S18#",
        ("symbol") := "D_9d(S_18)",
        ("unitary") := rec( ("N") := 9, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_20h(C_20h)",
        ("record") := "magnetic/D10d-S20#",
        ("symbol") := "D_10d(S_20)",
        ("unitary") := rec( ("N") := 10, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_22h(C_22h)",
        ("record") := "magnetic/D11d-S22#",
        ("symbol") := "D_11d(S_22)",
        ("unitary") := rec( ("N") := 11, ("family") := "S2n" )
      ),
      rec(
        ("centralizer") := "C_2h",
        ("magnetic_type") := "III",
        ("normalizer") := "D_24h(C_24h)",
        ("record") := "magnetic/D12d-S24#",
        ("symbol") := "D_12d(S_24)",
        ("unitary") := rec( ("N") := 12, ("family") := "S2n" )
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Ag",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1Eg",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Eg", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2Eg",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "2Eg", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "2Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Au",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1Eu",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Eu", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2Eu",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "2Eu", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "2Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/Cinfh#/character_functions/irrep_families",
  ("vector_series") := [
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
      ("level") := "Ag",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "1",
      ("level") := "1Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "2",
      ("level") := "1Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "1Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "1Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "1",
      ("level") := "2Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "2",
      ("level") := "2Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "2Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "2Eg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "Au",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "1",
      ("level") := "1Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "2",
      ("level") := "1Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "1Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "1Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "1",
      ("level") := "2Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("index") := "2",
      ("level") := "2Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "2Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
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
      ("level") := "2Eu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 19, ("1,3") := 0, ("2,1") := 0, ("2,2") := 35, ("3,1") := 0 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 19, ("2,2") := 35, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 0, ("1,3") := 20, ("2,1") := 0, ("2,2") := 35, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 2, 3, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 3, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 3, 0, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 39, ("1,3") := 0, ("2,1") := 0, ("2,2") := 74, ("3,1") := 0 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 39, ("2,2") := 74, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 16, ("1,2") := 0, ("1,3") := 47, ("2,1") := 0, ("2,2") := 74, ("3,1") := 47 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 5, 4, 7, 5, 3, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 5, 4, 3, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 5, 0, 7, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 5, 0, 7, 0, 3 ] )
      )
    )
  ]
);
