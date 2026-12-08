# 2C12h-1p (2C_12h1'): data/json/2C12h-1p.json as a GAP record.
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
      ("class") := "C6",
      ("element_order") := 6,
      ("inverse_class") := "bC65",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC6",
      ("element_order") := 6,
      ("inverse_class") := "C65",
      ("power_map") := "bC3"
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
      ("ambivalent") := true,
      ("class") := "C2",
      ("element_order") := 2,
      ("inverse_class") := "C2",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bC2",
      ("element_order") := 2,
      ("inverse_class") := "bC2",
      ("power_map") := "E"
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
      ("class") := "C65",
      ("element_order") := 6,
      ("inverse_class") := "bC6",
      ("power_map") := "bC32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC65",
      ("element_order") := 6,
      ("inverse_class") := "C6",
      ("power_map") := "bC32"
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
      ("class") := "S3",
      ("element_order") := 6,
      ("inverse_class") := "bS35",
      ("power_map") := "bC32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS3",
      ("element_order") := 6,
      ("inverse_class") := "S35",
      ("power_map") := "bC32"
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
      ("class") := "S35",
      ("element_order") := 6,
      ("inverse_class") := "bS3",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS35",
      ("element_order") := 6,
      ("inverse_class") := "S3",
      ("power_map") := "bC3"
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
      "1E3g",
      "1E4g",
      "1E5g",
      "Au",
      "Bu",
      "1E1u",
      "1E2u",
      "1E3u",
      "1E4u",
      "1E5u",
      "1E1hg",
      "1E3hg",
      "1E5hg",
      "1E7hg",
      "1E9hg",
      "1E11hg",
      "1E1hu",
      "1E3hu",
      "1E5hu",
      "1E7hu",
      "1E9hu",
      "1E11hu"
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/10/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/12/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/14/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/22/couplings/0",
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
            ("c") := "1E11hg",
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
        ("a") := "Bg",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "Bg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "Bg",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "Bg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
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
        ("a") := "Bg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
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
        ("a") := "Bg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "Bg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "Bg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "Bg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "Bg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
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
        ("a") := "Bg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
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
        ("a") := "1E1g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/48/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/50/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E1g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/60/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/62/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E2g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/96/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/98/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/100/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E2g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E2g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/108/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/110/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/112/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/114/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E2g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E3g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E3g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E3g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E3g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/156/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/158/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/160/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E3g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E3g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E4g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/192/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/194/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E4g",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E4g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E4g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "1E4g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/204/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/206/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E4g",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E4g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E4g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "1E5g",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/240/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E5g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E5g",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E5g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "1E5g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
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
        ("a") := "1E5g",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/252/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E5g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E5g",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E5g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "1E5g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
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
        ("a") := "Au",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/288/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/290/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/292/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/294/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/296/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/298/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/300/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/302/couplings/0",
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
            ("pointer") := "double/2C12h#/clebsch_gordan/products/304/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/306/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/308/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/310/couplings/0",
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
            ("c") := "1E11hu",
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
        ("a") := "Bu",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "Bu",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "Bu",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "Bu",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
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
        ("a") := "Bu",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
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
        ("a") := "Bu",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "Bu",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "Bu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "Bu",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "Bu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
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
        ("a") := "Bu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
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
        ("a") := "1E1u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/336/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/338/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/340/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/342/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/344/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E1u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/348/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/350/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/352/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/354/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/356/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E2u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/384/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/386/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/388/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/390/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E2u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E2u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/396/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/398/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/400/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/402/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E2u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E3u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/432/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/434/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/436/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E3u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E3u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E3u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/444/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/446/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/448/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E3u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E3u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E4u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/480/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/482/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E4u",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E4u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E4u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "1E4u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/492/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/494/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E4u",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E4u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E4u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "1E5u",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/528/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hu",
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
        ("a") := "1E5u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hu",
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
        ("a") := "1E5u",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hu",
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
        ("a") := "1E5u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hu",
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
        ("a") := "1E5u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hu",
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
        ("a") := "1E5u",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/540/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E11hg",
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
        ("a") := "1E5u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E9hg",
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
        ("a") := "1E5u",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E7hg",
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
        ("a") := "1E5u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5hg",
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
        ("a") := "1E5u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3hg",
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
        ("a") := "1E1hg",
        ("b") := "1E1hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/576/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/578/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/580/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/582/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/584/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E5g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/588/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/590/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/592/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/594/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/596/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E5u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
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
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/623/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/625/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/627/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5g",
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
        ("a") := "1E3hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/633/couplings/0",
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/635/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/637/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/639/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E3u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E5hg",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/666/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5g",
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
        ("a") := "1E5hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4g",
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
        ("a") := "1E5hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/674/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/676/couplings/0",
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/678/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E5hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4u",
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
        ("a") := "1E7hg",
        ("b") := "1E7hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E5g",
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
        ("a") := "1E7hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4g",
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
        ("a") := "1E7hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3g",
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
        ("a") := "1E7hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/711/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/713/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E1u",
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
        ("a") := "1E7hg",
        ("b") := "1E7hu",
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E7hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4u",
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
        ("a") := "1E7hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3u",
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
        ("a") := "1E9hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E3g",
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
        ("a") := "1E9hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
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
        ("a") := "1E9hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/744/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E3u",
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
        ("a") := "1E9hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E9hg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4u",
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
        ("a") := "1E9hg",
        ("b") := "1E9hu",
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3u",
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
        ("a") := "1E9hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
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
        ("a") := "1E11hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E1g",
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
        ("a") := "1E11hg",
        ("b") := "1E1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bu",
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
            ("c") := "Bu",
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
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E11hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5u",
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
        ("a") := "1E11hg",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4u",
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
        ("a") := "1E11hg",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3u",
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
        ("a") := "1E11hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2u",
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
        ("a") := "1E11hg",
        ("b") := "1E11hu",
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
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/798/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/800/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/802/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/804/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/806/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E5g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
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
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/821/couplings/0",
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
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/823/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/825/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E4g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5g",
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
        ("a") := "1E5hu",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C12h#/clebsch_gordan/products/840/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Bg",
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
            ("c") := "Bg",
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
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E5g",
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
        ("a") := "1E5hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4g",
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
        ("a") := "1E7hu",
        ("b") := "1E7hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E5g",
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
        ("a") := "1E7hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E4g",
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
        ("a") := "1E7hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3g",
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
        ("a") := "1E9hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E3g",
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
        ("a") := "1E9hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2g",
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
        ("a") := "1E11hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "Ag",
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
            ("c") := "Ag",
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
            ("c") := "1E1g",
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
        0,
        2,
        -2,
        0,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7,
        1,
        -1,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7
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
        0,
        2,
        -2,
        0,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -2,
        2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0,
        0,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3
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
        0,
        2,
        -2,
        0,
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        1,
        -1,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7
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
        0,
        2,
        -2,
        0,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7,
        1,
        -1,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7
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
        0,
        2,
        -2,
        0,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -2,
        2,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0,
        0,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3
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
        0,
        2,
        -2,
        0,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7,
        1,
        -1,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7
      ],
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
        0,
        -2,
        2,
        0,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7,
        -1,
        1,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7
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
        0,
        -2,
        2,
        0,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        2,
        -2,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0,
        0,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3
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
        0,
        -2,
        2,
        0,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        E(24)+E(24)^3+-1*E(24)^7,
        -1,
        1,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        -1*E(24)^5+E(24)^7,
        E(24)^5+-1*E(24)^7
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
        0,
        -2,
        2,
        0,
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7,
        -1,
        1,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7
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
        0,
        -2,
        2,
        0,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        2,
        -2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0,
        0,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3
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
        0,
        -2,
        2,
        0,
        E(24)^5+-1*E(24)^7,
        -1*E(24)^5+E(24)^7,
        -1,
        1,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        E(24)+E(24)^3+-1*E(24)^7,
        -1*E(24)+-1*E(24)^3+E(24)^7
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
      [ "C2", "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "sh", "bsh" ],
      [ "S12", "S1211" ],
      [ "bS12", "bS1211" ],
      [ "S6", "S65" ],
      [ "bS6", "bS65" ],
      [ "S4", "S43" ],
      [ "bS4", "bS43" ],
      [ "S3", "S35" ],
      [ "bS3", "bS35" ],
      [ "S125", "S127" ],
      [ "bS125", "bS127" ]
    ],
    ("rows") := [
      [ "1E1hg", "2E1hg" ],
      [ "1E3hg", "2E3hg" ],
      [ "1E5hg", "2E5hg" ],
      [ "1E7hg", "2E7hg" ],
      [ "1E9hg", "2E9hg" ],
      [ "1E11hg", "2E11hg" ],
      [ "1E1hu", "2E1hu" ],
      [ "1E3hu", "2E3hu" ],
      [ "1E5hu", "2E5hu" ],
      [ "1E7hu", "2E7hu" ],
      [ "1E9hu", "2E9hu" ],
      [ "1E11hu", "2E11hu" ]
    ]
  ),
  ("corepresentations") := [
    rec( ("case") := "c", ("irrep") := "1E1hg", ("partner") := "2E1hg" ),
    rec( ("case") := "c", ("irrep") := "1E3hg", ("partner") := "2E3hg" ),
    rec( ("case") := "c", ("irrep") := "1E5hg", ("partner") := "2E5hg" ),
    rec( ("case") := "c", ("irrep") := "1E7hg", ("partner") := "2E7hg" ),
    rec( ("case") := "c", ("irrep") := "1E9hg", ("partner") := "2E9hg" ),
    rec( ("case") := "c", ("irrep") := "1E11hg", ("partner") := "2E11hg" ),
    rec( ("case") := "c", ("irrep") := "1E1hu", ("partner") := "2E1hu" ),
    rec( ("case") := "c", ("irrep") := "1E3hu", ("partner") := "2E3hu" ),
    rec( ("case") := "c", ("irrep") := "1E5hu", ("partner") := "2E5hu" ),
    rec( ("case") := "c", ("irrep") := "1E7hu", ("partner") := "2E7hu" ),
    rec( ("case") := "c", ("irrep") := "1E9hu", ("partner") := "2E9hu" ),
    rec( ("case") := "c", ("irrep") := "1E11hu", ("partner") := "2E11hu" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "Ag",
      "Bg",
      "1E1g",
      "1E2g",
      "1E3g",
      "1E4g",
      "1E5g",
      "Au",
      "Bu",
      "1E1u",
      "1E2u",
      "1E3u",
      "1E4u",
      "1E5u",
      "1E1hg",
      "1E3hg",
      "1E5hg",
      "1E7hg",
      "1E9hg",
      "1E11hg",
      "1E1hu",
      "1E3hu",
      "1E5hu",
      "1E7hu",
      "1E9hu",
      "1E11hu"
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
        ("b") := "1E7hg",
        ("terms") := [ rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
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
        ("a") := "Ag",
        ("b") := "1E7hu",
        ("terms") := [ rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ag",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E7hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E7hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1g",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2g",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3g",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4g",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5g",
        ("b") := "1E11hu",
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
        ("b") := "1E7hg",
        ("terms") := [ rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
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
        ("a") := "Au",
        ("b") := "1E7hu",
        ("terms") := [ rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Au",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E7hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E1hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E7hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Bu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1u",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2u",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3u",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E4u",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E1hg",
        ("terms") := [
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5u",
        ("b") := "1E11hu",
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
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hg",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E7hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hg",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "Au", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E1hu",
        ("terms") := [
          rec( ("corepresentation") := "Bu", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E11hu",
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
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E3hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "Bg", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hu",
        ("b") := "1E7hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E7hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E9hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E11hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C12h#",
    ("abstract_type") := "Z_24 x Z_2 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C12h-1p#",
    ("gap_smallgroup_id") := [ 96, 176 ],
    ("hermann_mauguin") := "^d12/m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_12h1'",
    ("symmetry_number") := "rotation/C12h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := 1, ("generator") := 3 ) ],
          ("degree") := 24
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ -1, 1 ] )
          ],
          ("degree") := 24,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 48,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 24, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C12h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("generator") := 1 ), rec( ("e") := 1, ("generator") := 2 ) ],
              ("degree") := 12
            ),
            rec(
              ("components") := [
                rec( ("generator") := 1, ("q") := [ 1, 1 ] ),
                rec( ("generator") := 2, ("q") := [ -1, 1 ] )
              ],
              ("degree") := 12,
              ("factor") := E(4)
            )
          ],
          ("irrep") := "Bg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/1",
          ("partner") := "2E1g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/2",
          ("partner") := "1E1g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/3",
          ("partner") := "2E2g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/4",
          ("partner") := "1E2g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/5",
          ("partner") := "2E3g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/6",
          ("partner") := "1E3g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E4g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/7",
          ("partner") := "2E4g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E4g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/8",
          ("partner") := "1E4g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/9",
          ("partner") := "2E5g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5g",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/10",
          ("partner") := "1E5g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/11",
          ("partner") := "2E1hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/12",
          ("partner") := "1E1hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/13",
          ("partner") := "2E3hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/14",
          ("partner") := "1E3hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/15",
          ("partner") := "2E5hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/16",
          ("partner") := "1E5hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E7hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/17",
          ("partner") := "2E7hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E7hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/18",
          ("partner") := "1E7hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E9hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/19",
          ("partner") := "2E9hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E9hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/20",
          ("partner") := "1E9hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E11hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/21",
          ("partner") := "2E11hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E11hg",
          ("module") := "double/2C12h#/invariants/binary/semi_invariants/22",
          ("partner") := "1E11hg"
        )
      ]
    ),
    ("molien") := "double/2C12h#/invariants/molien",
    ("two_vectors") := "magnetic/C12h-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C12h-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C12h-1p.json.gz",
    ("levels") := [
      rec(
        ("blocks") := [ "1E1hg", "2E1hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3hg", "2E3hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E3hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E5hg", "2E5hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E5hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E7hg", "2E7hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E7hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E9hg", "2E9hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E9hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E11hg", "2E11hg" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E11hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E1hu", "2E1hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3hu", "2E3hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E3hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E5hu", "2E5hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E5hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E7hu", "2E7hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E7hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E9hu", "2E9hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E9hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E11hu", "2E11hu" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E11hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
          )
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
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "Ag", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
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
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 4, 0, 0, 0, 0, 0, 0, 0, 2, 0, 4 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 4, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 6, 0, 4, 0, 0, 0, 0, 0, 2, 0, 6, 0, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 0, 6, 0, 2, 0, 0, 0, 0, 0, 4, 0, 6 ]
          )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2C12h#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("1E7hg") := 1,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("1E7hg") := 1,
        ("1E7hu") := 0,
        ("1E9hg") := 1,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 1,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("1E7hg") := 1,
        ("1E7hu") := 0,
        ("1E9hg") := 1,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 2,
        ("1E11hu") := 0,
        ("1E1hg") := 1,
        ("1E1hu") := 0,
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("1E7hg") := 1,
        ("1E7hu") := 0,
        ("1E9hg") := 1,
        ("1E9hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("1E7hg") := 0,
        ("1E7hu") := 0,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("1E7hg") := 0,
        ("1E7hu") := 1,
        ("1E9hg") := 0,
        ("1E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("1E7hg") := 0,
        ("1E7hu") := 1,
        ("1E9hg") := 0,
        ("1E9hu") := 1
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 1,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("1E7hg") := 0,
        ("1E7hu") := 1,
        ("1E9hg") := 0,
        ("1E9hu") := 1
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 2,
        ("1E1hg") := 0,
        ("1E1hu") := 1,
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("1E7hg") := 0,
        ("1E7hu") := 1,
        ("1E9hg") := 0,
        ("1E9hu") := 1
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C12h-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01", "n06", "n07" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n02", "n05", "n07" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n03", "n05", "n06" ],
        ("id") := "n19",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n01", "n08" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n02", "n08" ],
        ("id") := "n21",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "double/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n03", "n08" ],
        ("id") := "n22",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n23",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "magnetic-double/C6-C3#",
        ("symbol") := "C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n04", "n08" ],
        ("id") := "n24",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "magnetic-double/C6-C3#",
        ("symbol") := "C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n25",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n26",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09", "n10", "n11" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "double/2S4#",
        ("symbol") := "2S_4"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09", "n12", "n13" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n10", "n12", "n14" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n11", "n12", "n15" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09", "n14", "n15" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n10", "n13", "n15", "n16", "n17", "n18", "n19" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n11", "n13", "n14" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 8,
        ("record") := "magnetic-double/2S4-C2#",
        ("symbol") := "2S_4(C_2)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n09", "n20" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n10", "n20", "n21", "n22" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n11", "n20" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "double/2C3h#",
        ("symbol") := "2C_3h"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n12", "n20" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n13", "n20", "n23", "n24" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/2C6-C3#",
        ("symbol") := "2C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n14", "n20" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n15", "n20", "n25", "n26" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/2C3h-C3#",
        ("symbol") := "2C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n17", "n21", "n23", "n26" ],
        ("id") := "n45",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6#",
        ("symbol") := "C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n16", "n21", "n24", "n25" ],
        ("id") := "n46",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6#",
        ("symbol") := "C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n19", "n22", "n23", "n25" ],
        ("id") := "n47",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6b#",
        ("symbol") := "C_6h(S_6)b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n18", "n22", "n24", "n26" ],
        ("id") := "n48",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6b#",
        ("symbol") := "C_6h(S_6)b"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n27", "n28", "n29" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "double/2C4h#",
        ("symbol") := "2C_4h"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n27", "n30", "n33" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2C4-1p#",
        ("symbol") := "2C_41'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n28", "n30", "n31", "n32", "n34", "n35", "n36" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n29", "n30", "n37" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2S4-1p#",
        ("symbol") := "2S_41'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n27", "n34", "n37" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-C4#",
        ("symbol") := "2C_4h(C_4)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n28", "n33", "n37" ],
        ("id") := "n54",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-C2h#",
        ("symbol") := "2C_4h(C_2h)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n29", "n33", "n34" ],
        ("id") := "n55",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-S4#",
        ("symbol") := "2C_4h(S_4)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n27", "n38" ],
        ("id") := "n56",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "double/2C12#",
        ("symbol") := "2C_12"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n28", "n38", "n39", "n40" ],
        ("id") := "n57",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "double/2C6h#",
        ("symbol") := "2C_6h"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n29", "n38" ],
        ("id") := "n58",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "double/2S12#",
        ("symbol") := "2S_12"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n30", "n38", "n41", "n42" ],
        ("id") := "n59",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C6-1p#",
        ("symbol") := "2C_61'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n31", "n39", "n41", "n43" ],
        ("id") := "n60",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2S6-1p#",
        ("symbol") := "2S_61'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n32", "n40", "n41", "n44" ],
        ("id") := "n61",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n39",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C3h-1p#",
        ("symbol") := "2C_3h1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n33", "n38" ],
        ("id") := "n62",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n40",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C12-C6#",
        ("symbol") := "2C_12(C_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n34", "n38", "n43", "n44" ],
        ("id") := "n63",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n41",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-C6#",
        ("symbol") := "2C_6h(C_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n35", "n39", "n42", "n44", "n45", "n46", "n47", "n48" ],
        ("id") := "n64",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-S6#",
        ("symbol") := "2C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n36", "n40", "n42", "n43" ],
        ("id") := "n65",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n43",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-C3h#",
        ("symbol") := "2C_6h(C_3h)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n37", "n38" ],
        ("id") := "n66",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n44",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 24,
        ("record") := "magnetic-double/2S12-C6#",
        ("symbol") := "2S_12(C_6)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n49", "n50", "n51", "n52", "n53", "n54", "n55" ],
        ("id") := "n67",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 32,
        ("record") := "magnetic-double/2C4h-1p#",
        ("symbol") := "2C_4h1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n49", "n56", "n57", "n58" ],
        ("id") := "n68",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n46",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "double/2C12h#",
        ("symbol") := "2C_12h"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n50", "n56", "n59", "n62" ],
        ("id") := "n69",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n47",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2C12-1p#",
        ("symbol") := "2C_121'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n51", "n57", "n59", "n60", "n61", "n63", "n64", "n65" ],
        ("id") := "n70",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n48",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2C6h-1p#",
        ("symbol") := "2C_6h1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n52", "n58", "n59", "n66" ],
        ("id") := "n71",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n49",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2S12-1p#",
        ("symbol") := "2S_121'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n53", "n56", "n63", "n66" ],
        ("id") := "n72",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n50",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2C12h-C12#",
        ("symbol") := "2C_12h(C_12)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n54", "n57", "n62", "n66" ],
        ("id") := "n73",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n51",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2C12h-C6h#",
        ("symbol") := "2C_12h(C_6h)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n55", "n58", "n62", "n63" ],
        ("id") := "n74",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n52",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 48,
        ("record") := "magnetic-double/2C12h-S12#",
        ("symbol") := "2C_12h(S_12)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n67", "n68", "n69", "n70", "n71", "n72", "n73", "n74" ],
        ("id") := "n75",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n53",
        ("normal") := true,
        ("normalizer") := "n75",
        ("order") := 96,
        ("record") := "magnetic-double/2C12h-1p#",
        ("symbol") := "2C_12h1'"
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
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E7hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E7hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E11hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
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
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E7hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E7hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E11hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "Ag", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C12h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C12h-1p#/corepresentations",
  ("vector_products") := "magnetic/C12h-1p#/fusion",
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
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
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
      ("level") := "1E3hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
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
      ("level") := "1E5hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 1, 1 ]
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
      ("level") := "1E7hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 1, 1 ]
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
      ("level") := "1E9hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E11hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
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
      ("level") := "1E3hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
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
      ("level") := "1E5hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 1, 1 ]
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
      ("level") := "1E7hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 2, 0, 0, 0, 0, 1, 1 ]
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
      ("level") := "1E9hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 0, 1, 1 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E11hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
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
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 16, ("2,1") := 0, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1 ]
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
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 12 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 6, 4, 4, 0, 0, 0, 0, 0, 2, 2, 6, 4, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 0, 0, 0, 0, 0, 0, 2, 0, 4 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 0, 4, 0, 0, 0, 0, 0, 0, 0, 2, 0, 4 ]
        )
      )
    )
  ]
);
