# 2Th-1p (2T_h1'): data/json/2Th-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "E",
      ("element_order") := 4,
      ("inverse_class") := "bE",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bE",
      ("element_order") := 4,
      ("inverse_class") := "E",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C3",
      ("element_order") := 12,
      ("inverse_class") := "bC32",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC3",
      ("element_order") := 12,
      ("inverse_class") := "C32",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C32",
      ("element_order") := 12,
      ("inverse_class") := "bC3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC32",
      ("element_order") := 12,
      ("inverse_class") := "C3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "C2",
      ("element_order") := 2,
      ("inverse_class") := "C2",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "i",
      ("element_order") := 4,
      ("inverse_class") := "bi",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bi",
      ("element_order") := 4,
      ("inverse_class") := "i",
      ("power_map") := "bE"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S6",
      ("element_order") := 12,
      ("inverse_class") := "bS65",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS6",
      ("element_order") := 12,
      ("inverse_class") := "S65",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S65",
      ("element_order") := 12,
      ("inverse_class") := "bS6",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS65",
      ("element_order") := 12,
      ("inverse_class") := "S6",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sh",
      ("element_order") := 2,
      ("inverse_class") := "sh",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "Tg", "Au", "1Eu", "Tu", "E1hg", "1G3hg", "E1hu", "1G3hu" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 4 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 3 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 4 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 3 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/18/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 6,
            ("c") := "E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/19/couplings/1",
            ("separation") := "row order"
          ),
          rec(
            ("N") := 3,
            ("c") := "1G3hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/21/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 6,
            ("c") := "E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/22/couplings/1",
            ("separation") := "row order"
          ),
          rec(
            ("N") := 3,
            ("c") := "1G3hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 4 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 3 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 4 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 3 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 6,
            ("c") := "E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1G3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "row order"
          ),
          rec(
            ("N") := 3,
            ("c") := "1G3hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/45/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 6,
            ("c") := "E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1G3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "row order"
          ),
          rec(
            ("N") := 3,
            ("c") := "1G3hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "Au",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("c") := "1Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "1G3hg",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "1Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(12), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "1Eu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "Au",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Au",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "1Eu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(12), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tu",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "Ag",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "Tg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Th#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("c") := "1Eg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Th#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1G3hu",
        ("b") := "1G3hu",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "1Eg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(12), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "Tg",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 2, -2, 1, -1, 0, 2, -2, 1, -1, 0 ],
      [ 4, -4, -1, 1, 0, 4, -4, -1, 1, 0 ],
      [ 2, -2, 1, -1, 0, -2, 2, -1, 1, 0 ],
      [ 4, -4, -1, 1, 0, -4, 4, 1, -1, 0 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C3", "C32" ],
      [ "bC3", "bC32" ],
      [ "C2" ],
      [ "i" ],
      [ "bi" ],
      [ "S6", "S65" ],
      [ "bS6", "bS65" ],
      [ "sh" ]
    ],
    ("rows") := [ [ "E1hg" ], [ "1G3hg", "2G3hg" ], [ "E1hu" ], [ "1G3hu", "2G3hu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2Th#/clebsch_gordan/products/48/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hg"
    ),
    rec( ("case") := "c", ("irrep") := "1G3hg", ("partner") := "2G3hg" ),
    rec(
      ("N") := "double/2Th#/clebsch_gordan/products/63/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hu"
    ),
    rec( ("case") := "c", ("irrep") := "1G3hu", ("partner") := "2G3hu" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "Ag", "1Eg", "Tg", "Au", "1Eu", "Tu", "E1hg", "1G3hg", "E1hu", "1G3hu" ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1G3hg",
        ("terms") := [ rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1G3hu",
        ("terms") := [ rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eg",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tg",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1G3hg",
        ("terms") := [ rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1G3hu",
        ("terms") := [ rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1Eu",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hu", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Tu",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3hg", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tu", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "1G3hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 4 )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tu", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1G3hg",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tu", ("multiplicity") := 4 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1G3hu",
        ("b") := "1G3hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "Tg", ("multiplicity") := 4 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Th#",
    ("abstract_type") := "Z_2 x (((Z_4 x Z_2) : Z_2) : Z_3)",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/Th-1p#",
    ("gap_smallgroup_id") := [ 96, 200 ],
    ("hermann_mauguin") := "^dm-31'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2O_h1'" ),
    ("symbol") := "2T_h1'",
    ("symmetry_number") := "rotation/Th#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 6 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 12 )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 0, 3, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 108 )
        ]
      ),
      ("ring") := "double/2Th#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "c",
          ("irrep") := "1Eg",
          ("module") := "double/2Th#/invariants/binary/semi_invariants/0",
          ("partner") := "2Eg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2Eg",
          ("module") := "double/2Th#/invariants/binary/semi_invariants/1",
          ("partner") := "1Eg"
        )
      ]
    ),
    ("higher") := [
      rec(
        ("case") := "c",
        ("corepresentation") := "1G3hg",
        ("dim") := 4,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 4 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 5 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 6 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 7 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 8 ) ], ("degree") := 6 )
        ],
        ("members") := [ "1G3hg", "2G3hg" ],
        ("same_as") := "magnetic-double/2T-1p#/invariants/higher/0/ring"
      ),
      rec(
        ("case") := "c",
        ("corepresentation") := "1G3hu",
        ("dim") := 4,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 4 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 5 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 6 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 7 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 8 ) ], ("degree") := 6 )
        ],
        ("members") := [ "1G3hu", "2G3hu" ],
        ("same_as") := "magnetic-double/2T-1p#/invariants/higher/0/ring"
      )
    ],
    ("molien") := "double/2Th#/invariants/molien",
    ("two_vectors") := "magnetic/Th-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Th-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2Th-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1G3hg", "2G3hg" ],
        ("case") := "c",
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "1G3hg",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 3, 0, 4, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 2, 0, 4, 0, 3 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1G3hu", "2G3hu" ],
        ("case") := "c",
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "1G3hu",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 3, 0, 4, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 2, 0, 4, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 7, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 3, 0, 4, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 2, 0, 4, 0, 3 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2Th#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1G3hg") := 0, ("1G3hu") := 0, ("E1hg") := 1, ("E1hu") := 0 ),
      rec( ("1G3hg") := 1, ("1G3hu") := 0, ("E1hg") := 0, ("E1hu") := 0 ),
      rec( ("1G3hg") := 1, ("1G3hu") := 0, ("E1hg") := 1, ("E1hu") := 0 ),
      rec( ("1G3hg") := 1, ("1G3hu") := 0, ("E1hg") := 2, ("E1hu") := 0 ),
      rec( ("1G3hg") := 2, ("1G3hu") := 0, ("E1hg") := 1, ("E1hu") := 0 ),
      rec( ("1G3hg") := 2, ("1G3hu") := 0, ("E1hg") := 2, ("E1hu") := 0 ),
      rec( ("1G3hg") := 2, ("1G3hu") := 0, ("E1hg") := 3, ("E1hu") := 0 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1G3hg") := 0, ("1G3hu") := 0, ("E1hg") := 0, ("E1hu") := 1 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 1, ("E1hg") := 0, ("E1hu") := 0 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 1, ("E1hg") := 0, ("E1hu") := 1 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 1, ("E1hg") := 0, ("E1hu") := 2 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 2, ("E1hg") := 0, ("E1hu") := 1 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 2, ("E1hg") := 0, ("E1hu") := 2 ),
      rec( ("1G3hg") := 0, ("1G3hu") := 2, ("E1hg") := 0, ("E1hu") := 3 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/Th-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n01", "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 6,
        ("covers") := [ "n02", "n04", "n05" ],
        ("id") := "n14",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 6,
        ("covers") := [ "n03", "n04", "n05" ],
        ("id") := "n15",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n01", "n06" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n02", "n06" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 6,
        ("record") := "double/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n03", "n06" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n07" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n07", "n08", "n09" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n07", "n09" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n07", "n10", "n11" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n08", "n10", "n12" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 8,
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n09", "n10", "n13" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n07", "n11" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n07", "n12", "n13" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n08", "n11", "n13", "n14", "n15" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n09", "n11", "n12" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n07", "n13" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n09", "n11", "n13" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n09", "n11", "n13" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n08", "n16", "n17", "n18" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n10", "n16" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n12", "n16" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n19", "n20", "n21" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 16,
        ("record") := "double/2D2h#",
        ("symbol") := "2D_2h"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n19", "n22", "n25" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 16,
        ("record") := "magnetic-double/2D2-1p#",
        ("symbol") := "2D_21'"
      ),
      rec(
        ("centralizer") := "n37",
        ("class_size") := 3,
        ("covers") := [ "n20", "n22", "n23", "n24", "n26", "n27", "n28" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n21", "n22", "n24", "n29", "n30", "n31" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2C2v-1p#",
        ("symbol") := "2C_2v1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n19", "n26", "n29" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-D2#",
        ("symbol") := "2D_2h(D_2)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n20", "n25", "n27", "n29", "n30", "n31" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 3,
        ("covers") := [ "n21", "n25", "n26", "n28", "n30", "n31" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := false,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n16", "n19" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 24,
        ("record") := "double/2T#",
        ("symbol") := "2T"
      ),
      rec(
        ("centralizer") := "n43",
        ("class_size") := 4,
        ("covers") := [ "n23", "n32", "n33", "n34" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n33",
        ("normal") := false,
        ("normalizer") := "n43",
        ("order") := 24,
        ("record") := "magnetic-double/2S6-1p#",
        ("symbol") := "2S_61'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n35", "n36", "n37", "n38", "n39", "n40", "n41" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 32,
        ("record") := "magnetic-double/2D2h-1p#",
        ("symbol") := "2D_2h1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n32", "n35", "n42" ],
        ("id") := "n45",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 48,
        ("record") := "double/2Th#",
        ("symbol") := "2T_h"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n33", "n36", "n42" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 48,
        ("record") := "magnetic-double/2T-1p#",
        ("symbol") := "2T1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n34", "n39", "n42" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 48,
        ("record") := "magnetic-double/2Th-T#",
        ("symbol") := "2T_h(T)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n43", "n44", "n45", "n46", "n47" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n48",
        ("order") := 96,
        ("record") := "magnetic-double/2Th-1p#",
        ("symbol") := "2T_h1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1G3hg", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
      ],
      ("corepresentation") := "1G3hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1G3hg", ("multiplicity") := 4 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1G3hu", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "Tg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1Eg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 1 )
      ],
      ("corepresentation") := "1G3hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1G3hu", ("multiplicity") := 4 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Tg", ("multiplicity") := 3 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2Th#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/Th-1p#/corepresentations",
  ("vector_products") := "magnetic/Th-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 16, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 16, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 24, ("2,1") := 0, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1G3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 16, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 16, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 24, ("2,1") := 0, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1G3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 16, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 16, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 24, ("2,1") := 0, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    )
  ]
);
