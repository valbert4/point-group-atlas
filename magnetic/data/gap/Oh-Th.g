# Oh-Th (O_h(T_h)): data/json/Oh-Th.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "2Eg", "Tg", "Au", "1Eu", "2Eu", "Tu" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "Ag",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1Eg",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "2Eg",
        ("couplings") := [
          rec(
            ("c") := "2Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Tg",
        ("couplings") := [
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("c") := "1Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "2Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("c") := "Tu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1Eg",
        ("couplings") := [
          rec(
            ("c") := "2Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "2Eg",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Tg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "1Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("c") := "2Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "2Eg",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Tg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "2Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "1Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Tg",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "1Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "2Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/21/couplings/3",
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 2,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/21/couplings/4",
            ("separation") := "exchange-antisymmetric"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Tu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 3, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 3, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "1Eu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "2Eu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/25/couplings/3",
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("c") := "Tu",
            ("kappa") := 2,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/25/couplings/4",
            ("separation") := "exchange-antisymmetric"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "2Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1Eu",
        ("couplings") := [
          rec(
            ("c") := "2Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eu",
        ("b") := "2Eu",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2Eu",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 3 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "Tu",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "1Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "2Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/35/couplings/3",
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 2,
            ("phase") := "1",
            ("pointer") := "rotation/Th#/clebsch_gordan/products/35/couplings/4",
            ("separation") := "exchange-antisymmetric"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1, 1, 1 ],
      [ 1, E(3), -1+-1*E(3), 1, 1, -1+-1*E(3), E(3), 1 ],
      [ 1, -1+-1*E(3), E(3), 1, 1, E(3), -1+-1*E(3), 1 ],
      [ 3, 0, 0, -1, 3, 0, 0, -1 ],
      [ 1, 1, 1, 1, -1, -1, -1, -1 ],
      [ 1, E(3), -1+-1*E(3), 1, -1, 1+E(3), -1*E(3), -1 ],
      [ 1, -1+-1*E(3), E(3), 1, -1, -1*E(3), 1+E(3), -1 ],
      [ 3, 0, 0, -1, -3, 0, 0, 1 ]
    ],
    ("classes") := [ [ "E" ], [ "C3" ], [ "C32" ], [ "C2" ], [ "i" ], [ "S6" ], [ "S65" ], [ "sh" ] ],
    ("rows") := [ [ "Ag" ], [ "1Eg" ], [ "2Eg" ], [ "Tg" ], [ "Au" ], [ "1Eu" ], [ "2Eu" ], [ "Tu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Ag"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1Eg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2Eg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1, 0 ], [ 1, 0, 0 ], [ 0, 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Tg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Au"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1Eu"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2Eu"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1, 0 ], [ 1, 0, 0 ], [ 0, 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Tu"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n30" ),
  ("fusion") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "2Eg", "Tg", "Au", "1Eu", "2Eu", "Tu" ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "Ag",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1Eg",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "2Eg",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Tg",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "2Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1Eg",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "2Eg",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Tg",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "2Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "2Eg",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Tg",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "2Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eg",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Tg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "Tu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2Eu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tu", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1Eu",
        ("terms") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eu",
        ("b") := "2Eu",
        ("terms") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2Eu",
        ("b") := "Tu",
        ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "Tu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/Oh#",
    ("H") := "rotation/Th#",
    ("abstract_type") := "rotation/Oh#/group/abstract_type",
    ("allowed_properties") := [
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
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "C_i1'" ),
    ("gap_smallgroup_id") := "rotation/Oh#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "m-3m'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/O#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Td#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Oh#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Oh#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n30",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "O_h1'" ),
    ("preimage") := "magnetic-double/2Oh-Th#",
    ("symbol") := "O_h(T_h)",
    ("symmetry_number") := "rotation/Oh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Oh#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "Ag",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "1Eg",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2Eg",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "3" ) ], ("degree") := 3 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 3 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("conjugator") := "rotation/Th#/subduction_unitary/levels/0/chain/image/conjugator",
        ("corepresentation") := "Tg",
        ("dim") := 3,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 3 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := E(4), ("generator") := 4 ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/Th#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          ("numerator") := "rotation/Th#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        ),
        ("ring") := "rotation/T#/invariants"
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "Au",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "1Eu",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "6" ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 6 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "2Eu",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "6" ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 6 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("conjugator") := "rotation/Th#/subduction_unitary/levels/1/chain/image/conjugator",
        ("corepresentation") := "Tu",
        ("dim") := 3,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
          rec(
            ("components") := [ rec( ("e") := 2, ("generator") := 3 ), rec( ("e") := -15, ("generator") := 4 ) ],
            ("degree") := 6
          ),
          rec( ("components") := [ rec( ("e") := E(4), ("generator") := 4 ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/Th#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          ("numerator") := "rotation/Th#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        ),
        ("ring") := "rotation/Th#/invariants"
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/4/A1g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/4/A1g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/0/A2g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/1/A2g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/2/A2g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/3/A2g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/4/A2g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/0/A2g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/1/A2g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/2/A2g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/g/table/3/A2g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Oh#/subduction_o3/parities/u/table/4/A2g"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/O#/invariants",
      ("axial_odd") := "rotation/Td#/invariants",
      ("polar_even") := "rotation/Oh#/invariants",
      ("polar_odd") := "rotation/Oh#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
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
          ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
        ),
        "rotation/Oh#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/Oh#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/Oh#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,0,1;0,2,1") := -1,
                ("0,0,1;2,0,1") := 1,
                ("0,1,0;0,1,2") := 1,
                ("0,1,0;2,1,0") := -1,
                ("1,0,0;1,0,2") := -1,
                ("1,0,0;1,2,0") := 1
              )
            ]
          ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Oh#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,1,2;0,1,0") := -1,
                ("0,2,1;0,0,1") := 1,
                ("1,0,2;1,0,0") := 1,
                ("1,2,0;1,0,0") := -1,
                ("2,0,1;0,0,1") := -1,
                ("2,1,0;0,1,0") := 1
              )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/Oh#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/Oh#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Oh#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/Oh#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/Oh#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/Oh#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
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
            ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
          ),
          "rotation/Oh#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Oh#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/Oh#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,0,1;0,2,1") := -1,
                ("0,0,1;2,0,1") := 1,
                ("0,1,0;0,1,2") := 1,
                ("0,1,0;2,1,0") := -1,
                ("1,0,0;1,0,2") := -1,
                ("1,0,0;1,2,0") := 1
              )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1, ("1,1,0;0,0,1") := 1 ) ]
          ),
          "rotation/Oh#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,1,2;0,1,0") := -1,
                ("0,2,1;0,0,1") := 1,
                ("1,0,2;1,0,0") := 1,
                ("1,2,0;1,0,0") := -1,
                ("2,0,1;0,0,1") := -1,
                ("2,1,0;0,1,0") := 1
              )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/Td#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/Td#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/Oh-Th.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Ag",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2Eg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "Tg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 0, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 1, 0, 2 ] )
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
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2Eu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "Tu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 0, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 1, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 0, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 0, 0, 1, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 3 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 2 ),
            rec( ("irrep") := "T1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 4 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 12,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 0, 6, 0, 11 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 0, 6, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 9, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 4, 0, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 3, 0, 3, 0, 5, 0, 4, 0, 4, 0, 4, 0, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 0, 4, 0, 4, 0, 4, 0, 5, 0, 3, 0, 3 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 0, 5, 0, 3, 0, 5, 0, 4, 0, 4 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 0, 4, 0, 4, 0, 5, 0, 3, 0, 5, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "Tg",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2g", ("multiplicity") := 2 )
      ]
    ),
    rec(
      ("corepresentation") := "Tu",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2g", ("multiplicity") := 2 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/Oh#/orbifold",
    ("H") := "rotation/Th#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/O#/orbifold",
      ("axial_odd") := "rotation/Td#/orbifold",
      ("polar_even") := "rotation/Oh#/orbifold",
      ("polar_odd") := "rotation/Oh#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/Oh#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 1, 2, 3, 4, 5, 6 ], ("sign") := -1 ),
    rec( ("class") := "C3", ("elements") := [ 7, 8, 9, 10, 11, 12, 13, 14 ], ("sign") := 1 ),
    rec( ("class") := "C23", ("elements") := [ 15, 16, 17 ], ("sign") := 1 ),
    rec( ("class") := "C26", ("elements") := [ 18, 19, 20, 21, 22, 23 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 24 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 25, 26, 27, 28, 29, 30 ], ("sign") := -1 ),
    rec(
      ("class") := "S6",
      ("elements") := [ 31, 32, 33, 34, 35, 36, 37, 38 ],
      ("sign") := 1
    ),
    rec( ("class") := "sh", ("elements") := [ 39, 40, 41 ], ("sign") := 1 ),
    rec( ("class") := "sd", ("elements") := [ 42, 43, 44, 45, 46, 47 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ag",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1g",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Ag",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2g",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1Eg",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2Eg",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Eg",
      ("terms") := [
        rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Tg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := 1, ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "T1g",
      ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Tg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := E(4), ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "T2g",
      ("terms") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Au",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A1u",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Au",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2u",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1Eu",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2Eu",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Eu",
      ("terms") := [
        rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eu", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Tu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := 1, ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "T1u",
      ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Tu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := E(4), ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "T2u",
      ("terms") := [ rec( ("corepresentation") := "Tu", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 61,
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
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -1 ), rec( ("e") := -1, ("m") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 3 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 0 ),
                rec( ("e") := E(4), ("m") := 2 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 0 ),
                rec( ("e") := E(4), ("m") := 2 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -1 ), rec( ("e") := 1, ("m") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -3, ("m") := -1 ),
                rec( ("e") := 3, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 3, 1 ] ),
                rec( ("m") := 1, ("q") := [ 3, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 3 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 5, 1 ] ),
                rec( ("m") := 1, ("q") := [ -5, 1 ] ),
                rec( ("m") := 3, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -3 ),
                rec( ("e") := 5, ("m") := -1 ),
                rec( ("e") := 5, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -2, ("q") := [ 1, 1 ] ), rec( ("m") := 2, ("q") := [ 1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := 14, ("m") := 0 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := 4+8*E(3), ("m") := -2 ),
                rec( ("e") := -10, ("m") := 0 ),
                rec( ("e") := 4+8*E(3), ("m") := 2 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -4+-8*E(3), ("m") := -2 ),
                rec( ("e") := -10, ("m") := 0 ),
                rec( ("e") := -4+-8*E(3), ("m") := 2 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 7, 1 ] ),
                rec( ("m") := 1, ("q") := [ 7, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -7, ("m") := -1 ),
                rec( ("e") := 7, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -4, ("q") := [ 1, 1 ] ), rec( ("m") := 4, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -1, ("m") := -1 ),
                rec( ("e") := -1, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -3, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 1, 1 ] ),
                rec( ("m") := 1, ("q") := [ -1, 1 ] ),
                rec( ("m") := 3, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -4 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 2 ),
                rec( ("e") := -1*E(4), ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -4 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 2 ),
                rec( ("e") := -1*E(4), ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := 15, ("m") := -1 ),
                rec( ("e") := -15, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -4 ),
                rec( ("e") := 54, ("m") := 0 ),
                rec( ("e") := 5, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := -29, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := 14, ("m") := 1 ),
                rec( ("e") := 29, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 29, 1 ] ),
                rec( ("m") := -1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 3, ("q") := [ 29, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -4 ),
                rec( ("e") := 14, ("m") := 0 ),
                rec( ("e") := -3, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 3, 1 ] ),
                rec( ("m") := -1, ("q") := [ -14, 1 ] ),
                rec( ("m") := 1, ("q") := [ 14, 1 ] ),
                rec( ("m") := 3, ("q") := [ -3, 1 ] ),
                rec( ("m") := 5, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := -3, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := -14, ("m") := 1 ),
                rec( ("e") := -3, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -2, ("q") := [ 1, 1 ] ), rec( ("m") := 2, ("q") := [ 1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -2, ("m") := 0 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ -33, 1 ] ),
                rec( ("m") := 2, ("q") := [ -33, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -6 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -4 ),
                rec( ("e") := 15*E(4), ("m") := -2 ),
                rec( ("e") := 56*E(12)+-28*E(12)^3, ("m") := 0 ),
                rec( ("e") := 15*E(4), ("m") := 2 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 4 ),
                rec( ("e") := E(4), ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -6 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -4 ),
                rec( ("e") := 15*E(4), ("m") := -2 ),
                rec( ("e") := -56*E(12)+28*E(12)^3, ("m") := 0 ),
                rec( ("e") := 15*E(4), ("m") := 2 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 4 ),
                rec( ("e") := E(4), ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 5, 1 ] ),
                rec( ("m") := -1, ("q") := [ -6, 1 ] ),
                rec( ("m") := 1, ("q") := [ -6, 1 ] ),
                rec( ("m") := 3, ("q") := [ 5, 1 ] ),
                rec( ("m") := 5, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -5 ),
                rec( ("e") := 5, ("m") := -3 ),
                rec( ("e") := 6, ("m") := -1 ),
                rec( ("e") := -6, ("m") := 1 ),
                rec( ("e") := -5, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -4, ("q") := [ 1, 1 ] ), rec( ("m") := 4, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := 11, ("m") := -1 ),
                rec( ("e") := 11, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 1, 1 ] ),
                rec( ("m") := -1, ("q") := [ 11, 1 ] ),
                rec( ("m") := 1, ("q") := [ -11, 1 ] ),
                rec( ("m") := 5, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 3, ("m") := -6 ),
                rec( ("e") := 55, ("m") := -2 ),
                rec( ("e") := -55, ("m") := 2 ),
                rec( ("e") := -3, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 3, ("m") := -5 ),
                rec( ("e") := -17, ("m") := -3 ),
                rec( ("e") := -18, ("m") := -1 ),
                rec( ("e") := -18, ("m") := 1 ),
                rec( ("e") := -17, ("m") := 3 ),
                rec( ("e") := 3, ("m") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -5, ("q") := [ 3, 1 ] ),
                rec( ("m") := -3, ("q") := [ 17, 1 ] ),
                rec( ("m") := -1, ("q") := [ -18, 1 ] ),
                rec( ("m") := 1, ("q") := [ 18, 1 ] ),
                rec( ("m") := 3, ("q") := [ -17, 1 ] ),
                rec( ("m") := 5, ("q") := [ -3, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -6 ),
                rec( ("e") := 27, ("m") := -2 ),
                rec( ("e") := -27, ("m") := 2 ),
                rec( ("e") := 1, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := 13, ("m") := -2 ),
                rec( ("e") := -13, ("m") := 2 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := 4+8*E(3), ("m") := -4 ),
                rec( ("e") := -11, ("m") := -2 ),
                rec( ("e") := 11, ("m") := 2 ),
                rec( ("e") := -4+-8*E(3), ("m") := 4 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -4+-8*E(3), ("m") := -4 ),
                rec( ("e") := -11, ("m") := -2 ),
                rec( ("e") := 11, ("m") := 2 ),
                rec( ("e") := 4+8*E(3), ("m") := 4 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 14, ("m") := -3 ),
                rec( ("e") := -49, ("m") := -1 ),
                rec( ("e") := 49, ("m") := 1 ),
                rec( ("e") := -14, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 14, 1 ] ),
                rec( ("m") := -1, ("q") := [ 49, 1 ] ),
                rec( ("m") := 1, ("q") := [ 49, 1 ] ),
                rec( ("m") := 3, ("q") := [ 14, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 7, ("m") := -4 ),
                rec( ("e") := 50, ("m") := 0 ),
                rec( ("e") := 7, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := -107, ("m") := -5 ),
                rec( ("e") := 121, ("m") := -3 ),
                rec( ("e") := 165, ("m") := -1 ),
                rec( ("e") := -165, ("m") := 1 ),
                rec( ("e") := -121, ("m") := 3 ),
                rec( ("e") := 107, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ 107, 1 ] ),
                rec( ("m") := -3, ("q") := [ 121, 1 ] ),
                rec( ("m") := -1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 3, ("q") := [ 121, 1 ] ),
                rec( ("m") := 5, ("q") := [ 107, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -25, ("m") := -4 ),
                rec( ("e") := 66, ("m") := 0 ),
                rec( ("e") := -25, ("m") := 4 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ -26, 1 ] ),
                rec( ("m") := -1, ("q") := [ 39, 1 ] ),
                rec( ("m") := 1, ("q") := [ -39, 1 ] ),
                rec( ("m") := 3, ("q") := [ 26, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := 26, ("m") := -3 ),
                rec( ("e") := 39, ("m") := -1 ),
                rec( ("e") := 39, ("m") := 1 ),
                rec( ("e") := 26, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ -65, 1 ] ),
                rec( ("m") := 2, ("q") := [ -65, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ 21, 1 ] ),
                rec( ("m") := -3, ("q") := [ 121, 1 ] ),
                rec( ("m") := -1, ("q") := [ 165, 1 ] ),
                rec( ("m") := 1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 3, ("q") := [ -121, 1 ] ),
                rec( ("m") := 5, ("q") := [ -21, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := 21, ("m") := -5 ),
                rec( ("e") := -121, ("m") := -3 ),
                rec( ("e") := 165, ("m") := -1 ),
                rec( ("e") := 165, ("m") := 1 ),
                rec( ("e") := -121, ("m") := 3 ),
                rec( ("e") := 21, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 5, 1 ] ),
                rec( ("m") := -2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 6, ("q") := [ 5, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 28, ("m") := -4 ),
                rec( ("e") := 198, ("m") := 0 ),
                rec( ("e") := 28, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -20, ("m") := -4 ),
                rec( ("e") := 64+128*E(3), ("m") := -2 ),
                rec( ("e") := -90, ("m") := 0 ),
                rec( ("e") := 64+128*E(3), ("m") := 2 ),
                rec( ("e") := -20, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 64+128*E(3), ("m") := -6 ),
                rec( ("e") := 364, ("m") := -4 ),
                rec( ("e") := -858, ("m") := 0 ),
                rec( ("e") := 364, ("m") := 4 ),
                rec( ("e") := 64+128*E(3), ("m") := 6 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -20, ("m") := -4 ),
                rec( ("e") := -64+-128*E(3), ("m") := -2 ),
                rec( ("e") := -90, ("m") := 0 ),
                rec( ("e") := -64+-128*E(3), ("m") := 2 ),
                rec( ("e") := -20, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -64+-128*E(3), ("m") := -6 ),
                rec( ("e") := 364, ("m") := -4 ),
                rec( ("e") := -858, ("m") := 0 ),
                rec( ("e") := 364, ("m") := 4 ),
                rec( ("e") := -64+-128*E(3), ("m") := 6 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ -42, 1 ] ),
                rec( ("m") := -1, ("q") := [ -55, 1 ] ),
                rec( ("m") := 1, ("q") := [ -55, 1 ] ),
                rec( ("m") := 3, ("q") := [ -42, 1 ] ),
                rec( ("m") := 7, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := -42, ("m") := -3 ),
                rec( ("e") := 55, ("m") := -1 ),
                rec( ("e") := -55, ("m") := 1 ),
                rec( ("e") := 42, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 3, 1 ] ),
                rec( ("m") := -4, ("q") := [ -70, 1 ] ),
                rec( ("m") := 4, ("q") := [ 70, 1 ] ),
                rec( ("m") := 8, ("q") := [ -3, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 5, 1 ] ),
                rec( ("m") := -5, ("q") := [ 19, 1 ] ),
                rec( ("m") := -3, ("q") := [ -39, 1 ] ),
                rec( ("m") := -1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 3, ("q") := [ -39, 1 ] ),
                rec( ("m") := 5, ("q") := [ 19, 1 ] ),
                rec( ("m") := 7, ("q") := [ 5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -7 ),
                rec( ("e") := -19, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := -143, ("m") := -1 ),
                rec( ("e") := 143, ("m") := 1 ),
                rec( ("e") := 39, ("m") := 3 ),
                rec( ("e") := 19, ("m") := 5 ),
                rec( ("e") := -5, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ 78, 1 ] ),
                rec( ("m") := 4, ("q") := [ -78, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 14, ("m") := -3 ),
                rec( ("e") := -15, ("m") := -1 ),
                rec( ("e") := -15, ("m") := 1 ),
                rec( ("e") := 14, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 14, 1 ] ),
                rec( ("m") := -1, ("q") := [ 15, 1 ] ),
                rec( ("m") := 1, ("q") := [ -15, 1 ] ),
                rec( ("m") := 3, ("q") := [ -14, 1 ] ),
                rec( ("m") := 7, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -6 ),
                rec( ("e") := 49, ("m") := -2 ),
                rec( ("e") := -49, ("m") := 2 ),
                rec( ("e") := -5, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -7 ),
                rec( ("e") := -109, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := 143, ("m") := -1 ),
                rec( ("e") := 143, ("m") := 1 ),
                rec( ("e") := -39, ("m") := 3 ),
                rec( ("e") := -109, ("m") := 5 ),
                rec( ("e") := 5, ("m") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -7, ("q") := [ 5, 1 ] ),
                rec( ("m") := -5, ("q") := [ 109, 1 ] ),
                rec( ("m") := -3, ("q") := [ -39, 1 ] ),
                rec( ("m") := -1, ("q") := [ -143, 1 ] ),
                rec( ("m") := 1, ("q") := [ 143, 1 ] ),
                rec( ("m") := 3, ("q") := [ 39, 1 ] ),
                rec( ("m") := 5, ("q") := [ -109, 1 ] ),
                rec( ("m") := 7, ("q") := [ -5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -21, ("m") := -6 ),
                rec( ("e") := 143, ("m") := -2 ),
                rec( ("e") := -143, ("m") := 2 ),
                rec( ("e") := 21, ("m") := 6 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -34, 1 ] ),
                rec( ("m") := 4, ("q") := [ 34, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -3, ("m") := -2 ),
                rec( ("e") := 3, ("m") := 2 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -8 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := -6 ),
                rec( ("e") := 14*E(4), ("m") := -4 ),
                rec( ("e") := 52*E(12)+-26*E(12)^3, ("m") := -2 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("m") := 2 ),
                rec( ("e") := -14*E(4), ("m") := 4 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := 6 ),
                rec( ("e") := -1*E(4), ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "2Eu",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -8 ),
                rec( ("e") := -4*E(12)+2*E(12)^3, ("m") := -6 ),
                rec( ("e") := 14*E(4), ("m") := -4 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("m") := -2 ),
                rec( ("e") := 52*E(12)+-26*E(12)^3, ("m") := 2 ),
                rec( ("e") := -14*E(4), ("m") := 4 ),
                rec( ("e") := 4*E(12)+-2*E(12)^3, ("m") := 6 ),
                rec( ("e") := -1*E(4), ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -102, ("m") := -3 ),
                rec( ("e") := 153, ("m") := -1 ),
                rec( ("e") := -153, ("m") := 1 ),
                rec( ("e") := 102, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 102, 1 ] ),
                rec( ("m") := -1, ("q") := [ 153, 1 ] ),
                rec( ("m") := 1, ("q") := [ 153, 1 ] ),
                rec( ("m") := 3, ("q") := [ 102, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -9, ("m") := -8 ),
                rec( ("e") := 612, ("m") := -4 ),
                rec( ("e") := 2890, ("m") := 0 ),
                rec( ("e") := 612, ("m") := 4 ),
                rec( ("e") := -9, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 33, ("m") := -9 ),
                rec( ("e") := 4195, ("m") := -7 ),
                rec( ("e") := 38584, ("m") := -3 ),
                rec( ("e") := 51194, ("m") := -1 ),
                rec( ("e") := -51194, ("m") := 1 ),
                rec( ("e") := -38584, ("m") := 3 ),
                rec( ("e") := -4195, ("m") := 7 ),
                rec( ("e") := -33, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 33, 1 ] ),
                rec( ("m") := -7, ("q") := [ -4195, 1 ] ),
                rec( ("m") := -3, ("q") := [ -38584, 1 ] ),
                rec( ("m") := -1, ("q") := [ 51194, 1 ] ),
                rec( ("m") := 1, ("q") := [ 51194, 1 ] ),
                rec( ("m") := 3, ("q") := [ -38584, 1 ] ),
                rec( ("m") := 7, ("q") := [ -4195, 1 ] ),
                rec( ("m") := 9, ("q") := [ 33, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 48, ("m") := -8 ),
                rec( ("e") := 931, ("m") := -4 ),
                rec( ("e") := -1430, ("m") := 0 ),
                rec( ("e") := 931, ("m") := 4 ),
                rec( ("e") := 48, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1u", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -41, ("m") := -7 ),
                rec( ("e") := 292, ("m") := -5 ),
                rec( ("e") := 364, ("m") := -3 ),
                rec( ("e") := 286, ("m") := -1 ),
                rec( ("e") := -286, ("m") := 1 ),
                rec( ("e") := -364, ("m") := 3 ),
                rec( ("e") := -292, ("m") := 5 ),
                rec( ("e") := 41, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -7, ("q") := [ 41, 1 ] ),
                rec( ("m") := -5, ("q") := [ 292, 1 ] ),
                rec( ("m") := -3, ("q") := [ -364, 1 ] ),
                rec( ("m") := -1, ("q") := [ 286, 1 ] ),
                rec( ("m") := 1, ("q") := [ 286, 1 ] ),
                rec( ("m") := 3, ("q") := [ -364, 1 ] ),
                rec( ("m") := 5, ("q") := [ 292, 1 ] ),
                rec( ("m") := 7, ("q") := [ 41, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -8 ),
                rec( ("e") := -84, ("m") := -4 ),
                rec( ("e") := 286, ("m") := 0 ),
                rec( ("e") := -84, ("m") := 4 ),
                rec( ("e") := 5, ("m") := 8 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ -15, 1 ] ),
                rec( ("m") := -3, ("q") := [ 77, 1 ] ),
                rec( ("m") := -1, ("q") := [ -165, 1 ] ),
                rec( ("m") := 1, ("q") := [ 165, 1 ] ),
                rec( ("m") := 3, ("q") := [ -77, 1 ] ),
                rec( ("m") := 5, ("q") := [ 15, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -15, ("m") := -5 ),
                rec( ("e") := -77, ("m") := -3 ),
                rec( ("e") := -165, ("m") := -1 ),
                rec( ("e") := -165, ("m") := 1 ),
                rec( ("e") := -77, ("m") := 3 ),
                rec( ("e") := -15, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ 63, 1 ] ),
                rec( ("m") := 2, ("q") := [ 63, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Tu",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2u", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -7, ("q") := [ 167, 1 ] ),
                rec( ("m") := -5, ("q") := [ 820, 1 ] ),
                rec( ("m") := -3, ("q") := [ -1092, 1 ] ),
                rec( ("m") := -1, ("q") := [ -2002, 1 ] ),
                rec( ("m") := 1, ("q") := [ 2002, 1 ] ),
                rec( ("m") := 3, ("q") := [ 1092, 1 ] ),
                rec( ("m") := 5, ("q") := [ -820, 1 ] ),
                rec( ("m") := 7, ("q") := [ -167, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -167, ("m") := -7 ),
                rec( ("e") := 820, ("m") := -5 ),
                rec( ("e") := 1092, ("m") := -3 ),
                rec( ("e") := -2002, ("m") := -1 ),
                rec( ("e") := -2002, ("m") := 1 ),
                rec( ("e") := 1092, ("m") := 3 ),
                rec( ("e") := 820, ("m") := 5 ),
                rec( ("e") := -167, ("m") := 7 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 21, 1 ] ),
                rec( ("m") := -2, ("q") := [ -13, 1 ] ),
                rec( ("m") := 2, ("q") := [ -13, 1 ] ),
                rec( ("m") := 6, ("q") := [ 21, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 12, ("m") := -4 ),
                rec( ("e") := -26, ("m") := 0 ),
                rec( ("e") := 12, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ -19, 1 ] ),
                rec( ("m") := -2, ("q") := [ -494, 1 ] ),
                rec( ("m") := 2, ("q") := [ -494, 1 ] ),
                rec( ("m") := 6, ("q") := [ -19, 1 ] ),
                rec( ("m") := 10, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -10 ),
                rec( ("e") := 5*E(4), ("m") := -6 ),
                rec( ("e") := 160*E(12)+-80*E(12)^3, ("m") := -4 ),
                rec( ("e") := 250*E(4), ("m") := -2 ),
                rec( ("e") := 704*E(12)+-352*E(12)^3, ("m") := 0 ),
                rec( ("e") := 250*E(4), ("m") := 2 ),
                rec( ("e") := 160*E(12)+-80*E(12)^3, ("m") := 4 ),
                rec( ("e") := 5*E(4), ("m") := 6 ),
                rec( ("e") := E(4), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("m") := -10 ),
                rec( ("e") := 394, ("m") := -8 ),
                rec( ("e") := 1581+3162*E(3), ("m") := -6 ),
                rec( ("e") := -4488, ("m") := -4 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := -2 ),
                rec( ("e") := 9724, ("m") := 0 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := 2 ),
                rec( ("e") := -4488, ("m") := 4 ),
                rec( ("e") := 1581+3162*E(3), ("m") := 6 ),
                rec( ("e") := 394, ("m") := 8 ),
                rec( ("e") := 1+2*E(3), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -10 ),
                rec( ("e") := 5*E(4), ("m") := -6 ),
                rec( ("e") := -160*E(12)+80*E(12)^3, ("m") := -4 ),
                rec( ("e") := 250*E(4), ("m") := -2 ),
                rec( ("e") := -704*E(12)+352*E(12)^3, ("m") := 0 ),
                rec( ("e") := 250*E(4), ("m") := 2 ),
                rec( ("e") := -160*E(12)+80*E(12)^3, ("m") := 4 ),
                rec( ("e") := 5*E(4), ("m") := 6 ),
                rec( ("e") := E(4), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "2Eg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("m") := -10 ),
                rec( ("e") := -394, ("m") := -8 ),
                rec( ("e") := 1581+3162*E(3), ("m") := -6 ),
                rec( ("e") := 4488, ("m") := -4 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := -2 ),
                rec( ("e") := -9724, ("m") := 0 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := 2 ),
                rec( ("e") := 4488, ("m") := 4 ),
                rec( ("e") := 1581+3162*E(3), ("m") := 6 ),
                rec( ("e") := -394, ("m") := 8 ),
                rec( ("e") := 1+2*E(3), ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -5, ("q") := [ -27, 1 ] ),
                rec( ("m") := -3, ("q") := [ 39, 1 ] ),
                rec( ("m") := -1, ("q") := [ -13, 1 ] ),
                rec( ("m") := 1, ("q") := [ -13, 1 ] ),
                rec( ("m") := 3, ("q") := [ 39, 1 ] ),
                rec( ("m") := 5, ("q") := [ -27, 1 ] ),
                rec( ("m") := 9, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -9 ),
                rec( ("e") := 27, ("m") := -5 ),
                rec( ("e") := 39, ("m") := -3 ),
                rec( ("e") := 13, ("m") := -1 ),
                rec( ("e") := -13, ("m") := 1 ),
                rec( ("e") := -39, ("m") := 3 ),
                rec( ("e") := -27, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -66, 1 ] ),
                rec( ("m") := 4, ("q") := [ 66, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T1g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 7, 1 ] ),
                rec( ("m") := -7, ("q") := [ 95, 1 ] ),
                rec( ("m") := -5, ("q") := [ 476, 1 ] ),
                rec( ("m") := -3, ("q") := [ 748, 1 ] ),
                rec( ("m") := -1, ("q") := [ -1326, 1 ] ),
                rec( ("m") := 1, ("q") := [ -1326, 1 ] ),
                rec( ("m") := 3, ("q") := [ 748, 1 ] ),
                rec( ("m") := 5, ("q") := [ 476, 1 ] ),
                rec( ("m") := 7, ("q") := [ 95, 1 ] ),
                rec( ("m") := 9, ("q") := [ 7, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("m") := -9 ),
                rec( ("e") := 95, ("m") := -7 ),
                rec( ("e") := -476, ("m") := -5 ),
                rec( ("e") := 748, ("m") := -3 ),
                rec( ("e") := 1326, ("m") := -1 ),
                rec( ("e") := -1326, ("m") := 1 ),
                rec( ("e") := -748, ("m") := 3 ),
                rec( ("e") := 476, ("m") := 5 ),
                rec( ("e") := -95, ("m") := 7 ),
                rec( ("e") := 7, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 11, 1 ] ),
                rec( ("m") := -4, ("q") := [ 34, 1 ] ),
                rec( ("m") := 4, ("q") := [ -34, 1 ] ),
                rec( ("m") := 8, ("q") := [ -11, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -114, ("m") := -3 ),
                rec( ("e") := -95, ("m") := -1 ),
                rec( ("e") := -95, ("m") := 1 ),
                rec( ("e") := -114, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 1, 1 ] ),
                rec( ("m") := -3, ("q") := [ 114, 1 ] ),
                rec( ("m") := -1, ("q") := [ -95, 1 ] ),
                rec( ("m") := 1, ("q") := [ 95, 1 ] ),
                rec( ("m") := 3, ("q") := [ -114, 1 ] ),
                rec( ("m") := 9, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -13, ("m") := -10 ),
                rec( ("e") := 513, ("m") := -6 ),
                rec( ("e") := 2622, ("m") := -2 ),
                rec( ("e") := -2622, ("m") := 2 ),
                rec( ("e") := -513, ("m") := 6 ),
                rec( ("e") := 13, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 91, ("m") := -9 ),
                rec( ("e") := 2399, ("m") := -7 ),
                rec( ("e") := -5576, ("m") := -3 ),
                rec( ("e") := 22542, ("m") := -1 ),
                rec( ("e") := 22542, ("m") := 1 ),
                rec( ("e") := -5576, ("m") := 3 ),
                rec( ("e") := 2399, ("m") := 7 ),
                rec( ("e") := 91, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 91, 1 ] ),
                rec( ("m") := -7, ("q") := [ -2399, 1 ] ),
                rec( ("m") := -3, ("q") := [ 5576, 1 ] ),
                rec( ("m") := -1, ("q") := [ 22542, 1 ] ),
                rec( ("m") := 1, ("q") := [ -22542, 1 ] ),
                rec( ("m") := 3, ("q") := [ -5576, 1 ] ),
                rec( ("m") := 7, ("q") := [ 2399, 1 ] ),
                rec( ("m") := 9, ("q") := [ -91, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 19, ("m") := -10 ),
                rec( ("e") := 2941, ("m") := -6 ),
                rec( ("e") := -3094, ("m") := -2 ),
                rec( ("e") := 3094, ("m") := 2 ),
                rec( ("e") := -2941, ("m") := 6 ),
                rec( ("e") := -19, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Tg",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "T2g", ("kappa") := 3 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -9 ),
                rec( ("e") := -35, ("m") := -7 ),
                rec( ("e") := 132, ("m") := -5 ),
                rec( ("e") := 20, ("m") := -3 ),
                rec( ("e") := 390, ("m") := -1 ),
                rec( ("e") := 390, ("m") := 1 ),
                rec( ("e") := 20, ("m") := 3 ),
                rec( ("e") := 132, ("m") := 5 ),
                rec( ("e") := -35, ("m") := 7 ),
                rec( ("e") := 5, ("m") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("m") := -9, ("q") := [ 5, 1 ] ),
                rec( ("m") := -7, ("q") := [ 35, 1 ] ),
                rec( ("m") := -5, ("q") := [ 132, 1 ] ),
                rec( ("m") := -3, ("q") := [ -20, 1 ] ),
                rec( ("m") := -1, ("q") := [ 390, 1 ] ),
                rec( ("m") := 1, ("q") := [ -390, 1 ] ),
                rec( ("m") := 3, ("q") := [ 20, 1 ] ),
                rec( ("m") := 5, ("q") := [ -132, 1 ] ),
                rec( ("m") := 7, ("q") := [ -35, 1 ] ),
                rec( ("m") := 9, ("q") := [ -5, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -10 ),
                rec( ("e") := -5, ("m") := -6 ),
                rec( ("e") := 650, ("m") := -2 ),
                rec( ("e") := -650, ("m") := 2 ),
                rec( ("e") := 5, ("m") := 6 ),
                rec( ("e") := -1, ("m") := 10 )
              ],
              ("mu") := 3
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/Oh#/subduction_basis",
    ("full_set") := "rotation/Oh#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Tg") := 0,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 1,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 1,
        ("1Eu") := 0,
        ("2Eg") := 1,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 1,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Tg") := 2,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 1,
        ("1Eu") := 0,
        ("2Eg") := 1,
        ("2Eu") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Tg") := 2,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 1,
        ("1Eu") := 0,
        ("2Eg") := 1,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 3,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 1,
        ("1Eu") := 0,
        ("2Eg") := 1,
        ("2Eu") := 0,
        ("Ag") := 2,
        ("Au") := 0,
        ("Tg") := 3,
        ("Tu") := 0
      )
    ],
    ("u") := [
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 1,
        ("Tg") := 0,
        ("Tu") := 0
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 0,
        ("Tu") := 1
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 1,
        ("2Eg") := 0,
        ("2Eu") := 1,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 0,
        ("Tu") := 1
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 0,
        ("2Eg") := 0,
        ("2Eu") := 0,
        ("Ag") := 0,
        ("Au") := 1,
        ("Tg") := 0,
        ("Tu") := 2
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 1,
        ("2Eg") := 0,
        ("2Eu") := 1,
        ("Ag") := 0,
        ("Au") := 1,
        ("Tg") := 0,
        ("Tu") := 2
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 1,
        ("2Eg") := 0,
        ("2Eu") := 1,
        ("Ag") := 0,
        ("Au") := 0,
        ("Tg") := 0,
        ("Tu") := 3
      ),
      rec(
        ("1Eg") := 0,
        ("1Eu") := 1,
        ("2Eg") := 0,
        ("2Eu") := 1,
        ("Ag") := 0,
        ("Au") := 2,
        ("Tg") := 0,
        ("Tu") := 3
      )
    ]
  ),
  ("subduction_o3") := "rotation/Th#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/Oh#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("record") := "rotation/D2#",
        ("symbol") := "D_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("record") := "rotation/C2h#",
        ("symbol") := "C_2h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("record") := "magnetic/S4-C2#",
        ("symbol") := "S_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n12",
        ("record") := "rotation/C2v#",
        ("symbol") := "C_2v"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("record") := "magnetic/C2h-S2#",
        ("symbol") := "C_2h(S_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n03" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("member") := 1, ("node") := "n04" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n06" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("record") := "rotation/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n06" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("record") := "magnetic/D4-D2#",
        ("symbol") := "D_4(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("record") := "magnetic/C4h-C2h#",
        ("symbol") := "C_4h(C_2h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n10" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("record") := "magnetic/C4v-C2v#",
        ("symbol") := "C_4v(C_2v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n12" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("record") := "rotation/D2h#",
        ("symbol") := "D_2h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("record") := "magnetic/D2d-D2#",
        ("symbol") := "D_2d(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("record") := "magnetic/D2h-C2h#",
        ("symbol") := "D_2h(C_2h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n10" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("record") := "magnetic/D2d-C2v#",
        ("symbol") := "D_2d(C_2v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n12" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n26",
        ("record") := "rotation/T#",
        ("symbol") := "T"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n27",
        ("record") := "magnetic/D3d-S6#",
        ("symbol") := "D_3d(S_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n17" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("record") := "magnetic/D4h-D2h#",
        ("symbol") := "D_4h(D_2h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n22" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("record") := "magnetic/O-T#",
        ("symbol") := "O(T)",
        ("unitary") := rec( ("member") := 0, ("node") := "n26" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n30",
        ("record") := "rotation/Th#",
        ("symbol") := "T_h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("record") := "magnetic/Td-T#",
        ("symbol") := "T_d(T)",
        ("unitary") := rec( ("member") := 0, ("node") := "n26" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("record") := "magnetic/Oh-Th#",
        ("symbol") := "O_h(T_h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n30" )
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
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2Eg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Tg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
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
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2Eu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Tu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tu", ("multiplicity") := 3 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/Th#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Ag",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1Eg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2Eg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Tg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Au",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1Eu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 1, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 3, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2Eu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Tu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 13, ("2,1") := 8, ("2,2") := 17, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 17, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 17, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 21, ("1,3") := 0, ("2,1") := 0, ("2,2") := 43, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 21,
            ("1,3") := 34,
            ("2,1") := 21,
            ("2,2") := 43,
            ("3,1") := 34
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 21, ("2,2") := 43, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 0, ("1,3") := 29, ("2,1") := 0, ("2,2") := 43, ("3,1") := 29 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 3, 2, 6, 3, 6, 2, 3 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 3, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 3, 0, 3, 0, 5, 0, 4, 0, 4, 0, 4, 0, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 3, 0, 3, 0, 5, 0, 4, 0, 4, 0, 4, 0, 2 ]
        )
      )
    )
  ]
);
