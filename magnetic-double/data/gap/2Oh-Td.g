# 2Oh-Td (2O_h(T_d)): data/json/2Oh-Td.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C4",
      ("element_order") := 8,
      ("inverse_class") := "bC4",
      ("power_map") := "C23"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC4",
      ("element_order") := 8,
      ("inverse_class") := "C4",
      ("power_map") := "C23"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "C26",
      ("element_order") := 2,
      ("inverse_class") := "C26",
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
      ("ambivalent") := true,
      ("class") := "sh",
      ("element_order") := 2,
      ("inverse_class") := "sh",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E", "T1", "T2", "E1h", "E5h", "G3h" ],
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
            ("pointer") := "double/2Td#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2Td#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("c") := "G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("c") := "G3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("N") := 8,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 8,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/8/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 36,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+-3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -2+-4*E(12)+4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -2+-4*E(12)+4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -3+3*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 12,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 2+2*E(4), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 2+2*E(4), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("N") := 72,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 2+-4*E(12)+-4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 2+-4*E(12)+-4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 24,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 2+-2*E(4), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 2+-2*E(4), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "G3h",
            ("kappa") := 1,
            ("parent_twoJ") := 3,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/11/couplings/2",
            ("separation") := "su2-parent"
          ),
          rec(
            ("c") := "G3h",
            ("kappa") := 2,
            ("parent_twoJ") := 5,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/11/couplings/3",
            ("separation") := "su2-parent"
          )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 12,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 2+2*E(4), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 2+2*E(4), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 36,
            ("c") := "G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+-3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -2+-4*E(12)+4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -2+-4*E(12)+4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := -3+3*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("N") := 24,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 2+-2*E(4), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 2+-2*E(4), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 72,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 2+-4*E(12)+-4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 2+-4*E(12)+-4*E(12)^2+2*E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/14/couplings/2",
            ("separation") := "crossing-symmetric"
          ),
          rec(
            ("c") := "G3h",
            ("kappa") := 2,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/14/couplings/3",
            ("separation") := "crossing-antisymmetric"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "T1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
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
            ("N") := 4,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "T2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("c") := "E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/17/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/17/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "T1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("c") := "E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2Td#/clebsch_gordan/products/19/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2Td#/clebsch_gordan/products/19/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "G3h",
        ("b") := "G3h",
        ("couplings") := [
          rec(
            ("N") := 8,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 1+E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 4, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 8,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1+E(4), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 16,
            ("c") := "E",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 4, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 4, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1+E(4), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 4, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 120,
            ("c") := "T1",
            ("kappa") := 1,
            ("parent_twoJ") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+-3*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -2+-4*E(12)+4*E(12)^2+2*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -3+3*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 2+4*E(12)+-4*E(12)^2+-2*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -3+3*E(4), ("i") := 4, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -3+-3*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 4, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -3+-6*E(12)+6*E(12)^2+3*E(12)^3, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -3+-6*E(12)+6*E(12)^2+3*E(12)^3, ("i") := 4, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "su2-parent"
          ),
          rec(
            ("N") := 160,
            ("c") := "T1",
            ("kappa") := 2,
            ("parent_twoJ") := 6,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 5+-5*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -3+3*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := 1+2*E(12)+-2*E(12)^2+-1*E(12)^3, ("i") := 4, ("k") := 2 ),
                  rec( ("e") := -5+5*E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 5+5*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 3+3*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 4, ("k") := 2 ),
                  rec( ("e") := 5+5*E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -2+2*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -6+6*E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -6+6*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -2+2*E(4), ("i") := 4, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "su2-parent"
          ),
          rec(
            ("N") := 96,
            ("c") := "T2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 3+3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 3+3*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1+2*E(12)+2*E(12)^2+-1*E(12)^3, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := 1+-2*E(12)+-2*E(12)^2+E(12)^3, ("i") := 4, ("k") := 2 ),
                  rec( ("e") := -3+-3*E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 3+-3*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -3+3*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -3+3*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+-2*E(12)+2*E(12)^2+E(12)^3, ("i") := 4, ("k") := 2 ),
                  rec( ("e") := 3+-3*E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -2+4*E(12)+4*E(12)^2+-2*E(12)^3, ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 8,
            ("c") := "T2",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 4, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1+E(4), ("i") := 4, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 2, -2, 1, -1, 0, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0 ],
      [ 2, -2, 1, -1, 0, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0 ],
      [ 4, -4, -1, 1, 0, 0, 0, 0 ]
    ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C3" ], [ "bC3" ], [ "C2" ], [ "S4" ], [ "bS4" ], [ "sd" ] ],
    ("rows") := [ [ "E1h" ], [ "E5h" ], [ "G3h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(4) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(4) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := rec(
        ("N") := 1,
        ("matrix") := [ [ 0, 0, 0, E(4) ], [ 0, 0, -1, 0 ], [ 0, -1*E(4), 0, 0 ], [ 1, 0, 0, 0 ] ]
      ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "G3h"
    )
  ],
  ("frame") := "magnetic/Oh-Td#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "E", "T1", "T2", "E1h", "E5h", "G3h" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "G3h",
        ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "G3h",
        ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T1",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T2",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "G3h", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "G3h",
        ("b") := "G3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T1", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "T2", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Oh#",
    ("H") := "double/2Td#",
    ("abstract_type") := "((Z_4 x Z_2) : Z_2) : S_3",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/Oh-Td#",
    ("gap_smallgroup_id") := [ 96, 192 ],
    ("hermann_mauguin") := "^dm'-3'm",
    ("magnetic_type") := "III",
    ("node") := "n37",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2O_h1'" ),
    ("symbol") := "2O_h(T_d)",
    ("symmetry_number") := "rotation/Oh#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 18 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 36,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 3, 0 ], ("value") := -108 ),
          rec( ("exponents") := [ 3, 1, 0 ], ("value") := 1 )
        ]
      ),
      ("ring") := "double/2Td#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 6 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 12
            )
          ],
          ("irrep") := "A2",
          ("module") := "double/2Td#/invariants/binary/semi_invariants/0"
        )
      ]
    ),
    ("higher") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "G3h",
        ("dim") := 4,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 4 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 5 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 6 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 7 ) ], ("degree") := 8 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 8 ) ], ("degree") := 8 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 9 ) ], ("degree") := 8 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 10 ) ], ("degree") := 8 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 11 ) ], ("degree") := 10 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 12 ) ], ("degree") := 10 )
        ],
        ("ring") := "double/2O#/invariants/higher/0"
      )
    ],
    ("molien") := rec( ("irreps") := "double/2Td#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/Oh-Td#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Oh-Td#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2Oh-Td.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 1, 0, 1, 0, 1 ] )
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
            rec( ("irrep") := "T2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 1, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "G3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "T1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2u", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 3, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 4, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 1, 2, 1, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 1, 2, 1, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 1, 2, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 1, 1, 2, 1, 2 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 1, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "T1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2u", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 3, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 2, 1, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 4, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 2, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 1, 2, 1, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 1, 2, 1, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 1, 2, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 1, 1, 2, 1, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E5h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "G3h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "T1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2u", ("multiplicity") := 2 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [
      0,
      1,
      14,
      15,
      16,
      17,
      18,
      19,
      20,
      21,
      22,
      23,
      24,
      25,
      26,
      27,
      28,
      29,
      30,
      31,
      32,
      33,
      34,
      35,
      50,
      51,
      52,
      53,
      54,
      55,
      56,
      57,
      58,
      59,
      60,
      61,
      84,
      85,
      86,
      87,
      88,
      89,
      90,
      91,
      92,
      93,
      94,
      95
    ]
  ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 2, 4, 6, 8, 10, 12 ], ("sign") := -1 ),
    rec( ("class") := "bC4", ("elements") := [ 3, 5, 7, 9, 11, 13 ], ("sign") := -1 ),
    rec(
      ("class") := "C3",
      ("elements") := [ 14, 16, 18, 20, 22, 24, 26, 28 ],
      ("sign") := 1
    ),
    rec(
      ("class") := "bC3",
      ("elements") := [ 15, 17, 19, 21, 23, 25, 27, 29 ],
      ("sign") := 1
    ),
    rec( ("class") := "C23", ("elements") := [ 30, 31, 32, 33, 34, 35 ], ("sign") := 1 ),
    rec(
      ("class") := "C26",
      ("elements") := [ 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47 ],
      ("sign") := -1
    ),
    rec( ("class") := "i", ("elements") := [ 48 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 49 ], ("sign") := -1 ),
    rec( ("class") := "S4", ("elements") := [ 50, 52, 54, 56, 58, 60 ], ("sign") := 1 ),
    rec( ("class") := "bS4", ("elements") := [ 51, 53, 55, 57, 59, 61 ], ("sign") := 1 ),
    rec(
      ("class") := "S6",
      ("elements") := [ 62, 64, 66, 68, 70, 72, 74, 76 ],
      ("sign") := -1
    ),
    rec(
      ("class") := "bS6",
      ("elements") := [ 63, 65, 67, 69, 71, 73, 75, 77 ],
      ("sign") := -1
    ),
    rec( ("class") := "sh", ("elements") := [ 78, 79, 80, 81, 82, 83 ], ("sign") := -1 ),
    rec(
      ("class") := "sd",
      ("elements") := [ 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95 ],
      ("sign") := 1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2Oh#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := E(16), ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(16), ("function") := "s", ("twoMs") := -1 ) ],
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
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^5, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(16), ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^5, ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^5, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16), ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^5, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "G3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(16)^3, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^7, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^7, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(16)^3, ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "T1u"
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
                ("corepresentation") := "G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(16)^3, ("function") := "d_x2-y2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(16)^3, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(16)^3, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(16)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ) ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "Eg"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := E(16), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^5, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16), ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := E(16), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^5, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -2*E(16)^7, ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^7, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^7, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^3, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2*E(16)^7, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^7, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "T2g"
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
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(16)^5, ("function") := "f_xyz", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(16)^5, ("function") := "f_xyz", ("twoMs") := -1 ) ],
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
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -4*E(16)^5, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := 3*E(16)^5, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -3*E(16), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(16)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(16), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 4*E(16)^5, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(16)^5, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 3*E(16), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(16)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(16), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "G3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 8*E(16)^3, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := -3*E(16)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 3*E(16)^7, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 3*E(16)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -3*E(16)^7, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -3*E(16)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(16)^7, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 8*E(16)^3, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := 3*E(16)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(16)^7, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "T1u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^5, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -4*E(16), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(16), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^5, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^5, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 4*E(16), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(16), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^5, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "G3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 8*E(16)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 8*E(16)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^7, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(16)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "T2u"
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 2 ) ] )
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
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(16), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16), ("i") := 2 ) ] )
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
          ("corepresentation") := "G3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 3 ) ] ),
            rec( ("mu") := 4, ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 4 ) ] )
          ]
        )
      ],
      ("irrep") := "G3hg",
      ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(16), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(16), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hu",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "G3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(16)^3, ("i") := 3 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(16)^3, ("i") := 4 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1*E(16)^3, ("i") := 1 ) ] ),
            rec( ("mu") := 4, ("terms") := [ rec( ("e") := E(16)^3, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "G3hu",
      ("terms") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 44,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -1 ) ], ("mu") := 3 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -3 ) ], ("mu") := 4 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 5 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 3 )
              ],
              ("factor") := E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 1 ) ], ("mu") := 2 ),
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -1 ) ], ("mu") := 3 ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 1 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 7, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 5 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 3 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 3, 1 ], ("twoM") := 3 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 1 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 14, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 14, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 7 )
              ],
              ("factor") := E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -14, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -14, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 5, 1 ], ("twoM") := 7 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := 5 ) ], ("mu") := 4 )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(16)^3, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 6, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -6, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 7 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec( ("components") := [ rec( ("e") := -1*E(16)^3, ("twoM") := -3 ) ], ("mu") := 4 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -6, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -6, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 5, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -22, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := 5 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 11, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 22, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 15, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 21, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -2, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 2, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -21, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 15, 1 ], ("twoM") := 5 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 11, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -26, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -14, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 14, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 26, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := 5 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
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
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -2, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -2, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 7 )
              ],
              ("factor") := E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 13, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -143, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 2, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 2, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -143, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 13, 1 ], ("twoM") := 11 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 57, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 5, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -57, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 33, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -2, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 11, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 22, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 9 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -22, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := 7 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 2, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -33, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 35, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -9, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 5, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -18, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 18, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 7 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -9, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 35, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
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
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 21, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 99, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 7, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 99, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 21, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 13, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -13, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 13, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -13, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 273, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -429, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 91, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 91, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -429, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 273, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 7, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -88, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 11, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -645, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -495, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 425, 1 ], ("twoM") := 9 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 425, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -495, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -645, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 11, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 88, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 13, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 51, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -45, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -17, 1 ], ("twoM") := 9 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 17, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 45, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 3, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -51, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -13, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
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
            rec(
              ("components") := [
                rec( ("q") := [ 51, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 4862, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 952, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 23, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 23, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ 952, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 4862, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 51, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 7, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -212, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -110, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 60, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -60, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 110, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 212, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -7, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -7, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 11, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 364, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -858, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 364, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 17 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ 364, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -858, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 364, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 78, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 229, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 988, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -4290, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -1700, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 37, 1 ], ("twoM") := 17 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 37, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -1700, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -4290, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 988, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 229, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -78, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -7, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -85, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 11 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 56, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 70, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 17 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -70, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -56, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 85, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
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
            rec(
              ("components") := [
                rec( ("q") := [ 39, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -442, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 408, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -408, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 442, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -39, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 15, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 348, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -286, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -84, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 7, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 7, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -84, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -286, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 348, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 15, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ -342, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -152, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -19, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 19, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 152, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 342, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 19 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ -140, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 78, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -572, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 121, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 121, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -572, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 78, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -140, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 51, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 204, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 225, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -1428, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 4862, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -612, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 25, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 25, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -612, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 4862, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -1428, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 225, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 204, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 51, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 115, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 3562, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -362, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ 13, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 2, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 665, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 1001, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 11, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -15, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 15, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -1001, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -665, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -2, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 13, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ -362, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 3562, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 115, 1 ], ("twoM") := 13 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 23, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 140, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -414, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -4, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 5, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -28, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -154, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -76, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ 76, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 154, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 28, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -5, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 4, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 414, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -140, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -23, 1 ], ("twoM") := 13 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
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
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 12, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -26, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 12, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ 12, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -26, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 12, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 39, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ -8398, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -11628, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -513, 1 ], ("twoM") := 13 ),
                rec( ("q") := [ 20, 1 ], ("twoM") := 21 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 20, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ -513, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -11628, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -8398, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 39, 1 ], ("twoM") := 19 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 11, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 259, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 1430, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ -610, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -65, 1 ], ("twoM") := 13 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 21 )
              ],
              ("factor") := -1*E(16)^5,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ 65, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 610, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ -1430, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -259, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ -11, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^5,
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 13, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ 6783, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ -140, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 4655, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -77520, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -58786, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 54264, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -2485, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 2485, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -54264, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 58786, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 77520, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -4655, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 140, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ -6783, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -13, 1 ], ("twoM") := 21 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 64, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ 25225, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 7004, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ 475, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 37235, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -410040, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 803998, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -56032, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 18055, 1 ], ("twoM") := 17 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 18055, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -56032, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 803998, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -410040, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ 37235, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 475, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 7004, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 25225, 1 ], ("twoM") := 13 ),
                rec( ("q") := [ 64, 1 ], ("twoM") := 21 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 57, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ -2042, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ 29318, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 1657, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ 194, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1073, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ -2092, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ -19474, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ -8668, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -23, 1 ], ("twoM") := 17 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 23, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ 8668, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ 19474, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ 2092, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -1073, 1 ], ("twoM") := 15 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 194, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 1657, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ 29318, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -2042, 1 ], ("twoM") := 13 ),
                rec( ("q") := [ 57, 1 ], ("twoM") := 21 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "G3hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := -21 ),
                rec( ("q") := [ 9, 1 ], ("twoM") := -13 ),
                rec( ("q") := [ -126, 1 ], ("twoM") := -5 ),
                rec( ("q") := [ 730, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -99, 1 ], ("twoM") := 11 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 19 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 13, 1 ], ("twoM") := -15 ),
                rec( ("q") := [ 108, 1 ], ("twoM") := -7 ),
                rec( ("q") := [ 126, 1 ], ("twoM") := 1 ),
                rec( ("q") := [ 12, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -3, 1 ], ("twoM") := 17 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -17 ),
                rec( ("q") := [ -12, 1 ], ("twoM") := -9 ),
                rec( ("q") := [ -126, 1 ], ("twoM") := -1 ),
                rec( ("q") := [ -108, 1 ], ("twoM") := 7 ),
                rec( ("q") := [ -13, 1 ], ("twoM") := 15 )
              ],
              ("factor") := -1*E(16)^3,
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 3, 1 ], ("twoM") := -19 ),
                rec( ("q") := [ 99, 1 ], ("twoM") := -11 ),
                rec( ("q") := [ -730, 1 ], ("twoM") := -3 ),
                rec( ("q") := [ 126, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -9, 1 ], ("twoM") := 13 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := 21 )
              ],
              ("factor") := E(16)^3,
              ("mu") := 4
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2Oh#/subduction_basis",
    ("full_set") := "double/2Oh#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1h") := 1, ("E5h") := 0, ("G3h") := 0 ),
      rec( ("E1h") := 0, ("E5h") := 0, ("G3h") := 1 ),
      rec( ("E1h") := 0, ("E5h") := 1, ("G3h") := 1 ),
      rec( ("E1h") := 1, ("E5h") := 1, ("G3h") := 1 ),
      rec( ("E1h") := 1, ("E5h") := 0, ("G3h") := 2 ),
      rec( ("E1h") := 1, ("E5h") := 1, ("G3h") := 2 ),
      rec( ("E1h") := 1, ("E5h") := 2, ("G3h") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1h") := 0, ("E5h") := 1, ("G3h") := 0 ),
      rec( ("E1h") := 0, ("E5h") := 0, ("G3h") := 1 ),
      rec( ("E1h") := 1, ("E5h") := 0, ("G3h") := 1 ),
      rec( ("E1h") := 1, ("E5h") := 1, ("G3h") := 1 ),
      rec( ("E1h") := 0, ("E5h") := 1, ("G3h") := 2 ),
      rec( ("E1h") := 1, ("E5h") := 1, ("G3h") := 2 ),
      rec( ("E1h") := 2, ("E5h") := 1, ("G3h") := 2 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/Oh-Td#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n20",
        ("class_size") := 12,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n20",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n26",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n05",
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
        ("centralizer") := "n20",
        ("class_size") := 6,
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
        ("centralizer") := "n38",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n20",
        ("class_size") := 6,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 4,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 4,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n11",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 4,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n12",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n05", "n06" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n05", "n07", "n08" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n05" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "double/2S4#",
        ("symbol") := "2S_4"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n05", "n09" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n20",
        ("class_size") := 6,
        ("covers") := [ "n06", "n07", "n09" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 6,
        ("covers") := [ "n06", "n08", "n09" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n30",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 4,
        ("covers") := [ "n06", "n10", "n11", "n12" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 4,
        ("covers") := [ "n07", "n10" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 4,
        ("covers") := [ "n09", "n10" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n13", "n14", "n15" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-D2#",
        ("symbol") := "2D_4(D_2)"
      ),
      rec(
        ("centralizer") := "n26",
        ("class_size") := 3,
        ("covers") := [ "n13", "n16", "n17" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2C4h-S4#",
        ("symbol") := "2C_4h(S_4)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n13", "n18", "n19" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C2v#",
        ("symbol") := "2C_4v(C_2v)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n14", "n16", "n18" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-D2#",
        ("symbol") := "2D_2h(D_2)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n14", "n17", "n19" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "double/2D2d#",
        ("symbol") := "2D_2d"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n15", "n16", "n19", "n20", "n21" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n15", "n17", "n18" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic-double/2D2d-S4#",
        ("symbol") := "2D_2d(S_4)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n10", "n14" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 24,
        ("record") := "double/2T#",
        ("symbol") := "2T"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 4,
        ("covers") := [ "n20", "n22", "n23", "n24" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n33",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-C3v#",
        ("symbol") := "2D_3d(C_3v)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 3,
        ("covers") := [ "n25", "n26", "n27", "n28", "n29", "n30", "n31" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 32,
        ("record") := "magnetic-double/2D4h-D2d#",
        ("symbol") := "2D_4h(D_2d)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n22", "n25", "n32" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 48,
        ("record") := "magnetic-double/2O-T#",
        ("symbol") := "2O(T)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n23", "n28", "n32" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 48,
        ("record") := "magnetic-double/2Th-T#",
        ("symbol") := "2T_h(T)"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n24", "n29", "n32" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 48,
        ("record") := "double/2Td#",
        ("symbol") := "2T_d"
      ),
      rec(
        ("centralizer") := "n07",
        ("class_size") := 1,
        ("covers") := [ "n33", "n34", "n35", "n36", "n37" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n38",
        ("order") := 96,
        ("record") := "magnetic-double/2Oh-Td#",
        ("symbol") := "2O_h(T_d)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "G3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T2", ("multiplicity") := 1 )
      ],
      ("corepresentation") := "G3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "G3h", ("multiplicity") := 4 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T1", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "T2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2Td#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/Oh-Td#/corepresentations",
  ("vector_products") := "magnetic/Oh-Td#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 1, ("2,1") := 2, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 3, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 3, ("2,2") := 3, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 3, ("2,1") := 1, ("2,2") := 3, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 1, ("2,1") := 2, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 3, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 3, ("2,2") := 3, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 3, ("2,1") := 1, ("2,2") := 3, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 9, ("1,3") := 7, ("2,1") := 7, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 9, ("1,3") := 9, ("2,1") := 9, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 5, ("1,3") := 13, ("2,1") := 9, ("2,2") := 12, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 11, ("2,1") := 5, ("2,2") := 12, ("3,1") := 11 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "G3h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 1, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 1, 2, 1, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 1, ("2,1") := 2, ("2,2") := 3, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 3, ("2,2") := 3, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 3, ("2,2") := 3, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 3, ("2,1") := 1, ("2,2") := 3, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 9, ("1,3") := 7, ("2,1") := 7, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 9, ("1,3") := 9, ("2,1") := 9, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 5, ("1,3") := 13, ("2,1") := 9, ("2,2") := 12, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 11, ("2,1") := 5, ("2,2") := 12, ("3,1") := 11 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 1, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 1, 2, 1, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    )
  ]
);
