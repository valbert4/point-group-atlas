# 2D8h-D4h (2D_8h(D_4h)): data/json/2D8h-D4h.json as a GAP record.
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
      ("class") := "C2pp",
      ("element_order") := 2,
      ("inverse_class") := "C2pp",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S8",
      ("element_order") := 16,
      ("inverse_class") := "bS8",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS8",
      ("element_order") := 16,
      ("inverse_class") := "S8",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S83",
      ("element_order") := 16,
      ("inverse_class") := "bS83",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS83",
      ("element_order") := 16,
      ("inverse_class") := "S83",
      ("power_map") := "bC4"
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
    ("corepresentations") := [ "A1g", "A2g", "B1g", "E1g", "A1u", "A2u", "B1u", "E1u", "E1hg", "E3hg", "E1hu", "E3hu" ],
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/3/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/6/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1hg",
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
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/16/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1hu",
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
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/18/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/20/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/21/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/22/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/23/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/24/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/25/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/26/couplings/0",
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
            ("pointer") := "double/2D4h#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/40/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1g",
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
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1u",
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
            ("c") := "A2u",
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
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/42/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "B1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "B1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1u",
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
            ("c") := "A2u",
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
            ("c") := "E1u",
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
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/47/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4h#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1g",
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
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1g",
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
            ("c") := "A2g",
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
            ("c") := "E1g",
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
      [ 2, -2, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0, 0, 2, -2, 0, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0 ],
      [ 2, -2, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0, 0, 2, -2, 0, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0 ],
      [ 2, -2, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0, 0, -2, 2, 0, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0 ],
      [ 2, -2, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0, 0, -2, 2, 0, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C4" ],
      [ "bC4" ],
      [ "C2" ],
      [ "C2p", "C2pp" ],
      [ "i" ],
      [ "bi" ],
      [ "sh" ],
      [ "S4" ],
      [ "bS4" ],
      [ "sv", "sd" ]
    ],
    ("rows") := [ [ "E1hg" ], [ "E3hg" ], [ "E1hu" ], [ "E3hu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3hg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3hu"
    )
  ],
  ("frame") := "magnetic/D8h-D4h#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1g", "A2g", "B1g", "E1g", "A1u", "A2u", "B1u", "E1u", "E1hg", "E3hg", "E1hu", "E3hu" ],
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
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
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
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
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
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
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
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "B1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "B1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D8h#",
    ("H") := "double/2D4h#",
    ("abstract_type") := "Z_2 x QD_32",
    ("centralizer") := rec( ("normalizer_index") := 16, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D8h-D4h#",
    ("gap_smallgroup_id") := [ 64, 187 ],
    ("hermann_mauguin") := "^d8'/mmm'",
    ("magnetic_type") := "III",
    ("node") := "n36",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_8h1'" ),
    ("symbol") := "2D_8h(D_4h)",
    ("symmetry_number") := "rotation/D8h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 8 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 10
        )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 20,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 5, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D4h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D4h#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B1g",
          ("module") := "double/2D4h#/invariants/binary/semi_invariants/1",
          ("partner") := "B2g"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B2g",
          ("module") := "double/2D4h#/invariants/binary/semi_invariants/2",
          ("partner") := "B1g"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2D4h#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D8h-D4h#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D8h-D4h#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D8h-D4h.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1hg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E3hg",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("electric-toroidal") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1hu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E3hu",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("electric-toroidal") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 0, 1, 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 2, 0, 0, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E3g", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 2, 0, 6, 0, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 0, 6, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 8, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 4, 0, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 2, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 0, 4 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1hg",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3hg",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E1hu",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3hu",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 20, 21, 18, 19, 22, 23, 32, 33, 34, 35, 40, 41, 42, 43, 48, 49, 52, 53, 50, 51, 54, 55 ]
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
      ("sign") := 1
    ),
    rec(
      ("class") := "C2pp",
      ("elements") := [ 24, 25, 26, 27, 28, 29, 30, 31 ],
      ("sign") := -1
    ),
    rec( ("class") := "i", ("elements") := [ 32 ], ("sign") := 1 ),
    rec( ("class") := "bi", ("elements") := [ 33 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 34, 35 ], ("sign") := 1 ),
    rec( ("class") := "S8", ("elements") := [ 36, 38 ], ("sign") := -1 ),
    rec( ("class") := "bS8", ("elements") := [ 37, 39 ], ("sign") := -1 ),
    rec( ("class") := "S4", ("elements") := [ 40, 42 ], ("sign") := 1 ),
    rec( ("class") := "bS4", ("elements") := [ 41, 43 ], ("sign") := 1 ),
    rec( ("class") := "S83", ("elements") := [ 44, 46 ], ("sign") := -1 ),
    rec( ("class") := "bS83", ("elements") := [ 45, 47 ], ("sign") := -1 ),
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
                ("corepresentation") := "E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(32)^7, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^7, ("function") := "s", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^15, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^15, ("function") := "p_z", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^7, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^7, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^5, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^13, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^5, ("function") := "p_y", ("twoMs") := 1 )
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
                ("corepresentation") := "E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(32)^7, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^7, ("function") := "d_z2", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^7, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^7, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^5, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^13, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^5, ("function") := "d_zx", ("twoMs") := 1 )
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
                ("corepresentation") := "E3hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^5, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^13, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^5, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(32)^13, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(32)^5, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^13, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(32)^5, ("function") := "d_xy", ("twoMs") := -1 )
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
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^15, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^15, ("function") := "f_z3", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^7, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^15, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^7, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^5, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^13, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^5, ("function") := "f_yz2", ("twoMs") := 1 )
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
                ("corepresentation") := "E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^5, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^13, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(32)^5, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^5, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(32)^13, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^5, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(32)^13, ("function") := "f_xyz", ("twoMs") := -1 )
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
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^15, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^15, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^13, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^13, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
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
          ("corepresentation") := "E1hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^7, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^7, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hg",
      ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3hg",
      ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^13, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^13, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hg",
      ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^15, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^15, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E7hg",
      ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^7, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^7, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3hu",
      ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^13, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^13, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hu",
      ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^15, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^15, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E7hu",
      ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^7, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^7, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^15, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^5, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 3 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^13, ("twoM") := 21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^13, ("twoM") := -21 ) ], ("mu") := 2 )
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
      rec( ("E1hg") := 1, ("E1hu") := 0, ("E3hg") := 0, ("E3hu") := 0 ),
      rec( ("E1hg") := 1, ("E1hu") := 0, ("E3hg") := 1, ("E3hu") := 0 ),
      rec( ("E1hg") := 1, ("E1hu") := 0, ("E3hg") := 2, ("E3hu") := 0 ),
      rec( ("E1hg") := 2, ("E1hu") := 0, ("E3hg") := 2, ("E3hu") := 0 ),
      rec( ("E1hg") := 3, ("E1hu") := 0, ("E3hg") := 2, ("E3hu") := 0 ),
      rec( ("E1hg") := 3, ("E1hu") := 0, ("E3hg") := 3, ("E3hu") := 0 ),
      rec( ("E1hg") := 3, ("E1hu") := 0, ("E3hg") := 4, ("E3hu") := 0 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1hg") := 0, ("E1hu") := 1, ("E3hg") := 0, ("E3hu") := 0 ),
      rec( ("E1hg") := 0, ("E1hu") := 1, ("E3hg") := 0, ("E3hu") := 1 ),
      rec( ("E1hg") := 0, ("E1hu") := 1, ("E3hg") := 0, ("E3hu") := 2 ),
      rec( ("E1hg") := 0, ("E1hu") := 2, ("E3hg") := 0, ("E3hu") := 2 ),
      rec( ("E1hg") := 0, ("E1hu") := 3, ("E3hg") := 0, ("E3hu") := 2 ),
      rec( ("E1hg") := 0, ("E1hu") := 3, ("E3hg") := 0, ("E3hu") := 3 ),
      rec( ("E1hg") := 0, ("E1hu") := 3, ("E3hg") := 0, ("E3hu") := 4 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D8h-D4h#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n44",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n44",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 8,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n24",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n44",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n44",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 8,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n24",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 4,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 4,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n35",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n44",
        ("class_size") := 1,
        ("covers") := [ "n01", "n03", "n04" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 4,
        ("covers") := [ "n01" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 4,
        ("covers") := [ "n01", "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n35",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 8,
        ("covers") := [ "n02", "n03", "n05" ],
        ("id") := "n13",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n24",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 8,
        ("covers") := [ "n02", "n04", "n05" ],
        ("id") := "n14",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n24",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n06" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n06", "n07" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n40",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n42",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n06", "n09", "n10" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n06" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 8,
        ("record") := "double/2S4#",
        ("symbol") := "2S_4"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n06", "n11" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n40",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n06", "n12" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n42",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 4,
        ("covers") := [ "n07", "n09", "n11" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 4,
        ("covers") := [ "n07", "n10", "n11" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n24",
        ("class_size") := 4,
        ("covers") := [ "n08", "n09", "n12", "n13", "n14" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n35",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 4,
        ("covers") := [ "n08", "n10", "n12" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n35",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n15" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2C8-C4#",
        ("symbol") := "2C_8(C_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n15", "n16" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n15", "n17" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-C4#",
        ("symbol") := "2D_4(C_4)"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n15", "n18", "n19" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "double/2C4h#",
        ("symbol") := "2C_4h"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n15" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2S8-C4#",
        ("symbol") := "2S_8(C_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n15", "n20" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "double/2C4v#",
        ("symbol") := "2C_4v"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n15", "n21" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C4#",
        ("symbol") := "2C_4v(C_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n16", "n18", "n20", "n22", "n23" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n40",
        ("order") := 16,
        ("record") := "double/2D2h#",
        ("symbol") := "2D_2h"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n16", "n19", "n20" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n40",
        ("order") := 16,
        ("record") := "double/2D2d#",
        ("symbol") := "2D_2d"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n17", "n18", "n21", "n24", "n25" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n42",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n17", "n19", "n21" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n42",
        ("order") := 16,
        ("record") := "magnetic-double/2D2d-S4#",
        ("symbol") := "2D_2d(S_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n26", "n27", "n28" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2D8-D4#",
        ("symbol") := "2D_8(D_4)"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n26", "n29", "n30" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2C8h-C4h#",
        ("symbol") := "2C_8h(C_4h)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n26", "n31", "n32" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2C8v-C4v#",
        ("symbol") := "2C_8v(C_4v)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n27", "n29", "n31", "n33", "n34" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "double/2D4h#",
        ("symbol") := "2D_4h"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n27", "n30", "n32" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2D4d-D4#",
        ("symbol") := "2D_4d(D_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n28", "n29", "n32", "n35", "n36" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2D4h-C4h#",
        ("symbol") := "2D_4h(C_4h)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n28", "n30", "n31" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 32,
        ("record") := "magnetic-double/2D4d-C4v#",
        ("symbol") := "2D_4d(C_4v)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n37", "n38", "n39", "n40", "n41", "n42", "n43" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n44",
        ("order") := 64,
        ("record") := "magnetic-double/2D8h-D4h#",
        ("symbol") := "2D_8h(D_4h)"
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
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D4h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D8h-D4h#/corepresentations",
  ("vector_products") := "magnetic/D8h-D4h#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 13, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 13, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 13, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 5, ("2,1") := 0, ("2,2") := 13, ("3,1") := 5 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hg",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 1, 0, 1, 1, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 13, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 13, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 13, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 5, ("2,1") := 0, ("2,2") := 13, ("3,1") := 5 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hu",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 1, 0, 1, 1, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 9, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 8, ("2,1") := 0, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 20, ("1,3") := 0, ("2,1") := 0, ("2,2") := 40, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 20,
            ("1,3") := 32,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 20, ("2,2") := 40, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 0, ("1,3") := 28, ("2,1") := 0, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 2, 0, 2 ] )
      )
    )
  ]
);
