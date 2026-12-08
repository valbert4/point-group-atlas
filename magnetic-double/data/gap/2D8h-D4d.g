# 2D8h-D4d (2D_8h(D_4d)): data/json/2D8h-D4d.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C8",
      ("element_order") := 16,
      ("inverse_class") := "bC8",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC8",
      ("element_order") := 16,
      ("inverse_class") := "C8",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C83",
      ("element_order") := 16,
      ("inverse_class") := "bC83",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC83",
      ("element_order") := 16,
      ("inverse_class") := "C83",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "C2p",
      ("element_order") := 2,
      ("inverse_class") := "C2p",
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
      ("ambivalent") := true,
      ("class") := "sh",
      ("element_order") := 2,
      ("inverse_class") := "sh",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S4",
      ("element_order") := 8,
      ("inverse_class") := "bS4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS4",
      ("element_order") := 8,
      ("inverse_class") := "S4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sd",
      ("element_order") := 2,
      ("inverse_class") := "sd",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E1h", "E3h", "E5h", "E7h" ],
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/3/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/6/couplings/0",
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
            ("pointer") := "double/2D4d#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(8)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/20/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/21/couplings/1",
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
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 1, ("k") := 1 ) ]
              )
            ],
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
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A2",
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
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/28/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8), ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A2",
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
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(8)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/35/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ) ] )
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
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0,
        0,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        0
      ],
      [
        2,
        -2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0,
        0,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        0
      ],
      [
        2,
        -2,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        0,
        0,
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        0
      ],
      [
        2,
        -2,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        0,
        0,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C4" ],
      [ "bC4" ],
      [ "C2" ],
      [ "C2p" ],
      [ "S8" ],
      [ "bS8" ],
      [ "S83" ],
      [ "bS83" ],
      [ "sd" ]
    ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "E5h" ], [ "E7h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E7h"
    )
  ],
  ("frame") := "magnetic/D8h-D4d#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E1h", "E3h", "E5h", "E7h" ],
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
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D8h#",
    ("H") := "double/2D4d#",
    ("abstract_type") := "Q_32 : Z_2",
    ("centralizer") := rec( ("normalizer_index") := 16, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D8h-D4d#",
    ("gap_smallgroup_id") := [ 64, 189 ],
    ("hermann_mauguin") := "^d8'/m'mm'",
    ("magnetic_type") := "III",
    ("node") := "n39",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_8h1'" ),
    ("symbol") := "2D_8h(D_4d)",
    ("symmetry_number") := "rotation/D8h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 16 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 18 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 36,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 9, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D4d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 16
            )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D4d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 8 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 10
            )
          ],
          ("irrep") := "B1",
          ("module") := "double/2D4d#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 10 )
          ],
          ("irrep") := "B2",
          ("module") := "double/2D4d#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2D4d#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D8h-D4d#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D8h-D4d#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D8h-D4d.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 0, 1, 0, 0, 2 ] )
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
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 0, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 1, 1, 1, 0, 1 ] )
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
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 0, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 1, 1, 1, 0, 1 ] )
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
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 0, 1, 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 0, 1, 0, 0, 2 ] )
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
            rec( ("irrep") := "B1u", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3u", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 1, 4, 4, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 2, 2, 6 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 1, 6, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 2, 1, 2, 3, 0, 4, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 2, 1, 4, 0, 3, 2, 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 4, 1, 2, 3, 1, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 3, 2, 1, 3, 2, 1, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E5h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E7h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3u", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 6, 7, 8, 9, 14, 15, 24, 25, 26, 27, 29, 28, 30, 31, 36, 37, 38, 39, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 48, 49 ]
  ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C8", ("elements") := [ 2, 4 ], ("sign") := -1 ),
    rec( ("class") := "bC8", ("elements") := [ 3, 5 ], ("sign") := -1 ),
    rec( ("class") := "C4", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC4", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C83", ("elements") := [ 10, 12 ], ("sign") := -1 ),
    rec( ("class") := "bC83", ("elements") := [ 11, 13 ], ("sign") := -1 ),
    rec( ("class") := "C2", ("elements") := [ 14, 15 ], ("sign") := 1 ),
    rec(
      ("class") := "C2p",
      ("elements") := [ 16, 17, 18, 19, 20, 21, 22, 23 ],
      ("sign") := -1
    ),
    rec(
      ("class") := "C2pp",
      ("elements") := [ 24, 25, 26, 27, 28, 29, 30, 31 ],
      ("sign") := 1
    ),
    rec( ("class") := "i", ("elements") := [ 32 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 33 ], ("sign") := -1 ),
    rec( ("class") := "sh", ("elements") := [ 34, 35 ], ("sign") := -1 ),
    rec( ("class") := "S8", ("elements") := [ 36, 38 ], ("sign") := 1 ),
    rec( ("class") := "bS8", ("elements") := [ 37, 39 ], ("sign") := 1 ),
    rec( ("class") := "S4", ("elements") := [ 40, 42 ], ("sign") := -1 ),
    rec( ("class") := "bS4", ("elements") := [ 41, 43 ], ("sign") := -1 ),
    rec( ("class") := "S83", ("elements") := [ 44, 46 ], ("sign") := 1 ),
    rec( ("class") := "bS83", ("elements") := [ 45, 47 ], ("sign") := 1 ),
    rec(
      ("class") := "sv",
      ("elements") := [ 48, 49, 50, 51, 52, 53, 54, 55 ],
      ("sign") := 1
    ),
    rec(
      ("class") := "sd",
      ("elements") := [ 56, 57, 58, 59, 60, 61, 62, 63 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D8h#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := E(16)^3, ("function") := "s", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(16), ("function") := "p_z", ("twoMs") := -1 ) ],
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
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(16)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(16), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^5, ("function") := "p_y", ("twoMs") := 1 )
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
                    ("components") := [ rec( ("e") := E(16)^3, ("function") := "d_z2", ("twoMs") := 1 ) ],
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
                      rec( ("e") := -1*E(16)^7, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "d_zx", ("twoMs") := -1 )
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
                      rec( ("e") := E(16)^5, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(16), ("function") := "d_zx", ("twoMs") := 1 )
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
                      rec( ("e") := -1*E(16), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(16)^5, ("function") := "d_xy", ("twoMs") := -1 )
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
                      rec( ("e") := -1*E(16)^7, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(16)^3, ("function") := "d_xy", ("twoMs") := 1 )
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
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(16), ("function") := "f_z3", ("twoMs") := -1 ) ],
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
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(16)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(16), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^5, ("function") := "f_yz2", ("twoMs") := 1 )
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
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(16)^5, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(16), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(16)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(16)^7, ("function") := "f_xyz", ("twoMs") := 1 )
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7hu", ("kappa") := 1 ),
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
                      rec( ("e") := E(16)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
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
                      rec( ("e") := -1*E(16)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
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
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16)^3, ("i") := 2 ) ] )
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
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16), ("i") := 2 ) ] )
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
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 2 ) ] )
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
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 2 ) ] )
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
          ("corepresentation") := "E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E3hu",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hu",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16)^3, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E7hu",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 3 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 3 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 3 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 3 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 3 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := -13 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := -15 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := -13 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 17 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := -13 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 17 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 19 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 17 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16), ("twoM") := 19 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^7, ("twoM") := 21 ) ], ("mu") := 2 )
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
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^5, ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D8h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1h") := 1, ("E3h") := 0, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 0, ("E7h") := 0 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 0 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 2 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 2, ("E7h") := 2 ),
      rec( ("E1h") := 1, ("E3h") := 2, ("E5h") := 2, ("E7h") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1h") := 0, ("E3h") := 0, ("E5h") := 0, ("E7h") := 1 ),
      rec( ("E1h") := 0, ("E3h") := 0, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 0, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 2, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 2, ("E3h") := 2, ("E5h") := 1, ("E7h") := 1 ),
      rec( ("E1h") := 2, ("E3h") := 2, ("E5h") := 2, ("E7h") := 1 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D8h-D4d#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n41",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n41",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n19",
        ("class_size") := 8,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n35",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 8,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n19",
        ("class_size") := 4,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 4,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n41",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n19",
        ("class_size") := 4,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 4,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n05", "n06" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n05", "n07" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08", "n09" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 8,
        ("record") := "magnetic-double/2S4-C2#",
        ("symbol") := "2S_4(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n05", "n10" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n05", "n11" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n19",
        ("class_size") := 4,
        ("covers") := [ "n06", "n08", "n10" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n06", "n09", "n10" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 4,
        ("covers") := [ "n07", "n08", "n11" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n07", "n09", "n11" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n12" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "magnetic-double/2C8-C4#",
        ("symbol") := "2C_8(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n12", "n13" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-C4#",
        ("symbol") := "2D_4(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n12", "n14" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n12", "n15", "n16" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-C4#",
        ("symbol") := "2C_4h(C_4)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n12" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "double/2S8#",
        ("symbol") := "2S_8"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n12", "n17" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "double/2C4v#",
        ("symbol") := "2C_4v"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n12", "n18" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C4#",
        ("symbol") := "2C_4v(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n13", "n15", "n17", "n19", "n20" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n13", "n16", "n17" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 16,
        ("record") := "magnetic-double/2D2d-C2v#",
        ("symbol") := "2D_2d(C_2v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n14", "n15", "n18", "n21", "n22" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-D2#",
        ("symbol") := "2D_2h(D_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n14", "n16", "n18" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 16,
        ("record") := "magnetic-double/2D2d-D2#",
        ("symbol") := "2D_2d(D_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n24", "n25" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2D8-D4#",
        ("symbol") := "2D_8(D_4)"
      ),
      rec(
        ("centralizer") := "n35",
        ("class_size") := 1,
        ("covers") := [ "n23", "n26", "n27" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2C8h-S8#",
        ("symbol") := "2C_8h(S_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n28", "n29" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2C8v-C4v#",
        ("symbol") := "2C_8v(C_4v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n24", "n26", "n28", "n30", "n31" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2D4h-C4v#",
        ("symbol") := "2D_4h(C_4v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n24", "n27", "n29" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2D4d-S8#",
        ("symbol") := "2D_4d(S_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n25", "n26", "n29", "n32", "n33" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "magnetic-double/2D4h-D4#",
        ("symbol") := "2D_4h(D_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n25", "n27", "n28" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 32,
        ("record") := "double/2D4d#",
        ("symbol") := "2D_4d"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n34", "n35", "n36", "n37", "n38", "n39", "n40" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n41",
        ("order") := 64,
        ("record") := "magnetic-double/2D8h-D4d#",
        ("symbol") := "2D_8h(D_4d)"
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
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D4d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D8h-D4d#/corepresentations",
  ("vector_products") := "magnetic/D8h-D4d#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 1, ("2,1") := 1, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 3, ("2,1") := 7, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 1, ("2,1") := 4, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 6, ("2,1") := 4, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 1, ("2,1") := 4, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 6, ("2,1") := 4, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 1, ("2,1") := 1, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 3, ("2,1") := 7, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 1, ("2,1") := 1, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 3, ("2,1") := 7, ("2,2") := 6, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 0, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 17, ("1,3") := 8, ("2,1") := 8, ("2,2") := 23, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 15, ("2,1") := 17, ("2,2") := 23, ("3,1") := 15 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 20, ("2,1") := 3, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 2, 4, 2, 2, 0, 1, 1, 3, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 2, 1, 2, 3, 0, 4, 1, 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 2, 0, 2, 2, 0, 3, 1, 1, 1 ] )
      )
    )
  ]
);
