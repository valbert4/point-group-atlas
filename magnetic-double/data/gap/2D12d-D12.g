# 2D12d-D12 (2D_12d(D_12)): data/json/2D12d-D12.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "S24",
      ("element_order") := 48,
      ("inverse_class") := "bS24",
      ("power_map") := "C12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS24",
      ("element_order") := 48,
      ("inverse_class") := "S24",
      ("power_map") := "C12"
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
      ("class") := "S245",
      ("element_order") := 48,
      ("inverse_class") := "bS245",
      ("power_map") := "C125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS245",
      ("element_order") := 48,
      ("inverse_class") := "S245",
      ("power_map") := "C125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S247",
      ("element_order") := 48,
      ("inverse_class") := "bS247",
      ("power_map") := "bC125"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS247",
      ("element_order") := 48,
      ("inverse_class") := "S247",
      ("power_map") := "bC125"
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
      ("ambivalent") := false,
      ("class") := "S2411",
      ("element_order") := 48,
      ("inverse_class") := "bS2411",
      ("power_map") := "bC12"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS2411",
      ("element_order") := 48,
      ("inverse_class") := "S2411",
      ("power_map") := "bC12"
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
    ("corepresentations") := [ "A1", "A2", "B1", "E1", "E2", "E3", "E4", "E5", "E1h", "E3h", "E5h", "E7h", "E9h", "E11h" ],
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/6/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/7/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E11h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(24)^7, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E9h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E9h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24)^5, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24)^5, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24)^3+-1*E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24)^7, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24)^7, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(24)^3+E(24)^7, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(24)^5, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(24)^5, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/27/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/28/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E9h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 1 ) ]
              )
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
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 2 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/30/couplings/1",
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
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(24), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E9h",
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
        ("a") := "E3",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/37/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/38/couplings/1",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 2 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 1, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(24)^5, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(24), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^7, ("i") := 1, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(24)^7, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E9h",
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
        ("a") := "E4",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(24)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^7, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E11h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E9h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^7, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^7, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E7h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^7, ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^7, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+2*E(12)+-1*E(12)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3h",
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
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4+-2*E(24)+-2*E(24)^3+2*E(24)^7,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(24)+2*E(24)^3+-2*E(24)^7,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/54/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(24), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/56/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/57/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)+-1*E(24)^3+E(24)^7,
            ("c") := "E4",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24), ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(24), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/58/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)+E(24)^3+-1*E(24)^7,
            ("c") := "E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24), ("i") := 1, ("k") := 2 ) ] )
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
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/60/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E4",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(8), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+2*E(12)+-1*E(12)^3,
            ("c") := "E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(12), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(12), ("i") := 1, ("k") := 1 ) ]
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
            ("N") := 4+-2*E(24)^5+2*E(24)^7,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^5, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(24)^5, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(24)^5+-2*E(24)^7,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/65/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^5, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(24)^5, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+2*E(12)+-1*E(12)^3,
            ("c") := "E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(12), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(12), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^5, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E4",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 4+2*E(24)^5+-2*E(24)^7,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+-2*E(24)^5+2*E(24)^7,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+2*E(12)+-1*E(12)^3,
            ("c") := "E5",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(12), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(12), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(24)^5+E(24)^7,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(24)^7, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(24)^7, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "E4",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+E(24)^5+-1*E(24)^7,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(24)^7, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(24)^7, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3",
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
        ("a") := "E9h",
        ("b") := "E9h",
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
        ("a") := "E9h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(24)+2*E(24)^3+-2*E(24)^7,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(24)^3+-1*E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(24)^3+E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+-2*E(24)+-2*E(24)^3+2*E(24)^7,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(24)^3+E(24)^7, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(24)^3+E(24)^7, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-2*E(12)+E(12)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ) ]
              )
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
        0,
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
        0,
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
        0,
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
        0,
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
        0,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C12" ],
      [ "bC12" ],
      [ "C6" ],
      [ "bC6" ],
      [ "C4" ],
      [ "bC4" ],
      [ "C3" ],
      [ "bC3" ],
      [ "C125" ],
      [ "bC125" ],
      [ "C2" ],
      [ "C2p", "C2pp" ]
    ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "E5h" ], [ "E7h" ], [ "E9h" ], [ "E11h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(24)^3+-1*E(24)^7 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(24)^7 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(24)^5 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E7h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E9h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(24) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E11h"
    )
  ],
  ("frame") := "magnetic/D12d-D12#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "E1", "E2", "E3", "E4", "E5", "E1h", "E3h", "E5h", "E7h", "E9h", "E11h" ],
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
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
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
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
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
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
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
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D12d#",
    ("H") := "double/2D12#",
    ("abstract_type") := "Z_3 : QD_32",
    ("centralizer") := rec( ("normalizer_index") := 48, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D12d-D12#",
    ("gap_smallgroup_id") := [ 96, 7 ],
    ("hermann_mauguin") := "^d-24'2m'",
    ("magnetic_type") := "III",
    ("node") := "n20",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_24h1'" ),
    ("symbol") := "2D_12d(D_12)",
    ("symmetry_number") := "rotation/D12d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
          ("degree") := 24
        ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 26
        )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 52,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 13, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D12#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 24 )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B1",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/1",
          ("partner") := "B2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B2",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/2",
          ("partner") := "B1"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2D12#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D12d-D12#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D12d-D12#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D12d-D12.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E5h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E5", ("multiplicity") := 1 )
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
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E7h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E7", ("multiplicity") := 1 )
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
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E9h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E9", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E11h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E11", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 2, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3", ("multiplicity") := 1 ),
            rec( ("irrep") := "E10", ("multiplicity") := 1 ),
            rec( ("irrep") := "E11", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 1, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 3, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 24 ],
            ("numerator") := [ 0, 1, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 3, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 2 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E5h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E7h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E7", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E9h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E9", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E11h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E11", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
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
      28,
      29,
      32,
      33,
      36,
      37,
      40,
      41,
      44,
      45,
      26,
      27,
      30,
      31,
      34,
      35,
      38,
      39,
      42,
      43,
      46,
      47
    ]
  ),
  ("representative") := 48,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C12", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC12", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C6", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC6", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 10, 12 ], ("sign") := 1 ),
    rec( ("class") := "bC4", ("elements") := [ 11, 13 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 14, 16 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 15, 17 ], ("sign") := 1 ),
    rec( ("class") := "C125", ("elements") := [ 18, 20 ], ("sign") := 1 ),
    rec( ("class") := "bC125", ("elements") := [ 19, 21 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 22, 23 ], ("sign") := 1 ),
    rec(
      ("class") := "C2p",
      ("elements") := [ 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47 ],
      ("sign") := 1
    ),
    rec( ("class") := "S24", ("elements") := [ 48, 50 ], ("sign") := -1 ),
    rec( ("class") := "bS24", ("elements") := [ 49, 51 ], ("sign") := -1 ),
    rec( ("class") := "S8", ("elements") := [ 52, 54 ], ("sign") := -1 ),
    rec( ("class") := "bS8", ("elements") := [ 53, 55 ], ("sign") := -1 ),
    rec( ("class") := "S245", ("elements") := [ 56, 58 ], ("sign") := -1 ),
    rec( ("class") := "bS245", ("elements") := [ 57, 59 ], ("sign") := -1 ),
    rec( ("class") := "S247", ("elements") := [ 60, 62 ], ("sign") := -1 ),
    rec( ("class") := "bS247", ("elements") := [ 61, 63 ], ("sign") := -1 ),
    rec( ("class") := "S83", ("elements") := [ 64, 66 ], ("sign") := -1 ),
    rec( ("class") := "bS83", ("elements") := [ 65, 67 ], ("sign") := -1 ),
    rec( ("class") := "S2411", ("elements") := [ 68, 70 ], ("sign") := -1 ),
    rec( ("class") := "bS2411", ("elements") := [ 69, 71 ], ("sign") := -1 ),
    rec(
      ("class") := "sd",
      ("elements") := [ 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D12d#/spin_orbitals",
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
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1"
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
                ("from") := rec( ("irrep") := "E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(96)^11, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(96)^11, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1"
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
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^11, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^3, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(32)^11, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^31, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(96)^7, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^31, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(96)^7, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^11, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(96)^3+E(96)^19, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^11, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^11, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^11, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^3, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E11"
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
                ("from") := rec( ("irrep") := "E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E23h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(96)^11, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^3+-1*E(96)^19, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(96)^11, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E19h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^31, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(96)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^31, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(96)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E17h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(96)^29, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(96)^29, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E3"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E21h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^11, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(32)^11, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E19h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(96)^31, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(96)^7, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(96)^31, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(96)^7, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E10"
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^3, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^3, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(96)^31, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(96)^31, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E5h",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(96)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(96)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E7h",
      ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^9, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(32)^9, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E9h",
      ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E11h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(96), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(96), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E11h",
      ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E11h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(96)^25, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(96)^25, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E13h",
      ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E9h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(32), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E15h",
      ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(96)^29, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(96)^29, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E17h",
      ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(96)^7, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(96)^7, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E19h",
      ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^11, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^11, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E21h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(96)^11, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(96)^11, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E23h",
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
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^25, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^29, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^29, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^25, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(96)^3+E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E19h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^7, ("twoM") := 19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^7, ("twoM") := -19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^29, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^29, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := E(96)^3+-1*E(96)^19, ("twoM") := 1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E21h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := -21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^31, ("twoM") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E5h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E19h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^7, ("twoM") := 19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^7, ("twoM") := -19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E7h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E17h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^29, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^29, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E9h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E15h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E11h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(96), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(96), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E11h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E13h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(96)^25, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(96)^25, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D12d#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 0, ("E5h") := 0, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 0, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 ),
      rec( ("E11h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 ),
      rec( ("E11h") := 2, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 0, ("E5h") := 0, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 0, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 0, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 0 ),
      rec( ("E11h") := 0, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 ),
      rec( ("E11h") := 1, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 ),
      rec( ("E11h") := 2, ("E1h") := 1, ("E3h") := 1, ("E5h") := 1, ("E7h") := 1, ("E9h") := 1 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D12d-D12#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n25",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n25",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 24,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n06",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 12,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n10",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 12,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n06",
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
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 8,
        ("covers") := [ "n02", "n03" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n14",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 6,
        ("covers") := [ "n04", "n05" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n15",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 6,
        ("covers") := [ "n04", "n06" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n17",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n04", "n07" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 4,
        ("covers") := [ "n05", "n07" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n19",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 4,
        ("covers") := [ "n06", "n07", "n08" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n20",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 3,
        ("covers") := [ "n09", "n10" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n09" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 16,
        ("record") := "magnetic-double/2S8-C4#",
        ("symbol") := "2S_8(C_4)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 3,
        ("covers") := [ "n09", "n11" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C4#",
        ("symbol") := "2C_4v(C_4)"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n09", "n12" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 24,
        ("record") := "double/2C12#",
        ("symbol") := "2C_12"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n10", "n12", "n13" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n22",
        ("order") := 24,
        ("record") := "double/2D6#",
        ("symbol") := "2D_6"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n11", "n12", "n14" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n24",
        ("order") := 24,
        ("record") := "magnetic-double/2C6v-C6#",
        ("symbol") := "2C_6v(C_6)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 3,
        ("covers") := [ "n15", "n16", "n17" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 32,
        ("record") := "magnetic-double/2D4d-D4#",
        ("symbol") := "2D_4d(D_4)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n15", "n18", "n19" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 48,
        ("record") := "double/2D12#",
        ("symbol") := "2D_12"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 1,
        ("covers") := [ "n16", "n18" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 48,
        ("record") := "magnetic-double/2S24-C12#",
        ("symbol") := "2S_24(C_12)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n17", "n18", "n20" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 48,
        ("record") := "magnetic-double/2C12v-C12#",
        ("symbol") := "2C_12v(C_12)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n21", "n22", "n23", "n24" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n25",
        ("order") := 96,
        ("record") := "magnetic-double/2D12d-D12#",
        ("symbol") := "2D_12d(D_12)"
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
        rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E11h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D12#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D12d-D12#/corepresentations",
  ("vector_products") := "magnetic/D12d-D12#/fusion",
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
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 6, ("2,1") := 3, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 6, ("2,1") := 3, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 2, ("2,1") := 3, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 2, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 2, ("2,1") := 3, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 5, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E11h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1 ]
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
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 4, 3, 3, 1, 1, 0, 0, 0, 0, 1, 1, 3, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 24 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        )
      )
    )
  ]
);
