# 2C12h-C6h (2C_12h(C_6h)): data/json/2C12h-C6h.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C12",
      ("element_order") := 24,
      ("inverse_class") := "bC1211",
      ("power_map") := "bC6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC12",
      ("element_order") := 24,
      ("inverse_class") := "C1211",
      ("power_map") := "bC6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C4",
      ("element_order") := 8,
      ("inverse_class") := "bC43",
      ("power_map") := "bC2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC4",
      ("element_order") := 8,
      ("inverse_class") := "C43",
      ("power_map") := "bC2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C125",
      ("element_order") := 24,
      ("inverse_class") := "bC127",
      ("power_map") := "C65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC125",
      ("element_order") := 24,
      ("inverse_class") := "C127",
      ("power_map") := "C65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C127",
      ("element_order") := 24,
      ("inverse_class") := "bC125",
      ("power_map") := "C6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC127",
      ("element_order") := 24,
      ("inverse_class") := "C125",
      ("power_map") := "C6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C43",
      ("element_order") := 8,
      ("inverse_class") := "bC4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC43",
      ("element_order") := 8,
      ("inverse_class") := "C4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C1211",
      ("element_order") := 24,
      ("inverse_class") := "bC12",
      ("power_map") := "bC65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC1211",
      ("element_order") := 24,
      ("inverse_class") := "C12",
      ("power_map") := "bC65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S12",
      ("element_order") := 24,
      ("inverse_class") := "bS1211",
      ("power_map") := "C6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS12",
      ("element_order") := 24,
      ("inverse_class") := "S1211",
      ("power_map") := "C6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S4",
      ("element_order") := 8,
      ("inverse_class") := "bS43",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS4",
      ("element_order") := 8,
      ("inverse_class") := "S43",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S125",
      ("element_order") := 24,
      ("inverse_class") := "bS127",
      ("power_map") := "bC65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS125",
      ("element_order") := 24,
      ("inverse_class") := "S127",
      ("power_map") := "bC65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S127",
      ("element_order") := 24,
      ("inverse_class") := "bS125",
      ("power_map") := "bC6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS127",
      ("element_order") := 24,
      ("inverse_class") := "S125",
      ("power_map") := "bC6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S43",
      ("element_order") := 8,
      ("inverse_class") := "bS4",
      ("power_map") := "bC2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS43",
      ("element_order") := 8,
      ("inverse_class") := "S4",
      ("power_map") := "bC2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S1211",
      ("element_order") := 24,
      ("inverse_class") := "bS12",
      ("power_map") := "C65"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS1211",
      ("element_order") := 24,
      ("inverse_class") := "S12",
      ("power_map") := "C65"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [
      "Ag",
      "Bg",
      "1E1g",
      "1E2g",
      "Au",
      "Bu",
      "1E1u",
      "1E2u",
      "1E1hg",
      "1E3hg",
      "1E5hg",
      "1E1hu",
      "1E3hu",
      "1E5hu"
    ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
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
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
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
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 2,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(12), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/104/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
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
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/126/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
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
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 4+-4*E(12)+2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E1hu",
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
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/152/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/154/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/167/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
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
        ("a") := "1E3hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/171/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hu",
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/173/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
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
        ("a") := "1E5hg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(12), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-4*E(12)+2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(12), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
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
        ("a") := "1E5hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("c") := "Bu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/188/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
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
        ("a") := "1E5hg",
        ("b") := "1E5hu",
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
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1u",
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
        ("a") := "1E1hu",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 4+-4*E(12)+2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/201/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/203/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/205/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "Bg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C6h#/clebsch_gordan/products/212/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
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
        ("a") := "1E5hu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(12), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-4*E(12)+2*E(12)^3,
            ("c") := "Ag",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(12), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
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
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        1,
        -1,
        0,
        2,
        -2,
        0,
        1,
        -1,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3
      ],
      [ 2, -2, 0, 0, -2, 2, 0, 2, -2, 0, -2, 2, 0, 0 ],
      [
        2,
        -2,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        1,
        -1,
        0,
        2,
        -2,
        0,
        1,
        -1,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3
      ],
      [
        2,
        -2,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        1,
        -1,
        0,
        -2,
        2,
        0,
        -1,
        1,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3
      ],
      [ 2, -2, 0, 0, -2, 2, 0, -2, 2, 0, 2, -2, 0, 0 ],
      [
        2,
        -2,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        1,
        -1,
        0,
        -2,
        2,
        0,
        -1,
        1,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C6", "C65" ],
      [ "bC6", "bC65" ],
      [ "C3", "C32" ],
      [ "bC3", "bC32" ],
      [ "C2", "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "sh", "bsh" ],
      [ "S6", "S65" ],
      [ "bS6", "bS65" ],
      [ "S3", "S35" ],
      [ "bS3", "bS35" ]
    ],
    ("rows") := [
      [ "1E1hg", "2E1hg" ],
      [ "1E3hg", "2E3hg" ],
      [ "1E5hg", "2E5hg" ],
      [ "1E1hu", "2E1hu" ],
      [ "1E3hu", "2E3hu" ],
      [ "1E5hu", "2E5hu" ]
    ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1hg", ("partner") := "2E1hg" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E3hg", ("partner") := "2E3hg" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E5hg", ("partner") := "2E5hg" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1hu", ("partner") := "2E1hu" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E3hu", ("partner") := "2E3hu" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E5hu", ("partner") := "2E5hu" )
  ],
  ("frame") := "magnetic/C12h-C6h#/frame",
  ("fusion") := rec(
    ("corepresentations") := [
      "Ag",
      "Bg",
      "1E1g",
      "1E2g",
      "Au",
      "Bu",
      "1E1u",
      "1E2u",
      "1E1hg",
      "1E3hg",
      "1E5hg",
      "1E1hu",
      "1E3hu",
      "1E5hu"
    ],
    ("products") := [
      rec(
        ("a") := "Ag",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "Bu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "Bg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C12h#",
    ("H") := "double/2C6h#",
    ("abstract_type") := "double/2C12h#/group/abstract_type",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C12h-C6h#",
    ("gap_smallgroup_id") := "double/2C12h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "^d12'/m",
    ("magnetic_type") := "III",
    ("node") := "n19",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_12h(C_6h)",
    ("symmetry_number") := "rotation/C12h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := -1, ("generator") := 3 ) ],
          ("degree") := 12
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ 1, 1 ] )
          ],
          ("degree") := 12,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "pointless",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 12, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C6h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "b",
          ("irrep") := "Bg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/0",
          ("pairs") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 6 )
          ]
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1g",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/1",
          ("partner") := "2E1g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1g",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/2",
          ("partner") := "1E1g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2g",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/3",
          ("partner") := "2E2g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2g",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/4",
          ("partner") := "1E2g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/5",
          ("partner") := "2E1hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/6",
          ("partner") := "1E1hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/7",
          ("partner") := "2E3hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/8",
          ("partner") := "1E3hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/9",
          ("partner") := "2E5hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5hg",
          ("module") := "double/2C6h#/invariants/binary/semi_invariants/10",
          ("partner") := "1E5hg"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2C6h#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1E1hg", "2E1hg" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/1/hilbert_series",
          ("members") := [ "1E3hg", "2E3hg" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/2/hilbert_series",
          ("members") := [ "1E5hg", "2E5hg" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E1hu",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/3/hilbert_series",
          ("members") := [ "1E1hu", "2E1hu" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E3hu",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/4/hilbert_series",
          ("members") := [ "1E3hu", "2E3hu" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E5hu",
          ("dim") := 2,
          ("hilbert_series") := "double/2C6h#/invariants/molien/levels/5/hilbert_series",
          ("members") := [ "1E5hu", "2E5hu" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/C12h-C6h#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C12h-C6h#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C12h-C6h.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "1E1hg", "2E1hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E1hg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 5, ("odd") := 0 ),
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 4, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3hg", "2E3hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E3hg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E3g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E5hg", "2E5hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E5hg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 4, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E1hu", "2E1hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E1hu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 5, ("odd") := 0 ),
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 4, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3hu", "2E3hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E3hu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E3g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E5hu", "2E5hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E5hu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 4, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 5, ("odd") := 0 ),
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 4, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 2 ),
            rec( ("irrep") := "Bg", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E3g", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4g", ("multiplicity") := 1 ),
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
          ("electric") := rec( ("count") := [ 2, 0, 6, 0, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 0, 8, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 0, 10, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 0, 8, 0, 12 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 4, 0, 4, 0, 8, 0, 6, 0, 4, 0, 4 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 0, 4, 0, 6, 0, 8, 0, 4, 0, 4, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 6, 0, 4, 0, 4, 0, 6, 0, 4, 0, 6, 0, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 6, 0, 4, 0, 6, 0, 4, 0, 4, 0, 6 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1hg",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E3hg",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E5hg",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E1hu",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E3hu",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E5hu",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Bg", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 26, 27, 30, 31, 34, 35, 40, 41, 44, 45 ]
  ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C12", ("elements") := [ 2 ], ("sign") := -1 ),
    rec( ("class") := "bC12", ("elements") := [ 3 ], ("sign") := -1 ),
    rec( ("class") := "C6", ("elements") := [ 4 ], ("sign") := 1 ),
    rec( ("class") := "bC6", ("elements") := [ 5 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 6 ], ("sign") := -1 ),
    rec( ("class") := "bC4", ("elements") := [ 7 ], ("sign") := -1 ),
    rec( ("class") := "C3", ("elements") := [ 8 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 9 ], ("sign") := 1 ),
    rec( ("class") := "C125", ("elements") := [ 10 ], ("sign") := -1 ),
    rec( ("class") := "bC125", ("elements") := [ 11 ], ("sign") := -1 ),
    rec( ("class") := "C2", ("elements") := [ 12 ], ("sign") := 1 ),
    rec( ("class") := "bC2", ("elements") := [ 13 ], ("sign") := 1 ),
    rec( ("class") := "C127", ("elements") := [ 14 ], ("sign") := -1 ),
    rec( ("class") := "bC127", ("elements") := [ 15 ], ("sign") := -1 ),
    rec( ("class") := "C32", ("elements") := [ 16 ], ("sign") := 1 ),
    rec( ("class") := "bC32", ("elements") := [ 17 ], ("sign") := 1 ),
    rec( ("class") := "C43", ("elements") := [ 18 ], ("sign") := -1 ),
    rec( ("class") := "bC43", ("elements") := [ 19 ], ("sign") := -1 ),
    rec( ("class") := "C65", ("elements") := [ 20 ], ("sign") := 1 ),
    rec( ("class") := "bC65", ("elements") := [ 21 ], ("sign") := 1 ),
    rec( ("class") := "C1211", ("elements") := [ 22 ], ("sign") := -1 ),
    rec( ("class") := "bC1211", ("elements") := [ 23 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 24 ], ("sign") := 1 ),
    rec( ("class") := "bi", ("elements") := [ 25 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 26 ], ("sign") := 1 ),
    rec( ("class") := "bsh", ("elements") := [ 27 ], ("sign") := 1 ),
    rec( ("class") := "S12", ("elements") := [ 28 ], ("sign") := -1 ),
    rec( ("class") := "bS12", ("elements") := [ 29 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 30 ], ("sign") := 1 ),
    rec( ("class") := "bS6", ("elements") := [ 31 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 32 ], ("sign") := -1 ),
    rec( ("class") := "bS4", ("elements") := [ 33 ], ("sign") := -1 ),
    rec( ("class") := "S3", ("elements") := [ 34 ], ("sign") := 1 ),
    rec( ("class") := "bS3", ("elements") := [ 35 ], ("sign") := 1 ),
    rec( ("class") := "S125", ("elements") := [ 36 ], ("sign") := -1 ),
    rec( ("class") := "bS125", ("elements") := [ 37 ], ("sign") := -1 ),
    rec( ("class") := "S127", ("elements") := [ 38 ], ("sign") := -1 ),
    rec( ("class") := "bS127", ("elements") := [ 39 ], ("sign") := -1 ),
    rec( ("class") := "S35", ("elements") := [ 40 ], ("sign") := 1 ),
    rec( ("class") := "bS35", ("elements") := [ 41 ], ("sign") := 1 ),
    rec( ("class") := "S43", ("elements") := [ 42 ], ("sign") := -1 ),
    rec( ("class") := "bS43", ("elements") := [ 43 ], ("sign") := -1 ),
    rec( ("class") := "S65", ("elements") := [ 44 ], ("sign") := 1 ),
    rec( ("class") := "bS65", ("elements") := [ 45 ], ("sign") := 1 ),
    rec( ("class") := "S1211", ("elements") := [ 46 ], ("sign") := -1 ),
    rec( ("class") := "bS1211", ("elements") := [ 47 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2C12h#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Ag"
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
                ("corepresentation") := "1E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Au"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(24), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(24)^7, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1u",
            ("partner") := "2E1u"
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
                ("corepresentation") := "1E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Ag"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(24), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(24)^7, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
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
                      rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1g",
            ("partner") := "2E1g"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(8), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E5hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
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
                      rec( ("e") := E(24)^5, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(24)^3+-2*E(24)^7, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E2g",
            ("partner") := "2E2g"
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
                ("corepresentation") := "1E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Au"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(24), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(24)^7, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1u",
            ("partner") := "2E1u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E5hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E5hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(24)^5, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(24)^3+-2*E(24)^7, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E2u",
            ("partner") := "2E2u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E5hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E5hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(24)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(24)^3+E(24)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E5hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E7hu", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(24)^3+E(24)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E3u",
            ("partner") := "2E3u"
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
          ("corepresentation") := "1E1hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1hg",
      ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3hg",
      ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E5hg",
      ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E7hg",
      ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9hg",
      ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E11hg",
      ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1hu",
      ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3hu",
      ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E5hu",
      ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E7hu",
      ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9hu",
      ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E11hu",
      ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E11hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(8), ("twoM") := 21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2C12h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 2,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("1E5hg") := 2,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 2,
        ("1E1hu") := 0,
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("1E5hg") := 2,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 3,
        ("1E1hu") := 0,
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("1E5hg") := 2,
        ("1E5hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 0
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 2
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("1E5hg") := 0,
        ("1E5hu") := 2
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 2,
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("1E5hg") := 0,
        ("1E5hu") := 2
      ),
      rec(
        ("1E1hg") := 0,
        ("1E1hu") := 3,
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("1E5hg") := 0,
        ("1E5hu") := 2
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C12h-C6h#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n09",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 6,
        ("record") := "double/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n05", "n06", "n07" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 8,
        ("record") := "magnetic-double/2S4-C2#",
        ("symbol") := "2S_4(C_2)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08", "n09", "n10" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 12,
        ("record") := "double/2C3h#",
        ("symbol") := "2C_3h"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n11", "n12", "n13" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-C2h#",
        ("symbol") := "2C_4h(C_2h)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n11", "n14" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 24,
        ("record") := "magnetic-double/2C12-C6#",
        ("symbol") := "2C_12(C_6)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n12", "n14", "n15", "n16" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 24,
        ("record") := "double/2C6h#",
        ("symbol") := "2C_6h"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n13", "n14" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 24,
        ("record") := "magnetic-double/2S12-C6#",
        ("symbol") := "2S_12(C_6)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n17", "n18", "n19", "n20" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n21",
        ("order") := 48,
        ("record") := "magnetic-double/2C12h-C6h#",
        ("symbol") := "2C_12h(C_6h)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Bg", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "Bg", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C6h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C12h-C6h#/corepresentations",
  ("vector_products") := "magnetic/C12h-C6h#/fusion",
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
      ("level") := "1E1hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 4, 2, 2, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 10, ("2,1") := 6, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 4, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 20, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E5hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 2, 2, 4, 0, 0, 0, 0, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 4, 2, 2, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 10, ("2,1") := 6, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 10, ("2,1") := 0, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 4, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 20, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 20, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E5hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 2, 2, 4, 0, 0, 0, 0, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 3 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 4, 2, 2, 0, 0, 2, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 4, 0, 2, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 30, ("1,3") := 0, ("2,1") := 0, ("2,2") := 44, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 30,
            ("1,3") := 36,
            ("2,1") := 30,
            ("2,2") := 44,
            ("3,1") := 36
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 30, ("2,2") := 44, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 16, ("1,2") := 0, ("1,3") := 46, ("2,1") := 0, ("2,2") := 44, ("3,1") := 46 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 1, 12 ],
          ("numerator") := [ 2, 0, 2, 0, 2, 2, 2, 2, 0, 2, 0, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 2, 4, 0, 4, 0, 4, 4, 2, 4, 0, 4, 2, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 4, 0, 8, 0, 6, 0, 4, 0, 4 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 4, 0, 8, 0, 6, 0, 4, 0, 4 ]
        )
      )
    )
  ]
);
