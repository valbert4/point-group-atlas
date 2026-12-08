# 2D5d-1p (2D_5d1'): data/json/2D5d-1p.json as a GAP record.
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
      ("inverse_class") := "bC5",
      ("power_map") := "bC52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC5",
      ("element_order") := 20,
      ("inverse_class") := "C5",
      ("power_map") := "bC52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C52",
      ("element_order") := 20,
      ("inverse_class") := "bC52",
      ("power_map") := "C5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC52",
      ("element_order") := 20,
      ("inverse_class") := "C52",
      ("power_map") := "C5"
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
      ("class") := "S10",
      ("element_order") := 20,
      ("inverse_class") := "bS10",
      ("power_map") := "C5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS10",
      ("element_order") := 20,
      ("inverse_class") := "S10",
      ("power_map") := "C5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S103",
      ("element_order") := 20,
      ("inverse_class") := "bS103",
      ("power_map") := "bC52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS103",
      ("element_order") := 20,
      ("inverse_class") := "S103",
      ("power_map") := "bC52"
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
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E1hg",
      "E3hg",
      "1E5hg",
      "E1hu",
      "E3hu",
      "1E5hu"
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/6/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E5hg",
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
        ("a") := "A2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/12/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E5hu",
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
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/16/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/17/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E5hg",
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
        ("a") := "E1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/20/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/21/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E5hu",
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
        ("a") := "E2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/24/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E5hg",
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
        ("a") := "E2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/28/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/29/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E5hu",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/32/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E5hg",
        ("couplings") := [
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/34/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/36/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E5hu",
        ("couplings") := [
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/38/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/40/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E5hg",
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
        ("a") := "A2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/44/couplings/0",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E5hu",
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
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/48/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E5hg",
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
        ("a") := "E1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/52/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E5hu",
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
        ("a") := "E2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/56/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/57/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E5hg",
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
        ("a") := "E2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/60/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E5hu",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/64/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/64/couplings/2",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/65/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E5hg",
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
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/68/couplings/2",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E5hu",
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
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/72/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E5hg",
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
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/75/couplings/1",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/76/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/76/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E5hu",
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
        ("a") := "1E5hg",
        ("b") := "1E5hg",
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
        ("a") := "1E5hg",
        ("b") := "E1hu",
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
        ("a") := "1E5hg",
        ("b") := "E3hu",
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
        ("a") := "1E5hg",
        ("b") := "1E5hu",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/90/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/90/couplings/2",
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
            ("pointer") := "double/2D5d#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/91/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E5hu",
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
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/94/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/94/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D5d#/clebsch_gordan/products/94/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E5hu",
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
        ("a") := "1E5hu",
        ("b") := "1E5hu",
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
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0,
        2,
        -2,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        0
      ],
      [
        2,
        -2,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0,
        2,
        -2,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, 0, 2, -2, 2, -2, -2, 2, 0 ],
      [
        2,
        -2,
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0,
        -2,
        2,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0
      ],
      [
        2,
        -2,
        1+E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0,
        -2,
        2,
        -1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, 0, -2, 2, -2, 2, 2, -2, 0 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C5" ],
      [ "bC5" ],
      [ "C52" ],
      [ "bC52" ],
      [ "C2", "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "S10" ],
      [ "bS10" ],
      [ "S103" ],
      [ "bS103" ],
      [ "sd", "bsd" ]
    ],
    ("rows") := [
      [ "E1hg" ],
      [ "E3hg" ],
      [ "1E5hg", "2E5hg" ],
      [ "E1hu" ],
      [ "E3hu" ],
      [ "1E5hu", "2E5hu" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D5d#/clebsch_gordan/products/64/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := "double/2D5d#/clebsch_gordan/products/72/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hg"
    ),
    rec( ("case") := "c", ("irrep") := "1E5hg", ("partner") := "2E5hg" ),
    rec(
      ("N") := "double/2D5d#/clebsch_gordan/products/90/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := "double/2D5d#/clebsch_gordan/products/94/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hu"
    ),
    rec( ("case") := "c", ("irrep") := "1E5hu", ("partner") := "2E5hu" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E1hg",
      "E3hg",
      "1E5hg",
      "E1hu",
      "E3hu",
      "1E5hu"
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
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E5hu",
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
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E5hu",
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
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E5hg",
        ("b") := "1E5hu",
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
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E5hu",
        ("b") := "1E5hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D5d#",
    ("abstract_type") := "Z_2 x Z_4 x Dih(10)",
    ("centralizer") := rec( ("normalizer_index") := 20, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D5d-1p#",
    ("gap_smallgroup_id") := [ 80, 36 ],
    ("hermann_mauguin") := "^d-5m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_10h1'" ),
    ("symbol") := "2D_5d1'",
    ("symmetry_number") := "rotation/D5d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
          ("degree") := 10
        ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 12
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 6, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D5d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 10 )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D5d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E5hg",
          ("module") := "double/2D5d#/invariants/binary/semi_invariants/1",
          ("partner") := "2E5hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E5hg",
          ("module") := "double/2D5d#/invariants/binary/semi_invariants/2",
          ("partner") := "1E5hg"
        )
      ]
    ),
    ("molien") := "double/2D5d#/invariants/molien",
    ("two_vectors") := "magnetic/D5d-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D5d-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D5d-1p.json.gz",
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
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 0, 2, 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2 ]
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 0, 1, 0, 2, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 1, 0, 1, 0, 2, 0, 1 ]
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
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 3, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 3, 0, 0, 0, 2 ]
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
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 0, 2, 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2 ]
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 0, 1, 0, 2, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 1, 0, 1, 0, 2, 0, 1 ]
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
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 3, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 3, 0, 0, 0, 2 ]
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
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 10 ], ("numerator") := [ 0, 2, 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 1, 0, 2, 0, 0, 0, 2 ]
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
            rec( ("corepresentation") := "E2g", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 2, 0, 4, 0, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 8, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 4, 0, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 2, 0, 3, 0, 2, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 4 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D5d#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 0,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("E1hg") := 2,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("E1hg") := 3,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 1,
        ("1E5hu") := 0,
        ("E1hg") := 3,
        ("E1hu") := 0,
        ("E3hg") := 3,
        ("E3hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 0
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 2
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 2,
        ("E3hg") := 0,
        ("E3hu") := 2
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 3,
        ("E3hg") := 0,
        ("E3hu") := 2
      ),
      rec(
        ("1E5hg") := 0,
        ("1E5hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 3,
        ("E3hg") := 0,
        ("E3hu") := 3
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D5d-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n01" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n01", "n06", "n07" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n15",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n02", "n05", "n07" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n03", "n05", "n06" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n19",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 5,
        ("record") := "double/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n08", "n09", "n10" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n08", "n11", "n12" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n09", "n11", "n13" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n10", "n11", "n14" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n08", "n13", "n14" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n09", "n12", "n14", "n15", "n16", "n17", "n18" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n10", "n12", "n13" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01", "n19" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "double/2C5#",
        ("symbol") := "2C_5"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n02", "n19" ],
        ("id") := "n28",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "double/S10#",
        ("symbol") := "S_10"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n03", "n19" ],
        ("id") := "n29",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "double/S10b#",
        ("symbol") := "S_10b"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n04", "n19" ],
        ("id") := "n30",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic-double/D5-C5#",
        ("symbol") := "D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n05", "n19" ],
        ("id") := "n31",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic-double/D5-C5#",
        ("symbol") := "D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n06", "n19" ],
        ("id") := "n32",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic-double/C5v-C5#",
        ("symbol") := "C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n07", "n19" ],
        ("id") := "n33",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic-double/C5v-C5#",
        ("symbol") := "C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n34",
        ("class_size") := 5,
        ("covers") := [ "n20", "n21", "n22", "n23", "n24", "n25", "n26" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n08", "n27" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "double/2D5#",
        ("symbol") := "2D_5"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n09", "n27", "n28", "n29" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "double/2S10#",
        ("symbol") := "2S_10"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n10", "n27" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "double/2C5v#",
        ("symbol") := "2C_5v"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n11", "n27" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/2C5-1p#",
        ("symbol") := "2C_51'"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n12", "n27", "n30", "n31" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/2D5-C5#",
        ("symbol") := "2D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n13", "n27" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/2S10-C5#",
        ("symbol") := "2S_10(C_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n14", "n27", "n32", "n33" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/2C5v-C5#",
        ("symbol") := "2C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n15", "n28", "n30", "n32" ],
        ("id") := "n42",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/D5d-S10#",
        ("symbol") := "D_5d(S_10)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n16", "n28", "n31", "n33" ],
        ("id") := "n43",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/D5d-S10#",
        ("symbol") := "D_5d(S_10)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n17", "n29", "n30", "n33" ],
        ("id") := "n44",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/D5d-S10b#",
        ("symbol") := "D_5d(S_10)b"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n18", "n29", "n31", "n32" ],
        ("id") := "n45",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic-double/D5d-S10b#",
        ("symbol") := "D_5d(S_10)b"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n20", "n35", "n36", "n37" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "double/2D5d#",
        ("symbol") := "2D_5d"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n21", "n35", "n38", "n39" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2D5-1p#",
        ("symbol") := "2D_51'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n22", "n36", "n38", "n40" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2S10-1p#",
        ("symbol") := "2S_101'"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n23", "n37", "n38", "n41" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2C5v-1p#",
        ("symbol") := "2C_5v1'"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n24", "n35", "n40", "n41" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2D5d-D5#",
        ("symbol") := "2D_5d(D_5)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n25", "n36", "n39", "n41", "n42", "n43", "n44", "n45" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2D5d-S10#",
        ("symbol") := "2D_5d(S_10)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n26", "n37", "n39", "n40" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic-double/2D5d-C5v#",
        ("symbol") := "2D_5d(C_5v)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 1,
        ("covers") := [ "n34", "n46", "n47", "n48", "n49", "n50", "n51", "n52" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 80,
        ("record") := "magnetic-double/2D5d-1p#",
        ("symbol") := "2D_5d1'"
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
        rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E5hg", ("multiplicity") := 2 ) ],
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
        rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E5hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E5hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D5d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D5d-1p#/corepresentations",
  ("vector_products") := "magnetic/D5d-1p#/fusion",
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
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 2, 1, 1, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 6, ("1,3") := 4, ("2,1") := 6, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 1, 1, 1, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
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
      ("level") := "1E5hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 3, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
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
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 2, 1, 1, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 6, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 6, ("1,3") := 4, ("2,1") := 6, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 6, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 1, 0, 2, 0, 1, 1, 1, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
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
      ("level") := "1E5hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 3, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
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
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 2, 1, 1, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 20, ("1,3") := 0, ("2,1") := 0, ("2,2") := 26, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 20, ("1,3") := 20, ("2,1") := 20, ("2,2") := 26, ("3,1") := 20 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 20, ("2,2") := 26, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 0, ("1,3") := 28, ("2,1") := 0, ("2,2") := 26, ("3,1") := 28 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 2, 1, 2, 2, 2, 1, 2 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 4, 2, 4, 2, 4, 3, 4, 2, 4, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 0, 2, 0, 2, 0, 3, 0, 2, 0, 1 ]
        )
      )
    )
  ]
);
