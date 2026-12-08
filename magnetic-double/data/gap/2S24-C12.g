# 2S24-C12 (2S_24(C_12)): data/json/2S24-C12.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "S24",
      ("element_order") := 48,
      ("inverse_class") := "bS2423",
      ("power_map") := "C12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS24",
      ("element_order") := 48,
      ("inverse_class") := "S2423",
      ("power_map") := "C12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S8",
      ("element_order") := 16,
      ("inverse_class") := "bS87",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS8",
      ("element_order") := 16,
      ("inverse_class") := "S87",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S245",
      ("element_order") := 48,
      ("inverse_class") := "bS2419",
      ("power_map") := "C125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS245",
      ("element_order") := 48,
      ("inverse_class") := "S2419",
      ("power_map") := "C125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S247",
      ("element_order") := 48,
      ("inverse_class") := "bS2417",
      ("power_map") := "bC127"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS247",
      ("element_order") := 48,
      ("inverse_class") := "S2417",
      ("power_map") := "bC127"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S83",
      ("element_order") := 16,
      ("inverse_class") := "bS85",
      ("power_map") := "bC43"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS83",
      ("element_order") := 16,
      ("inverse_class") := "S85",
      ("power_map") := "bC43"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S2411",
      ("element_order") := 48,
      ("inverse_class") := "bS2413",
      ("power_map") := "bC1211"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2411",
      ("element_order") := 48,
      ("inverse_class") := "S2413",
      ("power_map") := "bC1211"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S2413",
      ("element_order") := 48,
      ("inverse_class") := "bS2411",
      ("power_map") := "bC12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2413",
      ("element_order") := 48,
      ("inverse_class") := "S2411",
      ("power_map") := "bC12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S85",
      ("element_order") := 16,
      ("inverse_class") := "bS83",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS85",
      ("element_order") := 16,
      ("inverse_class") := "S83",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S2417",
      ("element_order") := 48,
      ("inverse_class") := "bS247",
      ("power_map") := "bC125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2417",
      ("element_order") := 48,
      ("inverse_class") := "S247",
      ("power_map") := "bC125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S2419",
      ("element_order") := 48,
      ("inverse_class") := "bS245",
      ("power_map") := "C127"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2419",
      ("element_order") := 48,
      ("inverse_class") := "S245",
      ("power_map") := "C127"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S87",
      ("element_order") := 16,
      ("inverse_class") := "bS8",
      ("power_map") := "C43"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS87",
      ("element_order") := 16,
      ("inverse_class") := "S8",
      ("power_map") := "C43"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S2423",
      ("element_order") := 48,
      ("inverse_class") := "bS24",
      ("power_map") := "C1211"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2423",
      ("element_order") := 48,
      ("inverse_class") := "S24",
      ("power_map") := "C1211"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B", "1E1", "1E2", "1E3", "1E4", "1E5", "1E1h", "1E3h", "1E5h", "1E7h", "1E9h", "1E11h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^7, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(24), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^7, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^5, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^7, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^5, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^7, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(24)+2*E(24)^3+-2*E(24)^7,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-2*E(24)+-2*E(24)^3+2*E(24)^7,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/152/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/154/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/167/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/169/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/171/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/173/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(24)^5+-2*E(24)^7,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-2*E(24)^5+2*E(24)^7,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/186/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12#/clebsch_gordan/products/188/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4",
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
        ("a") := "1E7h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(24)^5+2*E(24)^7,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^5, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(24)^5, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+2*E(24)^5+-2*E(24)^7,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(24)^5, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^5, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4",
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
        ("a") := "1E7h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(24)^5, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E11h",
        ("b") := "1E11h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(24)+-2*E(24)^3+2*E(24)^7,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+2*E(24)+2*E(24)^3+-2*E(24)^7,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 1, ("k") := 1 ) ] )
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
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        1,
        -1,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7,
        0
      ],
      [
        2,
        -2,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0,
        0,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -2,
        2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0
      ],
      [
        2,
        -2,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        1,
        -1,
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        0
      ],
      [
        2,
        -2,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        1,
        -1,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7,
        0
      ],
      [
        2,
        -2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0,
        0,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -2,
        2,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0
      ],
      [
        2,
        -2,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        1,
        -1,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C12", "C1211" ],
      [ "bC12", "bC1211" ],
      [ "C6", "C65" ],
      [ "bC6", "bC65" ],
      [ "C4", "C43" ],
      [ "bC4", "bC43" ],
      [ "C3", "C32" ],
      [ "bC3", "bC32" ],
      [ "C125", "C127" ],
      [ "bC125", "bC127" ],
      [ "C2", "bC2" ]
    ],
    ("rows") := [
      [ "1E1h", "2E1h" ],
      [ "1E3h", "2E3h" ],
      [ "1E5h", "2E5h" ],
      [ "1E7h", "2E7h" ],
      [ "1E9h", "2E9h" ],
      [ "1E11h", "2E11h" ]
    ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1h", ("partner") := "2E1h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E3h", ("partner") := "2E3h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E5h", ("partner") := "2E5h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E7h", ("partner") := "2E7h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E9h", ("partner") := "2E9h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E11h", ("partner") := "2E11h" )
  ],
  ("frame") := "magnetic/S24-C12#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B", "1E1", "1E2", "1E3", "1E4", "1E5", "1E1h", "1E3h", "1E5h", "1E7h", "1E9h", "1E11h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E11h",
        ("terms") := [ rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E11h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E11h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "B", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "B", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "B", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E7h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11h",
        ("b") := "1E11h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2S24#",
    ("H") := "double/2C12#",
    ("abstract_type") := "double/2S24#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/S24-C12#",
    ("gap_smallgroup_id") := "double/2S24#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^d-24'",
    ("magnetic_type") := "III",
    ("node") := "n08",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2S_24(C_12)",
    ("symmetry_number") := "rotation/S24#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := -1, ("generator") := 3 ) ],
          ("degree") := 24
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ 1, 1 ] )
          ],
          ("degree") := 24,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "pointless",
      ("relation") := rec(
        ("degree") := 48,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 24, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C12#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "b",
          ("irrep") := "B",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/0",
          ("pairs") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 12 )
          ]
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/1",
          ("partner") := "2E1"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/2",
          ("partner") := "1E1"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/3",
          ("partner") := "2E2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/4",
          ("partner") := "1E2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/5",
          ("partner") := "2E3"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/6",
          ("partner") := "1E3"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E4",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/7",
          ("partner") := "2E4"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E4",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/8",
          ("partner") := "1E4"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/9",
          ("partner") := "2E5"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/10",
          ("partner") := "1E5"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/11",
          ("partner") := "2E1h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/12",
          ("partner") := "1E1h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/13",
          ("partner") := "2E3h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/14",
          ("partner") := "1E3h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/15",
          ("partner") := "2E5h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/16",
          ("partner") := "1E5h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E7h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/17",
          ("partner") := "2E7h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E7h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/18",
          ("partner") := "1E7h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E9h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/19",
          ("partner") := "2E9h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E9h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/20",
          ("partner") := "1E9h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E11h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/21",
          ("partner") := "2E11h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E11h",
          ("module") := "double/2C12#/invariants/binary/semi_invariants/22",
          ("partner") := "1E11h"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2C12#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1E1h", "2E1h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/1/hilbert_series",
          ("members") := [ "1E3h", "2E3h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/2/hilbert_series",
          ("members") := [ "1E5h", "2E5h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/3/hilbert_series",
          ("members") := [ "1E7h", "2E7h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/4/hilbert_series",
          ("members") := [ "1E9h", "2E9h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C12#/invariants/molien/levels/5/hilbert_series",
          ("members") := [ "1E11h", "2E11h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/S24-C12#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/S24-C12#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2S24-C12.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "1E1h", "2E1h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3h", "2E3h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E5h", "2E5h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E5h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E7h", "2E7h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E7h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E9h", "2E9h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E9h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E9", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 3, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 3, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E11h", "2E11h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E11h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E11", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 3, 1, 3, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 1, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 2 ),
            rec( ("irrep") := "B", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E2", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E3", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E10", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E11", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 6, 6, 10, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 4, 8, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 2, 6, 6, 10, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 4, 8, 6, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 4, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 4, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 6, 8, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 4, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 4, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 6, 8, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 6, 2 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E3h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E5h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E7h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E7", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E9h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E9", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E11h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E11", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 ]
  ),
  ("representative") := 24,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C12", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "bC12", ("elements") := [ 3 ], ("sign") := 1 ),
    rec( ("class") := "C6", ("elements") := [ 4 ], ("sign") := 1 ),
    rec( ("class") := "bC6", ("elements") := [ 5 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 6 ], ("sign") := 1 ),
    rec( ("class") := "bC4", ("elements") := [ 7 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 8 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 9 ], ("sign") := 1 ),
    rec( ("class") := "C125", ("elements") := [ 10 ], ("sign") := 1 ),
    rec( ("class") := "bC125", ("elements") := [ 11 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 12 ], ("sign") := 1 ),
    rec( ("class") := "bC2", ("elements") := [ 13 ], ("sign") := 1 ),
    rec( ("class") := "C127", ("elements") := [ 14 ], ("sign") := 1 ),
    rec( ("class") := "bC127", ("elements") := [ 15 ], ("sign") := 1 ),
    rec( ("class") := "C32", ("elements") := [ 16 ], ("sign") := 1 ),
    rec( ("class") := "bC32", ("elements") := [ 17 ], ("sign") := 1 ),
    rec( ("class") := "C43", ("elements") := [ 18 ], ("sign") := 1 ),
    rec( ("class") := "bC43", ("elements") := [ 19 ], ("sign") := 1 ),
    rec( ("class") := "C65", ("elements") := [ 20 ], ("sign") := 1 ),
    rec( ("class") := "bC65", ("elements") := [ 21 ], ("sign") := 1 ),
    rec( ("class") := "C1211", ("elements") := [ 22 ], ("sign") := 1 ),
    rec( ("class") := "bC1211", ("elements") := [ 23 ], ("sign") := 1 ),
    rec( ("class") := "S24", ("elements") := [ 24 ], ("sign") := -1 ),
    rec( ("class") := "bS24", ("elements") := [ 25 ], ("sign") := -1 ),
    rec( ("class") := "S8", ("elements") := [ 26 ], ("sign") := -1 ),
    rec( ("class") := "bS8", ("elements") := [ 27 ], ("sign") := -1 ),
    rec( ("class") := "S245", ("elements") := [ 28 ], ("sign") := -1 ),
    rec( ("class") := "bS245", ("elements") := [ 29 ], ("sign") := -1 ),
    rec( ("class") := "S247", ("elements") := [ 30 ], ("sign") := -1 ),
    rec( ("class") := "bS247", ("elements") := [ 31 ], ("sign") := -1 ),
    rec( ("class") := "S83", ("elements") := [ 32 ], ("sign") := -1 ),
    rec( ("class") := "bS83", ("elements") := [ 33 ], ("sign") := -1 ),
    rec( ("class") := "S2411", ("elements") := [ 34 ], ("sign") := -1 ),
    rec( ("class") := "bS2411", ("elements") := [ 35 ], ("sign") := -1 ),
    rec( ("class") := "S2413", ("elements") := [ 36 ], ("sign") := -1 ),
    rec( ("class") := "bS2413", ("elements") := [ 37 ], ("sign") := -1 ),
    rec( ("class") := "S85", ("elements") := [ 38 ], ("sign") := -1 ),
    rec( ("class") := "bS85", ("elements") := [ 39 ], ("sign") := -1 ),
    rec( ("class") := "S2417", ("elements") := [ 40 ], ("sign") := -1 ),
    rec( ("class") := "bS2417", ("elements") := [ 41 ], ("sign") := -1 ),
    rec( ("class") := "S2419", ("elements") := [ 42 ], ("sign") := -1 ),
    rec( ("class") := "bS2419", ("elements") := [ 43 ], ("sign") := -1 ),
    rec( ("class") := "S87", ("elements") := [ 44 ], ("sign") := -1 ),
    rec( ("class") := "bS87", ("elements") := [ 45 ], ("sign") := -1 ),
    rec( ("class") := "S2423", ("elements") := [ 46 ], ("sign") := -1 ),
    rec( ("class") := "bS2423", ("elements") := [ 47 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2S24#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(48)^13, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          )
        ],
        ("shell") := "s"
      ),
      rec(
        ("functions") := [ "p_x", "p_y", "p_z" ],
        ("l") := 1,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(48)^13, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(48)^13, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^5, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1",
            ("partner") := "2E1"
          )
        ],
        ("shell") := "p"
      ),
      rec(
        ("functions") := [ "d_z2", "d_x2-y2", "d_xy", "d_yz", "d_zx" ],
        ("l") := 2,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(48)^13, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^5, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(16), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(4), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)+-1*E(48)^9, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(48)^5, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E2",
            ("partner") := "2E2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^13, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^5, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E11",
            ("partner") := "2E11"
          )
        ],
        ("shell") := "d"
      ),
      rec(
        ("functions") := [ "f_z3", "f_xz2", "f_yz2", "f_z(x2-y2)", "f_xyz", "f_x(x2-3y2)", "f_y(3x2-y2)" ],
        ("l") := 3,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(48)^13, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(48)^13, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^5, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1",
            ("partner") := "2E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E19h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)+-1*E(48)^9, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^5, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E17h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^3+-1*E(48)^11, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E3",
            ("partner") := "2E3"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^5, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(16), ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E19h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(4), ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(48)+E(48)^9, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(48)^5, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E10",
            ("partner") := "2E10"
          )
        ],
        ("shell") := "f"
      )
    ]
  ),
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(48)^13, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3h",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(48)+-1*E(48)^9, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E5h",
      ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E7h",
      ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9h",
      ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E11h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E11h",
      ("terms") := [ rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E11h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E13h",
      ("terms") := [ rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16)^7, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E15h",
      ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E17h",
      ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(48)+E(48)^9, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E19h",
      ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E21h",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(48)^13, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E23h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)+E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)+E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := 13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)+E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("twoM") := 13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := 17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := 13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)+E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E19h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := 19 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("twoM") := 17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("twoM") := 13 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(48)^13, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E21h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := 21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)+-1*E(48)^9, ("twoM") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E19h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)+E(48)^9, ("twoM") := 19 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^3+-1*E(48)^11, ("twoM") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^3+E(48)^11, ("twoM") := 17 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(48)^7+-1*E(48)^15, ("twoM") := -11 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec(
              ("components") := [ rec( ("e") := -1*E(48)^7+E(48)^15, ("twoM") := 13 ) ],
              ("mu") := 2
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2S24#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 0,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      ),
      rec(
        ("1E11h") := 1,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      ),
      rec(
        ("1E11h") := 2,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 0,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 0,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 0
      ),
      rec(
        ("1E11h") := 0,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      ),
      rec(
        ("1E11h") := 1,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      ),
      rec(
        ("1E11h") := 2,
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/S24-C12#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n03",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n03" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 16,
        ("record") := "magnetic-double/2S8-C4#",
        ("symbol") := "2S_8(C_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n05", "n06" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 24,
        ("record") := "double/2C12#",
        ("symbol") := "2C_12"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 48,
        ("record") := "magnetic-double/2S24-C12#",
        ("symbol") := "2S_24(C_12)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E7h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E11h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E11h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C12#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/S24-C12#/corepresentations",
  ("vector_products") := "magnetic/S24-C12#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 6, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 10, ("2,1") := 6, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 10, ("2,1") := 4, ("2,2") := 8, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 2, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0, 2, 0, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 6, ("2,1") := 4, ("2,2") := 12, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 6, ("2,2") := 12, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 2, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 4, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 4, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 4, ("2,2") := 20, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 12, ("2,2") := 20, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E11h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 6, ("2,1") := 12, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 30,
            ("1,3") := 30,
            ("2,1") := 30,
            ("2,2") := 38,
            ("3,1") := 30
          ),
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
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 20,
            ("1,3") := 44,
            ("2,1") := 30,
            ("2,2") := 38,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 30,
            ("1,3") := 44,
            ("2,1") := 20,
            ("2,2") := 38,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 4, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 8, 6, 6, 2, 2, 0, 0, 0, 0, 2, 2, 6, 4, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 24 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 4, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 2 ]
        )
      )
    )
  ]
);
