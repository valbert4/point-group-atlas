# 2D9d-D9 (2D_9d(D_9)): data/json/2D9d-D9.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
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
    ("corepresentations") := [ "A1", "A2", "E1", "E2", "E3", "E4", "E1h", "E3h", "E5h", "E7h", "1E9h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E9h",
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
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/12/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/13/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/14/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/15/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7h",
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
            ("c") := "E7h",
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
        ("a") := "E2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/18/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/19/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/20/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/21/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5h",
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
            ("c") := "E5h",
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
        ("a") := "E3",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/27/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3h",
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
            ("c") := "E3h",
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
        ("a") := "E4",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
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
            ("c") := "E1h",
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
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/36/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/37/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E4",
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
            ("c") := "E4",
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
        ("a") := "E3h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/42/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/44/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3",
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
            ("c") := "E3",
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
        ("a") := "E5h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/47/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E2",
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
            ("c") := "E2",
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
        ("a") := "E7h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D9#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D9#/clebsch_gordan/products/51/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1",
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
            ("c") := "E1",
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
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A1",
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
            ("c") := "A1",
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
            ("c") := "A2",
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
            ("c") := "A2",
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
        0
      ],
      [ 2, -2, 1, -1, -1, 1, -2, 2, -1, 1, 0 ],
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
        0
      ],
      [ 2, -2, -2, 2, 2, -2, -2, 2, 2, -2, 0 ]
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
      [ "C2", "bC2" ]
    ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "E5h" ], [ "E7h" ], [ "1E9h", "2E9h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E7h"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E9h", ("partner") := "2E9h" )
  ],
  ("frame") := "magnetic/D9d-D9#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "E1", "E2", "E3", "E4", "E1h", "E3h", "E5h", "E7h", "1E9h" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E4", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E3", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D9d#",
    ("H") := "double/2D9#",
    ("abstract_type") := "Z_4 x Dih(18)",
    ("centralizer") := rec( ("normalizer_index") := 36, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D9d-D9#",
    ("gap_smallgroup_id") := [ 72, 5 ],
    ("hermann_mauguin") := "^d-9'm'",
    ("magnetic_type") := "III",
    ("node") := "n20",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_18h1'" ),
    ("symbol") := "2D_9d(D_9)",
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
      ("ring") := "double/2D9#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 18 )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D9#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E9h",
          ("module") := "double/2D9#/invariants/binary/semi_invariants/1",
          ("partner") := "2E9h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E9h",
          ("module") := "double/2D9#/invariants/binary/semi_invariants/2",
          ("partner") := "1E9h"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2D9#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("hilbert_series") := "double/2D9#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1E9h", "2E9h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/D9d-D9#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D9d-D9#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D9d-D9.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E4u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E9h", "2E9h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E9h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 2,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 2,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 4, 4, 6, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 3, 2, 4 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 4, 6, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 3, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 3, 1, 1, 0, 1, 1, 3, 3, 4, 2, 2, 0, 0, 0, 2, 2, 4, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 3, 1, 1, 0, 1, 1, 3, 3, 4, 2, 2, 0, 0, 0, 2, 2, 4, 2 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E5h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E4u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E7h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E2u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E9h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 2 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35 ]
  ),
  ("representative") := 36,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C9", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC9", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C92", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC92", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 10, 12 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 11, 13 ], ("sign") := 1 ),
    rec( ("class") := "C94", ("elements") := [ 14, 16 ], ("sign") := 1 ),
    rec( ("class") := "bC94", ("elements") := [ 15, 17 ], ("sign") := 1 ),
    rec(
      ("class") := "C2",
      ("elements") := [ 18, 20, 22, 24, 26, 28, 30, 32, 34 ],
      ("sign") := 1
    ),
    rec(
      ("class") := "bC2",
      ("elements") := [ 19, 21, 23, 25, 27, 29, 31, 33, 35 ],
      ("sign") := 1
    ),
    rec( ("class") := "i", ("elements") := [ 36 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 37 ], ("sign") := -1 ),
    rec( ("class") := "S18", ("elements") := [ 38, 40 ], ("sign") := -1 ),
    rec( ("class") := "bS18", ("elements") := [ 39, 41 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 42, 44 ], ("sign") := -1 ),
    rec( ("class") := "bS6", ("elements") := [ 43, 45 ], ("sign") := -1 ),
    rec( ("class") := "S185", ("elements") := [ 46, 48 ], ("sign") := -1 ),
    rec( ("class") := "bS185", ("elements") := [ 47, 49 ], ("sign") := -1 ),
    rec( ("class") := "S187", ("elements") := [ 50, 52 ], ("sign") := -1 ),
    rec( ("class") := "bS187", ("elements") := [ 51, 53 ], ("sign") := -1 ),
    rec(
      ("class") := "sd",
      ("elements") := [ 54, 56, 58, 60, 62, 64, 66, 68, 70 ],
      ("sign") := -1
    ),
    rec(
      ("class") := "bsd",
      ("elements") := [ 55, 57, 59, 61, 63, 65, 67, 69, 71 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D9d#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1g"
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(4), ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A2u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1u"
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1g"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1g"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E2g"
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(4), ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A2u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E2u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E3u"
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
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hg",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3hg",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hg",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E7hg",
      ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9hg",
      ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3hu",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hu",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E7hu",
      ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9hu",
      ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := 21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(4), ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 2
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D9d#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 0, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 2 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 2, ("E7h") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 0, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 0 ),
      rec( ("1E9h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 2 ),
      rec( ("1E9h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 2, ("E7h") := 2 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D9d-D9#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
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
        ("normalizer") := "n23",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 9,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 9,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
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
        ("normalizer") := "n23",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 3,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n09",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 3,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 9,
        ("covers") := [ "n05", "n06", "n07" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n12",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 9,
        ("record") := "double/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 3,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 3,
        ("covers") := [ "n07", "n08", "n09", "n10" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n08", "n12" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 18,
        ("record") := "double/2C9#",
        ("symbol") := "2C_9"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n09", "n12" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 18,
        ("record") := "magnetic-double/C9v-C9#",
        ("symbol") := "C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n10", "n12" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 18,
        ("record") := "magnetic-double/C9v-C9#",
        ("symbol") := "C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 3,
        ("covers") := [ "n11", "n13", "n14", "n15" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-D3#",
        ("symbol") := "2D_3d(D_3)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n13", "n16" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 36,
        ("record") := "double/2D9#",
        ("symbol") := "2D_9"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 1,
        ("covers") := [ "n14", "n16" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 36,
        ("record") := "magnetic-double/2S18-C9#",
        ("symbol") := "2S_18(C_9)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n15", "n16", "n17", "n18" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 36,
        ("record") := "magnetic-double/2C9v-C9#",
        ("symbol") := "2C_9v(C_9)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n19", "n20", "n21", "n22" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n23",
        ("order") := 72,
        ("record") := "magnetic-double/2D9d-D9#",
        ("symbol") := "2D_9d(D_9)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E9h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D9#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D9d-D9#/corepresentations",
  ("vector_products") := "magnetic/D9d-D9#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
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
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3h",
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
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 3, ("2,1") := 3, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 3, ("2,1") := 1, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5h",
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
          ("numerator") := [ 1, 1, 0, 0, 0, 2, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 6, ("2,1") := 5, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 6, ("2,1") := 1, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7h",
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
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 1, ("1,3") := 8, ("2,1") := 7, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 8, ("2,1") := 1, ("2,2") := 6, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E9h",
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
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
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
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 20, ("2,1") := 17, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 20, ("2,1") := 8, ("2,2") := 23, ("3,1") := 20 ),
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
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 1, 1, 3, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 1, 2, 1, 2 ]
        )
      )
    )
  ]
);
