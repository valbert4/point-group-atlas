# 2Cinfh-1p (2C_infh1'): data/json/2Cinfh-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_components") := [
    rec(
      ("component") := "Cphi",
      ("inverse") := rec( ("component") := "Cphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    ),
    rec(
      ("component") := "iCphi",
      ("inverse") := rec( ("component") := "iCphi", ("t_multiplier") := -1, ("t_offset") := [ 1, 1 ] ),
      ("square") := rec( ("component") := "Cphi", ("t_multiplier") := 2, ("t_offset") := [ 1, 1 ] )
    )
  ],
  ("class_space") := "double/2Cinfh#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "Au", "1Eu", "1Ehg", "1Ehu" ],
    ("group") := "2C_infh1'",
    ("kind") := "family-law",
    ("products") := [
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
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
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Ehg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "Ag" ),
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
            ("c") := rec( ("corepresentation") := "Ag" ),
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
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "Au" ),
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
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "Au" ),
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eu", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m > n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m-n" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m == n",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := rec( ("corepresentation") := "Ag" ),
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
            ("c") := rec( ("corepresentation") := "Ag" ),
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
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "2n" ),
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
        ("a") := rec( ("corepresentation") := "1Ehu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m < n",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "n-m" ),
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := rec( ("corepresentation") := "1Eg", ("index") := "m+n" ),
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
      "A_g (x) 1E_n,g 2E_n,g, a vector and a spinor factor: 1E_n,g 2E_n,g |1> = e1 f1, |2> = e1 f2",
      "A_g (x) 1E_n,u 2E_n,u, a vector and a spinor factor: 1E_n,u 2E_n,u |1> = e1 f1, |2> = e1 f2",
      "1E_mg 2E_mg (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),g 2E_(m-n),g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2",
      "1E_mg 2E_mg (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),g 2E_(n-m),g |1> = e2 f1, |2> = e1 f2; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2",
      "1E_mg 2E_mg (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),u 2E_(m-n),u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2",
      "1E_mg 2E_mg (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),u 2E_(n-m),u |1> = e2 f1, |2> = e1 f2; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2",
      "A_u (x) 1E_n,g 2E_n,g, a vector and a spinor factor: 1E_n,u 2E_n,u |1> = e1 f1, |2> = e1 f2",
      "A_u (x) 1E_n,u 2E_n,u, a vector and a spinor factor: 1E_n,g 2E_n,g |1> = e1 f1, |2> = e1 f2",
      "1E_mu 2E_mu (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m > n: 1E_(m-n),u 2E_(m-n),u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2",
      "1E_mu 2E_mu (x) 1E_n,g 2E_n,g, a vector and a spinor factor, m < n: 1E_(n-m),u 2E_(n-m),u |1> = e2 f1, |2> = e1 f2; 1E_(m+n),u 2E_(m+n),u |1> = e1 f1, |2> = e2 f2",
      "1E_mu 2E_mu (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m > n: 1E_(m-n),g 2E_(m-n),g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2",
      "1E_mu 2E_mu (x) 1E_n,u 2E_n,u, a vector and a spinor factor, m < n: 1E_(n-m),g 2E_(n-m),g |1> = e2 f1, |2> = e1 f2; 1E_(m+n),g 2E_(m+n),g |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m == n: A_g (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,g 2E_n,g, two spinor factors, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m > n: 1E_(m-n)u 2E_(m-n)u |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m == n: A_u (kappa 1, row order) |1> = (e1 f2 - e2 f1)/sqrt2; A_u (kappa 2, row order) |1> = (i e1 f2 + i e2 f1)/sqrt2; 1E_2nu 2E_2nu |1> = e1 f1, |2> = e2 f2",
      "1E_m,g 2E_m,g (x) 1E_n,u 2E_n,u, two spinor factors, m < n: 1E_(n-m)u 2E_(n-m)u |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)u 2E_(m+n)u |1> = e1 f1, |2> = e2 f2",
      "1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m > n: 1E_(m-n)g 2E_(m-n)g |1> = e1 f2, |2> = -e2 f1; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2",
      "1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m == n: A_g (kappa 1, exchange-symmetric) |1> = (i e1 f2 + i e2 f1)/sqrt2; A_g (kappa 2, exchange-antisymmetric) |1> = (e1 f2 - e2 f1)/sqrt2; 1E_2ng 2E_2ng |1> = e1 f1, |2> = e2 f2",
      "1E_m,u 2E_m,u (x) 1E_n,u 2E_n,u, two spinor factors, m < n: 1E_(n-m)g 2E_(n-m)g |1> = e2 f1, |2> = -e1 f2; 1E_(m+n)g 2E_(m+n)g |1> = e1 f1, |2> = e2 f2"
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
        ("iCphi") := rec(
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
      ),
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
        ("iCphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := -2,
              ("harmonic") := rec( ("coefficient") := 2, ("constant") := 0, ("index_symbol") := "n" ),
              ("sin") := 0
            )
          ],
          ("var") := "psi"
        )
      )
    ],
    ("classes") := [
      rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] ),
      rec( ("component") := "iCphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 1 ] )
    ],
    ("rows") := [ [ "1Ehg", "2Ehg" ], [ "1Ehu", "2Ehu" ] ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("family") := "1Ehg", ("index") := "n", ("partner") := "2Ehg" ),
    rec( ("case") := "c", ("family") := "1Ehu", ("index") := "n", ("partner") := "2Ehu" )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always", "m == n", "m != n", "m > n", "m < n" ],
    ("corepresentations") := [ "Ag", "1Eg", "Au", "1Eu", "1Ehg", "1Ehu" ],
    ("index_grammar") := [ "m", "n", "m+n", "m-n", "n-m", "|m-n|", "2n" ],
    ("index_symbols") := rec( ("a") := "m", ("b") := "n", ("square") := "n" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehg", ("index") := "n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Ag" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehu", ("index") := "n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Ehg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehu", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Ehu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehu", ("index") := "n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "Au" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehg", ("index") := "n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehu", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Ehu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Eu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "always",
        ("terms") := [
          rec( ("corepresentation") := "1Ehg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Ehg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehg", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eu", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehg", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eu", ("index") := "2n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m != n",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("index") := "|m-n|", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eg", ("index") := "m+n", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := rec( ("corepresentation") := "1Ehu", ("index") := "m" ),
        ("b") := rec( ("corepresentation") := "1Ehu", ("index") := "n" ),
        ("condition") := "m == n",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Cinfh#",
    ("abstract_type") := "magnetic/Cinfh-1p#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/Cinfh-1p#",
    ("gap_smallgroup_id") := "double/2Cinfh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^dinf/m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_infh1'" ),
    ("symbol") := "2C_infh1'",
    ("symmetry_number") := "rotation/Cinfh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 )
      ],
      ("ring") := "double/2Cinfh#/invariants/binary"
    ),
    ("molien") := "double/2Cinfh#/invariants/molien",
    ("two_vectors") := "magnetic/Cinfh-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Cinfh-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "J even", "J odd", "J < 2n", "J >= 2n" ],
    ("families") := [
      rec(
        ("case") := "c",
        ("family") := "1Ehg",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 3 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 3 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ]
        )
      ),
      rec(
        ("case") := "c",
        ("family") := "1Ehu",
        ("from") := "1/2",
        ("index") := "n",
        ("kramers") := true,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "J even", ("count") := 1 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd", ("count") := 1 )
          ],
          ("magnetic") := [
            rec( ("condition") := "J even", ("count") := 0 ),
            rec( ("condition") := "J odd, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J odd, J >= 2n", ("count") := 3 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "J even, J < 2n", ("count") := 1 ),
            rec( ("condition") := "J even, J >= 2n", ("count") := 3 ),
            rec( ("condition") := "J odd", ("count") := 0 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/2Cinfh-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "Omega_g = 1/2",
        ("blocks") := [ "1Ehg", "2Ehg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "1Ehg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_g = 3/2",
        ("blocks") := [ "1Ehg", "2Ehg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "1Ehg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_g = 5/2",
        ("blocks") := [ "1Ehg", "2Ehg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "1Ehg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_g = 7/2",
        ("blocks") := [ "1Ehg", "2Ehg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "1Ehg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_u = 1/2",
        ("blocks") := [ "1Ehu", "2Ehu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "1/2",
        ("kramers") := true,
        ("level") := "1Ehu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_u = 3/2",
        ("blocks") := [ "1Ehu", "2Ehu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "3/2",
        ("kramers") := true,
        ("level") := "1Ehu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_u = 5/2",
        ("blocks") := [ "1Ehu", "2Ehu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "5/2",
        ("kramers") := true,
        ("level") := "1Ehu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("alias") := "Omega_u = 7/2",
        ("blocks") := [ "1Ehu", "2Ehu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("index") := "7/2",
        ("kramers") := true,
        ("level") := "1Ehu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1Eg", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1Eg", ("index") := "1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1Eg", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 6, 0, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 0, 6, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 0, 10, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 0, 8, 0, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 4, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2 ], ("numerator") := [ 0, 6, 0, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2 ], ("numerator") := [ 2, 0, 6, 0, 2 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "n", ("rank") := "J" )
  ),
  ("schema") := "point-group-atlas/magnetic-double/group-continuous/1",
  ("spin_orbitals") := "double/2Cinfh#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehg", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ],
    ("rule") := "D^(J,p) | 2C_infh1' = sum_{n=1/2..J} 1E_n,x 2E_n,x,  x = g if p=+1 else u",
    ("twoJ_max") := 13,
    ("u") := [
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 5/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 7/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 9/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 11/2, ("multiplicity") := 1 )
      ],
      [
        rec( ("corepresentation") := "1Ehu", ("index") := 1/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 3/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 5/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 7/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 9/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 11/2, ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := 13/2, ("multiplicity") := 1 )
      ]
    ]
  ),
  ("subgroup_classes") := rec(
    ("classes") := "magnetic/Cinfh-1p#/subgroup_classes",
    ("continuous") := [
      rec( ("preimage") := "double/2Cinf#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinf-1p#", ("sections") := [] ),
      rec( ("preimage") := "double/2Cinfh#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2Cinfh-Cinf#", ("sections") := [] )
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
      rec( ("preimage") := "double/2S2#", ("sections") := [ "double/S2#", "double/S2b#" ] ),
      rec( ("preimage") := "magnetic-double/2S2-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S2-C1#", ("sections") := [] ),
      rec( ("preimage") := "double/2S4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S4-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S4-C2#", ("sections") := [] ),
      rec( ("preimage") := "double/2S6#", ("sections") := [ "double/S6#", "double/S6b#" ] ),
      rec( ("preimage") := "magnetic-double/2S6-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S6-C3#", ("sections") := [] ),
      rec( ("preimage") := "double/2S8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S8-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S8-C4#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S10#",
        ("sections") := [ "double/S10#", "double/S10b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S10-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S10-C5#", ("sections") := [] ),
      rec( ("preimage") := "double/2S12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S12-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S12-C6#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S14#",
        ("sections") := [ "double/S14#", "double/S14b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S14-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S14-C7#", ("sections") := [] ),
      rec( ("preimage") := "double/2S16#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S16-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S16-C8#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S18#",
        ("sections") := [ "double/S18#", "double/S18b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S18-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S18-C9#", ("sections") := [] ),
      rec( ("preimage") := "double/2S20#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S20-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S20-C10#", ("sections") := [] ),
      rec(
        ("preimage") := "double/2S22#",
        ("sections") := [ "double/S22#", "double/S22b#" ]
      ),
      rec( ("preimage") := "magnetic-double/2S22-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S22-C11#", ("sections") := [] ),
      rec( ("preimage") := "double/2S24#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S24-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2S24-C12#", ("sections") := [] ),
      rec( ("preimage") := "double/2C1h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C1h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C1h-C1#",
        ("sections") := [ "magnetic-double/C1h-C1#" ]
      ),
      rec( ("preimage") := "double/2C2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2h-C2#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C2h-C1v#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C2h-S2#",
        ("sections") := [ "magnetic-double/C2h-S2#", "magnetic-double/C2h-S2b#" ]
      ),
      rec( ("preimage") := "double/2C3h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C3h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C3h-C3#",
        ("sections") := [ "magnetic-double/C3h-C3#" ]
      ),
      rec( ("preimage") := "double/2C4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-C4#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-C2h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C4h-S4#", ("sections") := [] ),
      rec( ("preimage") := "double/2C5h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C5h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C5h-C5#",
        ("sections") := [ "magnetic-double/C5h-C5#" ]
      ),
      rec( ("preimage") := "double/2C6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6h-C6#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C6h-C3h#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C6h-S6#",
        ("sections") := [ "magnetic-double/C6h-S6#", "magnetic-double/C6h-S6b#" ]
      ),
      rec( ("preimage") := "double/2C7h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C7h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C7h-C7#",
        ("sections") := [ "magnetic-double/C7h-C7#" ]
      ),
      rec( ("preimage") := "double/2C8h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-C8#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-C4h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C8h-S8#", ("sections") := [] ),
      rec( ("preimage") := "double/2C9h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C9h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C9h-C9#",
        ("sections") := [ "magnetic-double/C9h-C9#" ]
      ),
      rec( ("preimage") := "double/2C10h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10h-C10#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C10h-C5h#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C10h-S10#",
        ("sections") := [ "magnetic-double/C10h-S10#", "magnetic-double/C10h-S10b#" ]
      ),
      rec( ("preimage") := "double/2C11h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C11h-1p#", ("sections") := [] ),
      rec(
        ("preimage") := "magnetic-double/2C11h-C11#",
        ("sections") := [ "magnetic-double/C11h-C11#" ]
      ),
      rec( ("preimage") := "double/2C12h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-1p#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-C12#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-C6h#", ("sections") := [] ),
      rec( ("preimage") := "magnetic-double/2C12h-S12#", ("sections") := [] )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1Ehg",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Ehg", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehg", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1Ehu",
      ("index") := "n",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1Ehu", ("index") := "n", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Ehu", ("index") := "3n", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("index") := "2n", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2Cinfh#/character_functions/irrep_families",
  ("vector_corepresentations") := "magnetic/Cinfh-1p#/corepresentations",
  ("vector_products") := "magnetic/Cinfh-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 12, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "1Ehg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "1Ehg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "1Ehg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "1Ehg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 12, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1/2",
      ("level") := "1Ehu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3/2",
      ("level") := "1Ehu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "5/2",
      ("level") := "1Ehu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "7/2",
      ("level") := "1Ehu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 12, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 30, ("1,3") := 0, ("2,1") := 0, ("2,2") := 38, ("3,1") := 0 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 30, ("2,2") := 38, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 16, ("1,2") := 0, ("1,3") := 44, ("2,1") := 0, ("2,2") := 38, ("3,1") := 44 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 2, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 6, 4, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 0, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 0, 4 ] )
      )
    )
  ]
);
