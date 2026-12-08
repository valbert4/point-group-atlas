# 2C5h-1p (2C_5h1'): data/json/2C5h-1p.json as a GAP record.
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
      ("class") := "C5",
      ("element_order") := 20,
      ("inverse_class") := "bC54",
      ("power_map") := "bC52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC5",
      ("element_order") := 20,
      ("inverse_class") := "C54",
      ("power_map") := "bC52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C52",
      ("element_order") := 20,
      ("inverse_class") := "bC53",
      ("power_map") := "C54"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC52",
      ("element_order") := 20,
      ("inverse_class") := "C53",
      ("power_map") := "C54"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C53",
      ("element_order") := 20,
      ("inverse_class") := "bC52",
      ("power_map") := "C5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC53",
      ("element_order") := 20,
      ("inverse_class") := "C52",
      ("power_map") := "C5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C54",
      ("element_order") := 20,
      ("inverse_class") := "bC5",
      ("power_map") := "bC53"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC54",
      ("element_order") := 20,
      ("inverse_class") := "C5",
      ("power_map") := "bC53"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sh",
      ("element_order") := 2,
      ("inverse_class") := "sh",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bsh",
      ("element_order") := 2,
      ("inverse_class") := "bsh",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S5",
      ("element_order") := 10,
      ("inverse_class") := "bS59",
      ("power_map") := "C52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS5",
      ("element_order") := 10,
      ("inverse_class") := "S59",
      ("power_map") := "C52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S57",
      ("element_order") := 10,
      ("inverse_class") := "bS53",
      ("power_map") := "bC54"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS57",
      ("element_order") := 10,
      ("inverse_class") := "S53",
      ("power_map") := "bC54"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S53",
      ("element_order") := 10,
      ("inverse_class") := "bS57",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS53",
      ("element_order") := 10,
      ("inverse_class") := "S57",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S59",
      ("element_order") := 10,
      ("inverse_class") := "bS5",
      ("power_map") := "C53"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS59",
      ("element_order") := 10,
      ("inverse_class") := "S5",
      ("power_map") := "C53"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "1E2p", "App", "1E1pp", "1E2pp", "E1hp", "E3hp", "E5hp", "E7hp", "E9hp" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E9hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E7hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E5hp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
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
            ("c") := "Ap",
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
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/100/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/103/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "App",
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
            ("c") := "App",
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
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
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
            ("c") := "Ap",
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
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/110/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/111/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "App",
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
            ("c") := "App",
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
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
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
            ("c") := "Ap",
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
            ("N") := 2,
            ("c") := "App",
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
            ("c") := "App",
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
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/121/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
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
            ("c") := "Ap",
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
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/128/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ap",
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
            ("c") := "Ap",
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
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [
        2,
        -2,
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0,
        E(20)^3+-1*E(20)^7,
        -1*E(20)^3+E(20)^7,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7
      ],
      [
        2,
        -2,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        E(20)^3+-1*E(20)^7,
        -1*E(20)^3+E(20)^7
      ],
      [ 2, -2, -2, 2, 2, -2, 0, 0, 0, 0, 0 ],
      [
        2,
        -2,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        -1*E(20)^3+E(20)^7,
        E(20)^3+-1*E(20)^7
      ],
      [
        2,
        -2,
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0,
        -1*E(20)^3+E(20)^7,
        E(20)^3+-1*E(20)^7,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C5", "C54" ],
      [ "bC5", "bC54" ],
      [ "C52", "C53" ],
      [ "bC52", "bC53" ],
      [ "sh", "bsh" ],
      [ "S5", "S59" ],
      [ "bS5", "bS59" ],
      [ "S57", "S53" ],
      [ "bS57", "bS53" ]
    ],
    ("rows") := [
      [ "E1hp", "E1hpp" ],
      [ "E3hp", "E3hpp" ],
      [ "E5hp", "E5hpp" ],
      [ "E7hp", "E7hpp" ],
      [ "E9hp", "E9hpp" ]
    ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("irrep") := "E1hp", ("partner") := "E1hpp" ),
    rec( ("case") := "c", ("irrep") := "E3hp", ("partner") := "E3hpp" ),
    rec( ("case") := "c", ("irrep") := "E5hp", ("partner") := "E5hpp" ),
    rec( ("case") := "c", ("irrep") := "E7hp", ("partner") := "E7hpp" ),
    rec( ("case") := "c", ("irrep") := "E9hp", ("partner") := "E9hpp" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "Ap", "1E1p", "1E2p", "App", "1E1pp", "1E2pp", "E1hp", "E3hp", "E5hp", "E7hp", "E9hp" ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "App", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hp",
        ("terms") := [
          rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C5h#",
    ("abstract_type") := "Z_20 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C5h-1p#",
    ("gap_smallgroup_id") := [ 40, 9 ],
    ("hermann_mauguin") := "^d-101'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_5h1'",
    ("symmetry_number") := "rotation/C5h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := 1, ("generator") := 3 ) ],
          ("degree") := 20
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ -1, 1 ] )
          ],
          ("degree") := 20,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 40,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 20, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C5h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "c",
          ("irrep") := "1E1p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/0",
          ("partner") := "2E1p"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/1",
          ("partner") := "1E1p"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/2",
          ("partner") := "2E2p"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/3",
          ("partner") := "1E2p"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("generator") := 1 ), rec( ("e") := 1, ("generator") := 2 ) ],
              ("degree") := 10
            ),
            rec(
              ("components") := [
                rec( ("generator") := 1, ("q") := [ 1, 1 ] ),
                rec( ("generator") := 2, ("q") := [ -1, 1 ] )
              ],
              ("degree") := 10,
              ("factor") := E(4)
            )
          ],
          ("irrep") := "App",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/4"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/5",
          ("partner") := "2E1pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/6",
          ("partner") := "1E1pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/7",
          ("partner") := "2E2pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/8",
          ("partner") := "1E2pp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E1hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/9",
          ("partner") := "E1hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E3hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/10",
          ("partner") := "E3hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E5hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/11",
          ("partner") := "E5hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E7hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/12",
          ("partner") := "E7hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E9hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/13",
          ("partner") := "E9hpp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E1hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/14",
          ("partner") := "E1hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E3hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/15",
          ("partner") := "E3hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E5hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/16",
          ("partner") := "E5hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E7hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/17",
          ("partner") := "E7hp"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "E9hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/18",
          ("partner") := "E9hp"
        )
      ]
    ),
    ("molien") := "double/2C5h#/invariants/molien",
    ("two_vectors") := "magnetic/C5h-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C5h-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C5h-1p.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "E1hp", "E1hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 3, 0, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 2, 0, 0, 3 ] )
        )
      ),
      rec(
        ("blocks") := [ "E3hp", "E3hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 2, 3, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 2, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 2, 2, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 2, 2, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "E5hp", "E5hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "App", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 2, 1, 2, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 2, 1, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 2, 1, 0, 0, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 2, 0, 0, 0, 1, 2 ] )
        )
      ),
      rec(
        ("blocks") := [ "E7hp", "E7hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 2, 3, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 2, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 2, 2, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 2, 2, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "E9hp", "E9hpp" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E9hp",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 3, 0, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 2, 0, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 3, 0, 0, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1, 0, 2, 0, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ap", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1pp", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 6, 2, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 0, 6, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 2, 10, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 0, 8, 4, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 2, 0, 4, 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 4, 0, 2, 4, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 6, 2, 4, 6, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 2, 0, 6, 4, 2, 6 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2C5h#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1hp") := 1, ("E3hp") := 0, ("E5hp") := 0, ("E7hp") := 0, ("E9hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 0, ("E7hp") := 0, ("E9hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 0, ("E9hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 0 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 2 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 2, ("E9hp") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1hp") := 0, ("E3hp") := 0, ("E5hp") := 0, ("E7hp") := 0, ("E9hp") := 1 ),
      rec( ("E1hp") := 0, ("E3hp") := 0, ("E5hp") := 0, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 0, ("E3hp") := 0, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 0, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 1, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 2, ("E3hp") := 1, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 ),
      rec( ("E1hp") := 2, ("E3hp") := 2, ("E5hp") := 1, ("E7hp") := 1, ("E9hp") := 1 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C5h-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 5,
        ("record") := "double/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01", "n07" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 10,
        ("record") := "double/2C5#",
        ("symbol") := "2C_5"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n02", "n07" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 10,
        ("record") := "magnetic-double/C5h-C5#",
        ("symbol") := "C_5h(C_5)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n03", "n07" ],
        ("id") := "n11",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 10,
        ("record") := "magnetic-double/C5h-C5#",
        ("symbol") := "C_5h(C_5)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n04", "n09" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "double/2C5h#",
        ("symbol") := "2C_5h"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n05", "n09" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2C5-1p#",
        ("symbol") := "2C_51'"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n06", "n09", "n10", "n11" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2C5h-C5#",
        ("symbol") := "2C_5h(C_5)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n08", "n12", "n13", "n14" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 40,
        ("record") := "magnetic-double/2C5h-1p#",
        ("symbol") := "2C_5h1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "App", ("multiplicity") := 2 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9hp",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C5h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C5h-1p#/corepresentations",
  ("vector_products") := "magnetic/C5h-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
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
      ("level") := "E1hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 4, 0, 2, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 6, ("1,3") := 8, ("2,1") := 0, ("2,2") := 8, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 6, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 4, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 2, 0, 2, 0, 0, 0, 2, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 4, ("1,3") := 12, ("2,1") := 0, ("2,2") := 8, ("3,1") := 12 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 8, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 4, 0, 0, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 2, 0, 0, 0, 0, 1, 2 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 6, ("1,3") := 8, ("2,1") := 0, ("2,2") := 8, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 6, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 4, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 2, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 2, 0, 2, 0, 0, 0, 2, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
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
      ("level") := "E9hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 4, 0, 2, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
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
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 4, 0, 2, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 30, ("1,3") := 16, ("2,1") := 2, ("2,2") := 38, ("3,1") := 16 ),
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
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 6, ("2,1") := 30, ("2,2") := 38, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 16, ("1,2") := 2, ("1,3") := 44, ("2,1") := 6, ("2,2") := 38, ("3,1") := 44 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 2, 2, 6, 4, 2 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 2, 0, 4, 2, 0, 4 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 0, 4, 4, 0, 8, 0, 6, 2, 2, 4 ]
        )
      )
    )
  ]
);
