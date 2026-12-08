# C12h-C6h (C_12h(C_6h)): data/json/C12h-C6h.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "Bg", "1E1g", "1E2g", "Au", "Bu", "1E1u", "1E2u" ],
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
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Bg",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1g",
        ("couplings") := [
          rec(
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E2g",
        ("couplings") := [
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("c") := "1E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Bg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 4,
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
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1g",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E2g",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 3,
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
            ("c") := "Au",
            ("kappa") := 4,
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
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1g",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E2g",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "1E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E2g",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 6,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "Au",
        ("couplings") := [
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Au",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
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
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "Bu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 4,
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
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1u",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/C6h#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E2u",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 6,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1, 1, 1 ],
      [ 2, -2, 2, -2, 2, -2, 2, -2 ],
      [ 2, 1, -1, -2, 2, -2, -1, 1 ],
      [ 2, -1, -1, 2, 2, 2, -1, -1 ],
      [ 1, 1, 1, 1, -1, -1, -1, -1 ],
      [ 2, -2, 2, -2, -2, 2, -2, 2 ],
      [ 2, 1, -1, -2, -2, 2, 1, -1 ],
      [ 2, -1, -1, 2, -2, -2, 1, 1 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "C6", "C65" ],
      [ "C3", "C32" ],
      [ "C2" ],
      [ "i" ],
      [ "sh" ],
      [ "S6", "S65" ],
      [ "S3", "S35" ]
    ],
    ("rows") := [
      [ "Ag" ],
      [ "Bg", "Bg" ],
      [ "1E1g", "2E1g" ],
      [ "1E2g", "2E2g" ],
      [ "Au" ],
      [ "Bu", "Bu" ],
      [ "1E1u", "2E1u" ],
      [ "1E2u", "2E2u" ]
    ]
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
      ("case") := "b",
      ("indicator") := -1,
      ("irrep") := "Bg"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1g", ("partner") := "2E1g" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E2g", ("partner") := "2E2g" ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "Au"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "b",
      ("indicator") := -1,
      ("irrep") := "Bu"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1u", ("partner") := "2E1u" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E2u", ("partner") := "2E2u" )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n13" ),
  ("fusion") := rec(
    ("corepresentations") := [ "Ag", "Bg", "1E1g", "1E2g", "Au", "Bu", "1E1u", "1E2u" ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "Ag",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Bg",
        ("terms") := [ rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1g",
        ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E2g",
        ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1u",
        ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E2u",
        ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Bg",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 4 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1g",
        ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E2g",
        ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 4 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1u",
        ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E2u",
        ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1g",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E2g",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1u",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E2u",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E2g",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1u",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E2u",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Au",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1u",
        ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E2u",
        ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "Bu",
        ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 4 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1u",
        ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E2u",
        ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1u",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E2u",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E2u",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/C12h#",
    ("H") := "rotation/C6h#",
    ("abstract_type") := "rotation/C12h#/group/abstract_type",
    ("allowed_properties") := [],
    ("antiunitary_character") := "Bg",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "C_infh1'" ),
    ("gap_smallgroup_id") := "rotation/C12h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "12'/m",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C12#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/S12#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C12h#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C12h#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n13",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "D_infh1'"
    ),
    ("preimage") := "magnetic-double/2C12h-C6h#",
    ("symbol") := "C_12h(C_6h)",
    ("symmetry_number") := "rotation/C12h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/C12h#/subduction_basis",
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
        ("case") := "b",
        ("complete") := true,
        ("corepresentation") := "Bg",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "2,0" ),
              rec( ("e") := 1, ("exponents") := "0,2" )
            ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "2,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,2", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 2,
            ("factor") := E(4)
          ),
          rec(
            ("components") := [ rec( ("e") := E(4), ("exponents") := "1,1" ) ],
            ("degree") := 2
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E1g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := E(12)+-1*E(12)^3, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "6,0" ),
              rec( ("e") := 1, ("exponents") := "0,6" )
            ],
            ("degree") := 6
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "6,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,6", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 6,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E2g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := -1*E(3), ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "3,0" ),
              rec( ("e") := 1, ("exponents") := "0,3" )
            ],
            ("degree") := 3
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "3,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,3", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 3,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] )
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
        ("case") := "b",
        ("complete") := true,
        ("corepresentation") := "Bu",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "2,0" ),
              rec( ("e") := 1, ("exponents") := "0,2" )
            ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "2,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,2", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 2,
            ("factor") := E(4)
          ),
          rec(
            ("components") := [ rec( ("e") := E(4), ("exponents") := "1,1" ) ],
            ("degree") := 2
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E1u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := E(12)+-1*E(12)^3, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "6,0" ),
              rec( ("e") := 1, ("exponents") := "0,6" )
            ],
            ("degree") := 6
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "6,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,6", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 6,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E2u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := -1*E(3), ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "6,0" ),
              rec( ("e") := 1, ("exponents") := "0,6" )
            ],
            ("degree") := 6
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "6,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,6", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 6,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/0/Bg"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/1/Bg"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/2/Bg"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/3/Bg"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/4/Bg"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/0/Bg"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/1/Bg"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/2/Bg"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/g/table/3/Bg"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C12h#/subduction_o3/parities/u/table/4/Bg"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/C12#/invariants",
      ("axial_odd") := "rotation/S12#/invariants",
      ("polar_even") := "rotation/C12h#/invariants",
      ("polar_odd") := "rotation/C12h#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/C12h#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/C12h#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/C12h#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 2 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/C12h#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/C12h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C12h#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/C12h-C6h.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Ag",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ag", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 12 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 12 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "b",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "Bg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 6, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E1g", "2E1g" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1g",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E2g", "2E2g" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E2g",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "Au",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ag", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 12 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 12 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "b",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "Bu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 6, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 3, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E1u", "2E1u" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1u",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E2u", "2E2u" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E2u",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 2 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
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
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 5 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 4, 0, 0, 0, 4, 0, 2, 0, 2, 0, 4 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 2, 0, 4, 0, 0, 0, 4, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 4, 0, 6, 0, 2, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 2, 0, 6, 0, 4, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 3 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E2g", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E3g", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E4g", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E5g", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 3, 0, 11, 0, 19 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 7, 0, 15, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 0, 14, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 0, 10, 0, 18 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 3, 0, 8, 0, 8, 0, 8, 0, 8, 0, 8, 0, 7 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 7, 0, 8, 0, 8, 0, 8, 0, 8, 0, 8, 0, 3 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 6, 0, 8, 0, 8, 0, 10, 0, 8, 0, 8, 0, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 8, 0, 8, 0, 10, 0, 8, 0, 8, 0, 6 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "Bg",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 3 )
      ]
    ),
    rec(
      ("corepresentation") := "1E1g",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E2g",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "Bu",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 3 )
      ]
    ),
    rec(
      ("corepresentation") := "1E1u",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E2u",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E4g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/C12h#/orbifold",
    ("H") := "rotation/C6h#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/C12#/orbifold",
      ("axial_odd") := "rotation/S12#/orbifold",
      ("polar_even") := "rotation/C12h#/orbifold",
      ("polar_odd") := "rotation/C12h#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/C12h#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C12", ("elements") := [ 1 ], ("sign") := -1 ),
    rec( ("class") := "C6", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 3 ], ("sign") := -1 ),
    rec( ("class") := "C3", ("elements") := [ 4 ], ("sign") := 1 ),
    rec( ("class") := "C125", ("elements") := [ 5 ], ("sign") := -1 ),
    rec( ("class") := "C2", ("elements") := [ 6 ], ("sign") := 1 ),
    rec( ("class") := "C127", ("elements") := [ 7 ], ("sign") := -1 ),
    rec( ("class") := "C32", ("elements") := [ 8 ], ("sign") := 1 ),
    rec( ("class") := "C43", ("elements") := [ 9 ], ("sign") := -1 ),
    rec( ("class") := "C65", ("elements") := [ 10 ], ("sign") := 1 ),
    rec( ("class") := "C1211", ("elements") := [ 11 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 12 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 13 ], ("sign") := 1 ),
    rec( ("class") := "S12", ("elements") := [ 14 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 15 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 16 ], ("sign") := -1 ),
    rec( ("class") := "S3", ("elements") := [ 17 ], ("sign") := 1 ),
    rec( ("class") := "S125", ("elements") := [ 18 ], ("sign") := -1 ),
    rec( ("class") := "S127", ("elements") := [ 19 ], ("sign") := -1 ),
    rec( ("class") := "S35", ("elements") := [ 20 ], ("sign") := 1 ),
    rec( ("class") := "S43", ("elements") := [ 21 ], ("sign") := -1 ),
    rec( ("class") := "S65", ("elements") := [ 22 ], ("sign") := 1 ),
    rec( ("class") := "S1211", ("elements") := [ 23 ], ("sign") := -1 )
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
      ("irrep") := "Ag",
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
      ("irrep") := "Bg",
      ("terms") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1g",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1g",
      ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E2g",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E2g",
      ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Bg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3g",
      ("terms") := [ rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E2g",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E4g",
      ("terms") := [ rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1g",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E5g",
      ("terms") := [ rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ) ]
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
      ("irrep") := "Au",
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
      ("irrep") := "Bu",
      ("terms") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1u",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1u",
      ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E2u",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E2u",
      ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "Bu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3u",
      ("terms") := [ rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E2u",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E4u",
      ("terms") := [ rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1u",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E5u",
      ("terms") := [ rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 71,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "Bu",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "Bg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "Bu",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "Bg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "Bu",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5u", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "Bg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5g", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := -8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Au",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bu", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Bu",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "Bu",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3u", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5u", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2u", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4u", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E2u",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4u", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := -8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Ag",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Bg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Bg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "Bg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(12), ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5g", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5g", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(12), ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := -2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E2g", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -10 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1+E(3), ("m") := 10 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := 4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E2g",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E4g", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1+-1*E(3), ("m") := -8 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/C12h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec(
        ("1E1g") := 0,
        ("1E1u") := 0,
        ("1E2g") := 0,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 1,
        ("1E1u") := 0,
        ("1E2g") := 0,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 1,
        ("1E1u") := 0,
        ("1E2g") := 1,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 1,
        ("1E1u") := 0,
        ("1E2g") := 1,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 1,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 1,
        ("1E1u") := 0,
        ("1E2g") := 2,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 1,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 2,
        ("1E1u") := 0,
        ("1E2g") := 2,
        ("1E2u") := 0,
        ("Ag") := 1,
        ("Au") := 0,
        ("Bg") := 1,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 2,
        ("1E1u") := 0,
        ("1E2g") := 2,
        ("1E2u") := 0,
        ("Ag") := 3,
        ("Au") := 0,
        ("Bg") := 1,
        ("Bu") := 0
      )
    ],
    ("u") := [
      rec(
        ("1E1g") := 0,
        ("1E1u") := 0,
        ("1E2g") := 0,
        ("1E2u") := 0,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 1,
        ("1E2g") := 0,
        ("1E2u") := 0,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 1,
        ("1E2g") := 0,
        ("1E2u") := 1,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 0
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 1,
        ("1E2g") := 0,
        ("1E2u") := 1,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 1
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 1,
        ("1E2g") := 0,
        ("1E2u") := 2,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 1
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 2,
        ("1E2g") := 0,
        ("1E2u") := 2,
        ("Ag") := 0,
        ("Au") := 1,
        ("Bg") := 0,
        ("Bu") := 1
      ),
      rec(
        ("1E1g") := 0,
        ("1E1u") := 2,
        ("1E2g") := 0,
        ("1E2u") := 2,
        ("Ag") := 0,
        ("Au") := 3,
        ("Bg") := 0,
        ("Bu") := 1
      )
    ]
  ),
  ("subduction_o3") := "rotation/C6h#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/C12h#/subgroup_lattice",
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
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("record") := "rotation/C2h#",
        ("symbol") := "C_2h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("record") := "magnetic/S4-C2#",
        ("symbol") := "S_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("record") := "rotation/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("record") := "rotation/C3h#",
        ("symbol") := "C_3h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("record") := "magnetic/C4h-C2h#",
        ("symbol") := "C_4h(C_2h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n06" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("record") := "magnetic/C12-C6#",
        ("symbol") := "C_12(C_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("record") := "rotation/C6h#",
        ("symbol") := "C_6h"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("record") := "magnetic/S12-C6#",
        ("symbol") := "S_12(C_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n08" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("record") := "magnetic/C12h-C6h#",
        ("symbol") := "C_12h(C_6h)",
        ("unitary") := rec( ("member") := 0, ("node") := "n13" )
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
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Bg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E2g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "Au",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Au", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "Bu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 3 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E2u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/C6h#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Ag",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
          ("counts") := rec( ("1,1") := 9, ("1,2") := 0, ("1,3") := 18, ("2,1") := 0, ("2,2") := 8, ("3,1") := 18 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Bg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 1, 3 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 18, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 14, ("2,1") := 4, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 18, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 18, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 2, 2, 2, 0, 2, 2, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 10, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 8, ("2,1") := 8, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 10, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 0, ("1,3") := 14, ("2,1") := 0, ("2,2") := 10, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E2g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 2, 0, 2, 2, 2, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Au",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
          ("counts") := rec( ("1,1") := 9, ("1,2") := 0, ("1,3") := 18, ("2,1") := 0, ("2,2") := 8, ("3,1") := 18 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "Bu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 6, 2, 0, 0, 0, 0, 1, 3 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 18, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 14, ("2,1") := 4, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 18, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 18, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 2, 2, 2, 0, 2, 2, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 10, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 8, ("2,1") := 8, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 10, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 0, ("1,3") := 14, ("2,1") := 0, ("2,2") := 10, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E2u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 2, 0, 2, 2, 2, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 0, ("2,1") := 0, ("2,2") := 38, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 12,
            ("1,3") := 30,
            ("2,1") := 12,
            ("2,2") := 38,
            ("3,1") := 30
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 12, ("2,2") := 38, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 18, ("2,1") := 0, ("2,2") := 38, ("3,1") := 18 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 2, 2, 2, 0, 0, 2, 2, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 3, 4, 0, 0, 4, 4, 6, 2, 2, 2, 2, 4, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 0, 0, 4, 0, 2, 0, 2, 0, 4 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 0, 0, 4, 0, 2, 0, 2, 0, 4 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 36, ("1,3") := 0, ("2,1") := 0, ("2,2") := 80, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 36,
            ("1,3") := 66,
            ("2,1") := 36,
            ("2,2") := 80,
            ("3,1") := 66
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 36, ("2,2") := 80, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 18, ("1,2") := 0, ("1,3") := 60, ("2,1") := 0, ("2,2") := 80, ("3,1") := 60 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 3, 3, 5, 3, 5, 3, 5, 5, 3, 5, 3, 5, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 3, 0, 8, 0, 8, 0, 8, 0, 8, 0, 8, 0, 7 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 3, 0, 8, 0, 8, 0, 8, 0, 8, 0, 8, 0, 7 ]
        )
      )
    )
  ]
);
