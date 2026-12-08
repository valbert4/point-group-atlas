# 2D9d-1p (2D_9d1'): data/json/2D9d-1p.json as a GAP record.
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
      ("class") := "C9",
      ("element_order") := 36,
      ("inverse_class") := "bC9",
      ("power_map") := "bC92"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC9",
      ("element_order") := 36,
      ("inverse_class") := "C9",
      ("power_map") := "bC92"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C92",
      ("element_order") := 36,
      ("inverse_class") := "bC92",
      ("power_map") := "bC94"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC92",
      ("element_order") := 36,
      ("inverse_class") := "C92",
      ("power_map") := "bC94"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C3",
      ("element_order") := 12,
      ("inverse_class") := "bC3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC3",
      ("element_order") := 12,
      ("inverse_class") := "C3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C94",
      ("element_order") := 36,
      ("inverse_class") := "bC94",
      ("power_map") := "C9"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC94",
      ("element_order") := 36,
      ("inverse_class") := "C94",
      ("power_map") := "C9"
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
      ("class") := "S18",
      ("element_order") := 36,
      ("inverse_class") := "bS18",
      ("power_map") := "C9"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS18",
      ("element_order") := 36,
      ("inverse_class") := "S18",
      ("power_map") := "C9"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S6",
      ("element_order") := 12,
      ("inverse_class") := "bS6",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS6",
      ("element_order") := 12,
      ("inverse_class") := "S6",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S185",
      ("element_order") := 36,
      ("inverse_class") := "bS185",
      ("power_map") := "bC94"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS185",
      ("element_order") := 36,
      ("inverse_class") := "S185",
      ("power_map") := "bC94"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S187",
      ("element_order") := 36,
      ("inverse_class") := "bS187",
      ("power_map") := "bC92"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS187",
      ("element_order") := 36,
      ("inverse_class") := "S187",
      ("power_map") := "bC92"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sd",
      ("element_order") := 2,
      ("inverse_class") := "sd",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "bsd",
      ("element_order") := 2,
      ("inverse_class") := "bsd",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "E3g",
      "E4g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "1E9hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "1E9hu"
    ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E9hg",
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
        ("a") := "A2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E9hu",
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
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/27/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E7hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E7hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/37/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E5hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/44/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/45/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E5hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/54/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/56/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/57/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E9hg",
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
        ("a") := "A2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/93/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E9hu",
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
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/96/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/97/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/97/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/98/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/99/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/99/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E7hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/102/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/103/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/103/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/104/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/104/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/105/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/105/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E7hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/108/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/108/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/109/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/109/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/110/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/110/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/111/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/111/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E5hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/114/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/114/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/115/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/115/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/116/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/116/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/117/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/117/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E5hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/120/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/121/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/121/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/122/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/122/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/123/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/123/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/126/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/126/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/127/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/127/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/128/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/128/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/129/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/129/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/132/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/132/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/133/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/133/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/134/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/134/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/135/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/135/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/138/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/138/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/139/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/139/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/140/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/140/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/141/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/141/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 )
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
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/144/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/144/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/145/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/145/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/146/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/147/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/147/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E4g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E4g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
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
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/150/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/150/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/151/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/151/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/152/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/152/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/153/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/153/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E4u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E4u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/156/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/156/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/156/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/157/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/157/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/158/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/158/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/161/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/161/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/162/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/162/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/162/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/163/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/163/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/164/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/164/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/167/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/167/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/167/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/168/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/168/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E2g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E2g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/171/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/171/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/172/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/172/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/173/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/173/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/173/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/174/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/174/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E2u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E2u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/177/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/177/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/177/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/180/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/180/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/181/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/181/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/182/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/182/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/183/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/183/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/183/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A1g",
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
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "A2g",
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
        ("a") := "1E9hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E4u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E4u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E2u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E2u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A1u",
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
            ("c") := "A1u",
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
            ("N") := 2,
            ("c") := "A2u",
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
            ("c") := "A2u",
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
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/201/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/201/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/201/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/202/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/202/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/203/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/203/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/204/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/204/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E4g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E4g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/207/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/207/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/207/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/208/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/208/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/209/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/209/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/212/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/212/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/212/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/213/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/213/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E2g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E2g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/216/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/216/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9d#/clebsch_gordan/products/216/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1g",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E9hu",
        ("b") := "1E9hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A1g",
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
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "A2g",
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
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [
        2,
        -2,
        -1*E(9)^4+-1*E(9)^5,
        E(9)^4+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        1,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        0,
        2,
        -2,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        1,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        E(9)^4+E(9)^5,
        0
      ],
      [ 2, -2, 1, -1, -1, 1, -2, 2, -1, 1, 0, 2, -2, -1, 1, -2, 2, -1, 1, 1, -1, 0 ],
      [
        2,
        -2,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        1,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        0,
        2,
        -2,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        1,
        -1,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        0
      ],
      [
        2,
        -2,
        -1*E(9)+E(9)^2+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        1,
        -1,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        0,
        2,
        -2,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        1,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, 0, 2, -2, 2, -2, -2, 2, 2, -2, -2, 2, 0 ],
      [
        2,
        -2,
        -1*E(9)^4+-1*E(9)^5,
        E(9)^4+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        1,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        0,
        -2,
        2,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        -1,
        1,
        -1*E(9)+E(9)^2+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        0
      ],
      [ 2, -2, 1, -1, -1, 1, -2, 2, -1, 1, 0, -2, 2, 1, -1, 2, -2, 1, -1, -1, 1, 0 ],
      [
        2,
        -2,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        1,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        0,
        -2,
        2,
        -1*E(9)+E(9)^2+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1,
        1,
        -1*E(9)^4+-1*E(9)^5,
        E(9)^4+E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        0
      ],
      [
        2,
        -2,
        -1*E(9)+E(9)^2+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+E(9)^4,
        1,
        -1,
        E(9)^4+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        0,
        -2,
        2,
        -1*E(9)^4+-1*E(9)^5,
        E(9)^4+E(9)^5,
        -1,
        1,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+E(9)^5,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, 0, -2, 2, -2, 2, 2, -2, -2, 2, 2, -2, 0 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C9" ],
      [ "bC9" ],
      [ "C92" ],
      [ "bC92" ],
      [ "C3" ],
      [ "bC3" ],
      [ "C94" ],
      [ "bC94" ],
      [ "C2", "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "S18" ],
      [ "bS18" ],
      [ "S6" ],
      [ "bS6" ],
      [ "S185" ],
      [ "bS185" ],
      [ "S187" ],
      [ "bS187" ],
      [ "sd", "bsd" ]
    ],
    ("rows") := [
      [ "E1hg" ],
      [ "E3hg" ],
      [ "E5hg" ],
      [ "E7hg" ],
      [ "1E9hg", "2E9hg" ],
      [ "E1hu" ],
      [ "E3hu" ],
      [ "E5hu" ],
      [ "E7hu" ],
      [ "1E9hu", "2E9hu" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/144/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/156/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hg"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/167/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hg"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/177/couplings/0",
      ("case") := "a",
      ("irrep") := "E7hg"
    ),
    rec( ("case") := "c", ("irrep") := "1E9hg", ("partner") := "2E9hg" ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/201/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/207/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hu"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/212/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hu"
    ),
    rec(
      ("N") := "double/2D9d#/clebsch_gordan/products/216/couplings/0",
      ("case") := "a",
      ("irrep") := "E7hu"
    ),
    rec( ("case") := "c", ("irrep") := "1E9hu", ("partner") := "2E9hu" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "E3g",
      "E4g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "1E9hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "1E9hu"
    ],
    ("products") := [
      rec(
        ("a") := "A1g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E7hg",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E7hg",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E7hg",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E7hg",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E9hg",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hg",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "1E9hu",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9hu",
        ("b") := "1E9hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D9d#",
    ("abstract_type") := "Z_2 x Z_4 x Dih(18)",
    ("centralizer") := rec( ("normalizer_index") := 36, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D9d-1p#",
    ("gap_smallgroup_id") := [ 144, 38 ],
    ("hermann_mauguin") := "^d-9m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_18h1'" ),
    ("symbol") := "2D_9d1'",
    ("symmetry_number") := "rotation/D9d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
          ("degree") := 18
        ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 20
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 40,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 10, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D9d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 18 )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D9d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E9hg",
          ("module") := "double/2D9d#/invariants/binary/semi_invariants/1",
          ("partner") := "2E9hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E9hg",
          ("module") := "double/2D9d#/invariants/binary/semi_invariants/2",
          ("partner") := "1E9hg"
        )
      ]
    ),
    ("molien") := "double/2D9d#/invariants/molien",
    ("two_vectors") := "magnetic/D9d-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D9d-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D9d-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
          ]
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1 ]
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
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 2,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 2,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
          ]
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1 ]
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
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 2,
          ("first_rank_splitting") := rec( ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 2,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 0, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
          ]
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 2, 0, 4, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 6, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 0, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 1, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 3, 0, 1, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 2, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D9d#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 1,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 1,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 2,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 1,
        ("1E9hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 2,
        ("E5hu") := 0,
        ("E7hg") := 2,
        ("E7hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 0
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 2
      ),
      rec(
        ("1E9hg") := 0,
        ("1E9hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 2,
        ("E7hg") := 0,
        ("E7hu") := 2
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D9d-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n46",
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
        ("normalizer") := "n80",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n01" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n01", "n06", "n07" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n02", "n05", "n07" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n03", "n05", "n06" ],
        ("id") := "n19",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n46",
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
        ("normalizer") := "n80",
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
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n80",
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
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n04", "n08" ],
        ("id") := "n23",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n24",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n25",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n26",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n09", "n10", "n11" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n09", "n12", "n13" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n80",
        ("class_size") := 1,
        ("covers") := [ "n10", "n12", "n14" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 8,
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n11", "n12", "n15" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n09", "n14", "n15" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n10", "n13", "n15", "n16", "n17", "n18", "n19" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n11", "n13", "n14" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n08" ],
        ("id") := "n34",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 9,
        ("record") := "double/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n09", "n20" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n10", "n20", "n21", "n22" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n11", "n20" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n12", "n20" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n13", "n20", "n23", "n24" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n14", "n20" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n15", "n20", "n25", "n26" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n16", "n21", "n23", "n25" ],
        ("id") := "n42",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6#",
        ("symbol") := "D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n17", "n21", "n24", "n26" ],
        ("id") := "n43",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6#",
        ("symbol") := "D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n18", "n22", "n23", "n26" ],
        ("id") := "n44",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6b#",
        ("symbol") := "D_3d(S_6)b"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n19", "n22", "n24", "n25" ],
        ("id") := "n45",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6b#",
        ("symbol") := "D_3d(S_6)b"
      ),
      rec(
        ("centralizer") := "n46",
        ("class_size") := 9,
        ("covers") := [ "n27", "n28", "n29", "n30", "n31", "n32", "n33" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n20", "n34" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "double/2C9#",
        ("symbol") := "2C_9"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n21", "n34" ],
        ("id") := "n48",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "double/S18#",
        ("symbol") := "S_18"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n22", "n34" ],
        ("id") := "n49",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "double/S18b#",
        ("symbol") := "S_18b"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n23", "n34" ],
        ("id") := "n50",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "magnetic-double/D9-C9#",
        ("symbol") := "D_9(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n24", "n34" ],
        ("id") := "n51",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "magnetic-double/D9-C9#",
        ("symbol") := "D_9(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n25", "n34" ],
        ("id") := "n52",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "magnetic-double/C9v-C9#",
        ("symbol") := "C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n26", "n34" ],
        ("id") := "n53",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 18,
        ("record") := "magnetic-double/C9v-C9#",
        ("symbol") := "C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n27", "n35", "n36", "n37" ],
        ("id") := "n54",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "double/2D3d#",
        ("symbol") := "2D_3d"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n28", "n35", "n38", "n39" ],
        ("id") := "n55",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "magnetic-double/2D3-1p#",
        ("symbol") := "2D_31'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n29", "n36", "n38", "n40" ],
        ("id") := "n56",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 24,
        ("record") := "magnetic-double/2S6-1p#",
        ("symbol") := "2S_61'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n30", "n37", "n38", "n41" ],
        ("id") := "n57",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "magnetic-double/2C3v-1p#",
        ("symbol") := "2C_3v1'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n31", "n35", "n40", "n41" ],
        ("id") := "n58",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-D3#",
        ("symbol") := "2D_3d(D_3)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n32", "n36", "n39", "n41", "n42", "n43", "n44", "n45" ],
        ("id") := "n59",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-S6#",
        ("symbol") := "2D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n33", "n37", "n39", "n40" ],
        ("id") := "n60",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-C3v#",
        ("symbol") := "2D_3d(C_3v)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n35", "n47" ],
        ("id") := "n61",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "double/2D9#",
        ("symbol") := "2D_9"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n36", "n47", "n48", "n49" ],
        ("id") := "n62",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "double/2S18#",
        ("symbol") := "2S_18"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n37", "n47" ],
        ("id") := "n63",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "double/2C9v#",
        ("symbol") := "2C_9v"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n38", "n47" ],
        ("id") := "n64",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/2C9-1p#",
        ("symbol") := "2C_91'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n39", "n47", "n50", "n51" ],
        ("id") := "n65",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/2D9-C9#",
        ("symbol") := "2D_9(C_9)"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n40", "n47" ],
        ("id") := "n66",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/2S18-C9#",
        ("symbol") := "2S_18(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n41", "n47", "n52", "n53" ],
        ("id") := "n67",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/2C9v-C9#",
        ("symbol") := "2C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n42", "n48", "n50", "n52" ],
        ("id") := "n68",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/D9d-S18#",
        ("symbol") := "D_9d(S_18)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n43", "n48", "n51", "n53" ],
        ("id") := "n69",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/D9d-S18#",
        ("symbol") := "D_9d(S_18)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n44", "n49", "n50", "n53" ],
        ("id") := "n70",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/D9d-S18b#",
        ("symbol") := "D_9d(S_18)b"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n45", "n49", "n51", "n52" ],
        ("id") := "n71",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 36,
        ("record") := "magnetic-double/D9d-S18b#",
        ("symbol") := "D_9d(S_18)b"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 3,
        ("covers") := [ "n46", "n54", "n55", "n56", "n57", "n58", "n59", "n60" ],
        ("id") := "n72",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n39",
        ("normal") := false,
        ("normalizer") := "n72",
        ("order") := 48,
        ("record") := "magnetic-double/2D3d-1p#",
        ("symbol") := "2D_3d1'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n54", "n61", "n62", "n63" ],
        ("id") := "n73",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n40",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "double/2D9d#",
        ("symbol") := "2D_9d"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n55", "n61", "n64", "n65" ],
        ("id") := "n74",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n41",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2D9-1p#",
        ("symbol") := "2D_91'"
      ),
      rec(
        ("centralizer") := "n75",
        ("class_size") := 1,
        ("covers") := [ "n56", "n62", "n64", "n66" ],
        ("id") := "n75",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2S18-1p#",
        ("symbol") := "2S_181'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n57", "n63", "n64", "n67" ],
        ("id") := "n76",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n43",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2C9v-1p#",
        ("symbol") := "2C_9v1'"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n58", "n61", "n66", "n67" ],
        ("id") := "n77",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n44",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2D9d-D9#",
        ("symbol") := "2D_9d(D_9)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n59", "n62", "n65", "n67", "n68", "n69", "n70", "n71" ],
        ("id") := "n78",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2D9d-S18#",
        ("symbol") := "2D_9d(S_18)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n60", "n63", "n65", "n66" ],
        ("id") := "n79",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n46",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 72,
        ("record") := "magnetic-double/2D9d-C9v#",
        ("symbol") := "2D_9d(C_9v)"
      ),
      rec(
        ("centralizer") := "n29",
        ("class_size") := 1,
        ("covers") := [ "n72", "n73", "n74", "n75", "n76", "n77", "n78", "n79" ],
        ("id") := "n80",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n47",
        ("normal") := true,
        ("normalizer") := "n80",
        ("order") := 144,
        ("record") := "magnetic-double/2D9d-1p#",
        ("symbol") := "2D_9d1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E9hg", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E9hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D9d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D9d-1p#/corepresentations",
  ("vector_products") := "magnetic/D9d-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 3, ("2,1") := 0, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E9hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 3, ("2,1") := 0, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E9hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 17, ("1,3") := 0, ("2,1") := 0, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 17, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 20, ("2,1") := 0, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
        )
      )
    )
  ]
);
