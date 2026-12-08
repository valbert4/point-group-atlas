# 2D11d-1p (2D_11d1'): data/json/2D11d-1p.json as a GAP record.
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
      ("class") := "C11",
      ("element_order") := 44,
      ("inverse_class") := "bC11",
      ("power_map") := "bC112"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC11",
      ("element_order") := 44,
      ("inverse_class") := "C11",
      ("power_map") := "bC112"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C112",
      ("element_order") := 44,
      ("inverse_class") := "bC112",
      ("power_map") := "bC114"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC112",
      ("element_order") := 44,
      ("inverse_class") := "C112",
      ("power_map") := "bC114"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C113",
      ("element_order") := 44,
      ("inverse_class") := "bC113",
      ("power_map") := "C115"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC113",
      ("element_order") := 44,
      ("inverse_class") := "C113",
      ("power_map") := "C115"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C114",
      ("element_order") := 44,
      ("inverse_class") := "bC114",
      ("power_map") := "C113"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC114",
      ("element_order") := 44,
      ("inverse_class") := "C114",
      ("power_map") := "C113"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C115",
      ("element_order") := 44,
      ("inverse_class") := "bC115",
      ("power_map") := "C11"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC115",
      ("element_order") := 44,
      ("inverse_class") := "C115",
      ("power_map") := "C11"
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
      ("class") := "S22",
      ("element_order") := 44,
      ("inverse_class") := "bS22",
      ("power_map") := "C11"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS22",
      ("element_order") := 44,
      ("inverse_class") := "S22",
      ("power_map") := "C11"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S223",
      ("element_order") := 44,
      ("inverse_class") := "bS223",
      ("power_map") := "C113"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS223",
      ("element_order") := 44,
      ("inverse_class") := "S223",
      ("power_map") := "C113"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S225",
      ("element_order") := 44,
      ("inverse_class") := "bS225",
      ("power_map") := "C115"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS225",
      ("element_order") := 44,
      ("inverse_class") := "S225",
      ("power_map") := "C115"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S227",
      ("element_order") := 44,
      ("inverse_class") := "bS227",
      ("power_map") := "bC114"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS227",
      ("element_order") := 44,
      ("inverse_class") := "S227",
      ("power_map") := "bC114"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S229",
      ("element_order") := 44,
      ("inverse_class") := "bS229",
      ("power_map") := "bC112"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS229",
      ("element_order") := 44,
      ("inverse_class") := "S229",
      ("power_map") := "bC112"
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
      "E5g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E5u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "E9hg",
      "1E11hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "E9hu",
      "1E11hu"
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/7/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/9/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/12/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/14/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/15/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/16/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E11hg",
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
        ("a") := "A2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/21/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/22/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/23/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E11hu",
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
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/28/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/29/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/30/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E9hg",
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
            ("c") := "E9hg",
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
        ("a") := "E1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/35/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/36/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/37/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E9hu",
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
            ("c") := "E9hu",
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
        ("a") := "E2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/42/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/43/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/44/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/45/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E11hg",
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
        ("a") := "E2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/49/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/50/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/51/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/52/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E11hu",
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
        ("a") := "E3g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/56/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/57/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/58/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/59/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E11hg",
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
        ("a") := "E3g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/63/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/64/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/65/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E11hu",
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
        ("a") := "E4g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/70/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/71/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/72/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/73/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E11hg",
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
        ("a") := "E4g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/77/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/78/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/79/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/80/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/81/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E11hu",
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
        ("a") := "E5g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/84/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/85/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/86/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/87/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/88/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "1E11hg",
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
        ("a") := "E5g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/91/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/92/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/93/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/93/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/94/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/94/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/95/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/95/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "1E11hu",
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
        ("a") := "A1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/98/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/99/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/100/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/101/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/103/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/105/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/106/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/107/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/108/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/109/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/110/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/112/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/113/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/114/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/115/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/116/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E11hg",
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
        ("a") := "A2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/119/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/120/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/121/couplings/0",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/122/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/123/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E11hu",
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
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/126/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/126/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/127/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/127/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/128/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/128/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/129/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/129/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/130/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/130/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E9hu",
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
            ("c") := "E9hu",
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
        ("a") := "E1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/133/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/133/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/134/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/134/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/135/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/135/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/136/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/136/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/137/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/137/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E9hg",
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
            ("c") := "E9hg",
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
        ("a") := "E2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/140/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/140/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/141/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/141/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/142/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/142/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/143/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/143/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/144/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E11hg",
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
        ("a") := "E2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/147/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/147/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/148/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/149/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/149/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/150/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/151/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/151/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E11hu",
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
        ("a") := "E3u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/154/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/154/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/155/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/155/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/156/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/156/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/157/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/157/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/158/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/158/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E11hg",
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
        ("a") := "E3u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/161/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/161/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/162/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/162/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/163/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/163/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/164/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/164/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/165/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/165/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E11hu",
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
        ("a") := "E4u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/168/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/168/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/169/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/169/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/170/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/170/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/171/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/171/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/172/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/172/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E11hg",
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
        ("a") := "E4u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/175/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/175/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/176/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/176/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/177/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/177/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/178/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/178/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/179/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/179/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E11hu",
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
        ("a") := "E5u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/182/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/182/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/183/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/183/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/184/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/184/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/185/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/185/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/186/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/186/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "1E11hg",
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
        ("a") := "E5u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/189/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E11hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/189/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/190/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/190/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/191/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/191/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/192/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/192/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/193/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/193/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "1E11hu",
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
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/196/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/196/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/196/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/197/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/197/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/198/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/198/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/199/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/199/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/200/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/200/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E11hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5g",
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
            ("c") := "E5g",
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
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/203/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/203/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/203/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/204/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/204/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/205/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/205/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/206/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/206/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/207/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/207/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5u",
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
            ("c") := "E5u",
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
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/210/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/210/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/210/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/211/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/211/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/212/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/212/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/213/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/213/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E11hg",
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
            ("c") := "E4g",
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
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/216/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/216/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/217/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/217/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/217/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/218/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/218/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/219/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/219/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/220/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/220/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E11hu",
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
            ("c") := "E4u",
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
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/223/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/223/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/223/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/224/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/224/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/225/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/225/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E11hg",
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
            ("c") := "E3g",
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
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/228/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/228/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/229/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/229/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/230/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/230/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/230/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/231/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/231/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/232/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/232/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E11hu",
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
            ("c") := "E3u",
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
        ("b") := "E7hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/235/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/235/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/235/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/236/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/236/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E11hg",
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
            ("c") := "E2g",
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
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/239/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/239/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/240/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/240/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/241/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/241/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/242/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/242/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/242/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/243/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/243/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E11hu",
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
            ("c") := "E2u",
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
        ("a") := "E9hg",
        ("b") := "E9hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/246/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/246/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/246/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "1E11hg",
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
            ("c") := "E1g",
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
        ("a") := "E9hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/249/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/249/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/250/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/250/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/251/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/251/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/252/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/252/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/253/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/253/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/253/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "1E11hu",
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
            ("c") := "E1u",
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
        ("a") := "1E11hg",
        ("b") := "1E11hg",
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
        ("a") := "1E11hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E5u",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E3hu",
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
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
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E5hu",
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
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
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E7hu",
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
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
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E9hu",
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
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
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
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E11hu",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/273/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/273/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/273/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/274/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/274/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/275/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/275/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/276/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/276/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/277/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/277/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E11hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5g",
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
            ("c") := "E5g",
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
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/280/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/280/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/280/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/281/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/281/couplings/1",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/282/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/282/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/283/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/283/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E11hu",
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
            ("c") := "E4g",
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
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/286/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/286/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/286/couplings/2",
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
            ("pointer") := "double/2D11d#/clebsch_gordan/products/287/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/287/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/288/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/288/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "1E11hu",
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
            ("c") := "E3g",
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
        ("a") := "E7hu",
        ("b") := "E7hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/291/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/291/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/291/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/292/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/292/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "1E11hu",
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
            ("c") := "E2g",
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
        ("a") := "E9hu",
        ("b") := "E9hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/295/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/295/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D11d#/clebsch_gordan/products/295/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hu",
        ("b") := "1E11hu",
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
            ("c") := "E1g",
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
        ("a") := "1E11hu",
        ("b") := "1E11hu",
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
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        0,
        2,
        -2,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        0,
        2,
        -2,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        0,
        2,
        -2,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        0,
        2,
        -2,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        0
      ],
      [
        2,
        -2,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        0,
        2,
        -2,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, -2, 2, 0, 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, -2, 2, 0 ],
      [
        2,
        -2,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        0,
        -2,
        2,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        0,
        -2,
        2,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        0,
        -2,
        2,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        0
      ],
      [
        2,
        -2,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        0,
        -2,
        2,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        0
      ],
      [
        2,
        -2,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1*E(11)^2+-1*E(11)^9,
        -1*E(11)^3+-1*E(11)^8,
        E(11)^3+E(11)^8,
        E(11)^4+E(11)^7,
        -1*E(11)^4+-1*E(11)^7,
        -1*E(11)^5+-1*E(11)^6,
        E(11)^5+E(11)^6,
        0,
        -2,
        2,
        E(11)^5+E(11)^6,
        -1*E(11)^5+-1*E(11)^6,
        -1*E(11)^4+-1*E(11)^7,
        E(11)^4+E(11)^7,
        E(11)^3+E(11)^8,
        -1*E(11)^3+-1*E(11)^8,
        -1*E(11)^2+-1*E(11)^9,
        E(11)^2+E(11)^9,
        -1+-1*E(11)^2+-1*E(11)^3+-1*E(11)^4+-1*E(11)^5+-1*E(11)^6+-1*E(11)^7+-1*E(11)^8+-1*E(11)^9,
        1+E(11)^2+E(11)^3+E(11)^4+E(11)^5+E(11)^6+E(11)^7+E(11)^8+E(11)^9,
        0
      ],
      [ 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, -2, 2, 0, -2, 2, 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, 0 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C11" ],
      [ "bC11" ],
      [ "C112" ],
      [ "bC112" ],
      [ "C113" ],
      [ "bC113" ],
      [ "C114" ],
      [ "bC114" ],
      [ "C115" ],
      [ "bC115" ],
      [ "C2", "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "S22" ],
      [ "bS22" ],
      [ "S223" ],
      [ "bS223" ],
      [ "S225" ],
      [ "bS225" ],
      [ "S227" ],
      [ "bS227" ],
      [ "S229" ],
      [ "bS229" ],
      [ "sd", "bsd" ]
    ],
    ("rows") := [
      [ "E1hg" ],
      [ "E3hg" ],
      [ "E5hg" ],
      [ "E7hg" ],
      [ "E9hg" ],
      [ "1E11hg", "2E11hg" ],
      [ "E1hu" ],
      [ "E3hu" ],
      [ "E5hu" ],
      [ "E7hu" ],
      [ "E9hu" ],
      [ "1E11hu", "2E11hu" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/196/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/210/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hg"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/223/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hg"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/235/couplings/0",
      ("case") := "a",
      ("irrep") := "E7hg"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/246/couplings/0",
      ("case") := "a",
      ("irrep") := "E9hg"
    ),
    rec( ("case") := "c", ("irrep") := "1E11hg", ("partner") := "2E11hg" ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/273/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/280/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hu"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/286/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hu"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/291/couplings/0",
      ("case") := "a",
      ("irrep") := "E7hu"
    ),
    rec(
      ("N") := "double/2D11d#/clebsch_gordan/products/295/couplings/0",
      ("case") := "a",
      ("irrep") := "E9hu"
    ),
    rec( ("case") := "c", ("irrep") := "1E11hu", ("partner") := "2E11hu" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "A1g",
      "A2g",
      "E1g",
      "E2g",
      "E3g",
      "E4g",
      "E5g",
      "A1u",
      "A2u",
      "E1u",
      "E2u",
      "E3u",
      "E4u",
      "E5u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E7hg",
      "E9hg",
      "1E11hg",
      "E1hu",
      "E3hu",
      "E5hu",
      "E7hu",
      "E9hu",
      "1E11hu"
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
        ("b") := "E9hg",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hu",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hg",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hu",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5g",
        ("b") := "1E11hu",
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
        ("b") := "E9hg",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hu",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hg",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 ) ]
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
        ("b") := "E9hu",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E9hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E9hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E7hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E7hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E11hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5u",
        ("b") := "1E11hu",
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
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E5g", ("multiplicity") := 2 ) ]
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
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E5u", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E9hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "1E11hg",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hg",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E11hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E5u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E7hu",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "E9hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hg",
        ("b") := "1E11hu",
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
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E5g", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "E7hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7hu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E9hu",
        ("b") := "E9hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9hu",
        ("b") := "1E11hu",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E11hu",
        ("b") := "1E11hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D11d#",
    ("abstract_type") := "Z_2 x Z_4 x Dih(22)",
    ("centralizer") := rec( ("normalizer_index") := 44, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D11d-1p#",
    ("gap_smallgroup_id") := [ 176, 28 ],
    ("hermann_mauguin") := "^d-11m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_22h1'" ),
    ("symbol") := "2D_11d1'",
    ("symmetry_number") := "rotation/D11d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
          ("degree") := 22
        ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 24
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 48,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 12, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D11d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 22 )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D11d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E11hg",
          ("module") := "double/2D11d#/invariants/binary/semi_invariants/1",
          ("partner") := "2E11hg"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E11hg",
          ("module") := "double/2D11d#/invariants/binary/semi_invariants/2",
          ("partner") := "1E11hg"
        )
      ]
    ),
    ("molien") := "double/2D11d#/invariants/molien",
    ("two_vectors") := "magnetic/D11d-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D11d-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D11d-1p.json.gz",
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          )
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
            rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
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
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E9hg",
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          )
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
            rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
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
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E9hu",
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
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
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 0, 0, 1, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 22 ],
            ("numerator") := [ 0, 0, 3, 0, 1, 0, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 0, 0, 2, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D11d#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0,
        ("E9hg") := 1,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 1,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0,
        ("E9hg") := 1,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 1,
        ("1E11hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0,
        ("E7hg") := 1,
        ("E7hu") := 0,
        ("E9hg") := 2,
        ("E9hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 0,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 0,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1,
        ("E9hg") := 0,
        ("E9hu") := 0
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1,
        ("E9hg") := 0,
        ("E9hu") := 1
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1,
        ("E9hg") := 0,
        ("E9hu") := 1
      ),
      rec(
        ("1E11hg") := 0,
        ("1E11hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1,
        ("E7hg") := 0,
        ("E7hu") := 1,
        ("E9hg") := 0,
        ("E9hu") := 2
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D11d-1p#/subgroup_lattice",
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
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n01" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n27",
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
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n27",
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
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n27",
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
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n01", "n06", "n07" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n02", "n04", "n07" ],
        ("id") := "n15",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n02", "n05", "n06" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n03", "n04", "n06" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n03", "n05", "n07" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n08", "n09", "n10" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n08", "n11", "n12" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n09", "n11", "n13" ],
        ("id") := "n21",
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
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n10", "n11", "n14" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n08", "n13", "n14" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n09", "n12", "n14", "n15", "n16", "n17", "n18" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n10", "n12", "n13" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n26",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 11,
        ("record") := "double/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "n27",
        ("class_size") := 11,
        ("covers") := [ "n19", "n20", "n21", "n22", "n23", "n24", "n25" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01", "n26" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "double/2C11#",
        ("symbol") := "2C_11"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n02", "n26" ],
        ("id") := "n29",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "double/S22#",
        ("symbol") := "S_22"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n03", "n26" ],
        ("id") := "n30",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "double/S22b#",
        ("symbol") := "S_22b"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n04", "n26" ],
        ("id") := "n31",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "magnetic-double/D11-C11#",
        ("symbol") := "D_11(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n05", "n26" ],
        ("id") := "n32",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "magnetic-double/D11-C11#",
        ("symbol") := "D_11(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n06", "n26" ],
        ("id") := "n33",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "magnetic-double/C11v-C11#",
        ("symbol") := "C_11v(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n07", "n26" ],
        ("id") := "n34",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 22,
        ("record") := "magnetic-double/C11v-C11#",
        ("symbol") := "C_11v(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n08", "n28" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "double/2D11#",
        ("symbol") := "2D_11"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n09", "n28", "n29", "n30" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "double/2S22#",
        ("symbol") := "2S_22"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n10", "n28" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "double/2C11v#",
        ("symbol") := "2C_11v"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n11", "n28" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/2C11-1p#",
        ("symbol") := "2C_111'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n12", "n28", "n31", "n32" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/2D11-C11#",
        ("symbol") := "2D_11(C_11)"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n13", "n28" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/2S22-C11#",
        ("symbol") := "2S_22(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n14", "n28", "n33", "n34" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/2C11v-C11#",
        ("symbol") := "2C_11v(C_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n15", "n29", "n31", "n34" ],
        ("id") := "n42",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/D11d-S22#",
        ("symbol") := "D_11d(S_22)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n16", "n29", "n32", "n33" ],
        ("id") := "n43",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/D11d-S22#",
        ("symbol") := "D_11d(S_22)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n17", "n30", "n31", "n33" ],
        ("id") := "n44",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/D11d-S22b#",
        ("symbol") := "D_11d(S_22)b"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n18", "n30", "n32", "n34" ],
        ("id") := "n45",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 44,
        ("record") := "magnetic-double/D11d-S22b#",
        ("symbol") := "D_11d(S_22)b"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n19", "n35", "n36", "n37" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "double/2D11d#",
        ("symbol") := "2D_11d"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n20", "n35", "n38", "n39" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2D11-1p#",
        ("symbol") := "2D_111'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n21", "n36", "n38", "n40" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2S22-1p#",
        ("symbol") := "2S_221'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n22", "n37", "n38", "n41" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2C11v-1p#",
        ("symbol") := "2C_11v1'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n23", "n35", "n40", "n41" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2D11d-D11#",
        ("symbol") := "2D_11d(D_11)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n24", "n36", "n39", "n41", "n42", "n43", "n44", "n45" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2D11d-S22#",
        ("symbol") := "2D_11d(S_22)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n25", "n37", "n39", "n40" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 88,
        ("record") := "magnetic-double/2D11d-C11v#",
        ("symbol") := "2D_11d(C_11v)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n27", "n46", "n47", "n48", "n49", "n50", "n51", "n52" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 176,
        ("record") := "magnetic-double/2D11d-1p#",
        ("symbol") := "2D_11d1'"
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
        rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E11hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E11hg", ("multiplicity") := 2 ) ],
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
        rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E11hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E11hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2g", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D11d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D11d-1p#/corepresentations",
  ("vector_products") := "magnetic/D11d-1p#/fusion",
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E7hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E9hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "1E11hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E7hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E9hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "1E11hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 11 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 0, 0, 1, 1, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 22 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
        )
      )
    )
  ]
);
