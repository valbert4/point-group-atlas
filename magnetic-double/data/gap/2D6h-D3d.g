# 2D6h-D3d (2D_6h(D_3d)): data/json/2D6h-D3d.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C6",
      ("element_order") := 6,
      ("inverse_class") := "bC6",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC6",
      ("element_order") := 6,
      ("inverse_class") := "C6",
      ("power_map") := "bC3"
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
      ("class") := "C2pp",
      ("element_order") := 2,
      ("inverse_class") := "C2pp",
      ("power_map") := "E"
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
      ("class") := "S3",
      ("element_order") := 6,
      ("inverse_class") := "bS3",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS3",
      ("element_order") := 6,
      ("inverse_class") := "S3",
      ("power_map") := "bC3"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "sv",
      ("element_order") := 2,
      ("inverse_class") := "sv",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1g", "A2g", "E1g", "A1u", "A2u", "E1u", "E1hg", "1E3hg", "2E3hg", "E1hu", "1E3hu", "2E3hu" ],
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/12/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/12/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 3,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/15/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/15/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/20/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/23/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/26/couplings/0",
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
            ("pointer") := "double/2D3d#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "2E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/30/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1hu",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 1,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "2E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/33/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1hg",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 6,
            ("c") := "A1g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/36/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E3hg",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 1, ("k") := 1 ) ]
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
            ("N") := 6,
            ("c") := "A1u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2u",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/39/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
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
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "2E3hg",
        ("couplings") := [
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1u",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "A1g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2g",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/51/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "1E3hu",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("N") := 3,
            ("c") := "E1g",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(3), ("i") := 1, ("k") := 1 ) ]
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
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3hu",
        ("b") := "2E3hu",
        ("couplings") := [
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D3d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 2, -2, 1, -1, 0, 0, 2, -2, 1, -1, 0, 0 ],
      [ 1, -1, -1, 1, E(4), -1*E(4), 1, -1, -1, 1, -1*E(4), E(4) ],
      [ 1, -1, -1, 1, -1*E(4), E(4), 1, -1, -1, 1, E(4), -1*E(4) ],
      [ 2, -2, 1, -1, 0, 0, -2, 2, -1, 1, 0, 0 ],
      [ 1, -1, -1, 1, E(4), -1*E(4), -1, 1, 1, -1, E(4), -1*E(4) ],
      [ 1, -1, -1, 1, -1*E(4), E(4), -1, 1, 1, -1, -1*E(4), E(4) ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C3" ],
      [ "bC3" ],
      [ "C2" ],
      [ "bC2" ],
      [ "i" ],
      [ "bi" ],
      [ "S6" ],
      [ "bS6" ],
      [ "sd" ],
      [ "bsd" ]
    ],
    ("rows") := [ [ "E1hg" ], [ "1E3hg" ], [ "2E3hg" ], [ "E1hu" ], [ "1E3hu" ], [ "2E3hu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(3) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E3hg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E3hg"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(3) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E3hu"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E3hu"
    )
  ],
  ("frame") := "magnetic/D6h-D3d#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1g", "A2g", "E1g", "A1u", "A2u", "E1u", "E1hg", "1E3hg", "2E3hg", "E1hu", "1E3hu", "2E3hu" ],
    ("products") := [
      rec(
        ("a") := "A1g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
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
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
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
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hg",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hg",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "2E3hg",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3hg",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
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
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "1E3hu",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3hu",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3hu",
        ("b") := "2E3hu",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D6h#",
    ("H") := "double/2D3d#",
    ("abstract_type") := "Z_2 x ((Z_6 x Z_2) : Z_2)",
    ("centralizer") := rec( ("normalizer_index") := 12, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D6h-D3d#",
    ("gap_smallgroup_id") := [ 48, 43 ],
    ("hermann_mauguin") := "^d6'/m'mm'",
    ("magnetic_type") := "III",
    ("node") := "n33",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_6h1'" ),
    ("symbol") := "2D_6h(D_3d)",
    ("symmetry_number") := "rotation/D6h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 6 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 8 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 16,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D3d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 6 )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D3d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 3 ),
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ], ("degree") := 5 )
          ],
          ("irrep") := "1E3hg",
          ("module") := "double/2D3d#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 3
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 5
            )
          ],
          ("irrep") := "2E3hg",
          ("module") := "double/2D3d#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2D3d#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D6h-D3d#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D6h-D3d#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D6h-D3d.json.gz",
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
            rec( ("irrep") := "E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E3hg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E3hg",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1 ] )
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
            rec( ("irrep") := "E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E3hu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E3hu",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1g", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 1 ] )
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
            rec( ("irrep") := "E2g", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 1, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 3 ),
            rec( ("irrep") := "A2g", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2g", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 8,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 0, 8, 0, 13 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 0, 8, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 5, 0, 11, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 5, 0, 11 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 3, 0, 5, 0, 5, 0, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 3, 0, 5, 0, 5, 0, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 5, 0, 6, 0, 5 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 5, 0, 6, 0, 5 ] )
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
        rec( ("irrep") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E1hu",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2g", ("multiplicity") := 1 ),
        rec( ("irrep") := "E2g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 6, 7, 8, 9, 12, 13, 15, 14, 17, 16, 24, 25, 28, 29, 30, 31, 42, 43, 45, 44, 46, 47 ]
  ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C6", ("elements") := [ 2, 4 ], ("sign") := -1 ),
    rec( ("class") := "bC6", ("elements") := [ 3, 5 ], ("sign") := -1 ),
    rec( ("class") := "C3", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 10, 11 ], ("sign") := -1 ),
    rec( ("class") := "C2p", ("elements") := [ 12, 13, 14, 15, 16, 17 ], ("sign") := 1 ),
    rec( ("class") := "C2pp", ("elements") := [ 18, 19, 20, 21, 22, 23 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 24 ], ("sign") := 1 ),
    rec( ("class") := "bi", ("elements") := [ 25 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 26, 27 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 28, 30 ], ("sign") := 1 ),
    rec( ("class") := "bS6", ("elements") := [ 29, 31 ], ("sign") := 1 ),
    rec( ("class") := "S3", ("elements") := [ 32, 34 ], ("sign") := -1 ),
    rec( ("class") := "bS3", ("elements") := [ 33, 35 ], ("sign") := -1 ),
    rec( ("class") := "sv", ("elements") := [ 36, 37, 38, 39, 40, 41 ], ("sign") := -1 ),
    rec( ("class") := "sd", ("elements") := [ 42, 43, 44, 45, 46, 47 ], ("sign") := 1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D6h#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := E(24)^5, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24)^5, ("function") := "s", ("twoMs") := 1 ) ],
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
                    ("components") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("function") := "p_z", ("twoMs") := 1 ) ],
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
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(24)^5, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(24)^5, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(8)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(8), ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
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
                    ("components") := [ rec( ("e") := E(24)^5, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24)^5, ("function") := "d_z2", ("twoMs") := 1 ) ],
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
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(24)^5, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(24)^5, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hg",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := E(8)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E3hg",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(8)^3, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8), ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E1g"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1hg",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^5, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(24)^3+2*E(24)^7, ("function") := "d_xy", ("twoMs") := 1 )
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
              ),
              rec(
                ("corepresentation") := "1E3hg",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E3hg",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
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
                    ("components") := [ rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^3+E(24)^7, ("function") := "f_z3", ("twoMs") := 1 ) ],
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
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B1u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(24)^5, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^5, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B2u"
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
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(24)^5, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(24)^5, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(8)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(8), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E1u"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1hu",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^3+-1*E(24)^7, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(24)^5, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(24)^3+E(24)^7, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(24)^5, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E3hu",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8), ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E2u"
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hg",
      ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "1E3hg",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ), rec( ("e") := E(8)^3, ("i") := 2 ) ]
            )
          ]
        ),
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "2E3hg",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := E(8), ("i") := 1 ), rec( ("e") := E(8), ("i") := 2 ) ]
            )
          ]
        )
      ],
      ("irrep") := "E3hg",
      ("terms") := [
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hg",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hg",
      ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "1E3hu",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ), rec( ("e") := E(8)^3, ("i") := 2 ) ]
            )
          ]
        ),
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "2E3hu",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := E(8), ("i") := 1 ), rec( ("e") := E(8), ("i") := 2 ) ]
            )
          ]
        )
      ],
      ("irrep") := "E3hu",
      ("terms") := [
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hu",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24)^5, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5hu",
      ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 88,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 3 ),
          ("kappa") := 6,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 3 ),
          ("kappa") := 6,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 4 ),
          ("kappa") := 7,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 3 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hg",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5hg", ("kappa") := 4 ),
          ("kappa") := 7,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^5, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 21 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -21 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E3hg",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 21 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -21 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D6h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("2E3hg") := 0,
        ("2E3hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("2E3hg") := 1,
        ("2E3hu") := 0,
        ("E1hg") := 1,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("2E3hg") := 1,
        ("2E3hu") := 0,
        ("E1hg") := 2,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 1,
        ("1E3hu") := 0,
        ("2E3hg") := 1,
        ("2E3hu") := 0,
        ("E1hg") := 3,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("2E3hg") := 2,
        ("2E3hu") := 0,
        ("E1hg") := 3,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("2E3hg") := 2,
        ("2E3hu") := 0,
        ("E1hg") := 4,
        ("E1hu") := 0
      ),
      rec(
        ("1E3hg") := 2,
        ("1E3hu") := 0,
        ("2E3hg") := 2,
        ("2E3hu") := 0,
        ("E1hg") := 5,
        ("E1hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 0,
        ("2E3hg") := 0,
        ("2E3hu") := 0,
        ("E1hg") := 0,
        ("E1hu") := 1
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("2E3hg") := 0,
        ("2E3hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 1
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("2E3hg") := 0,
        ("2E3hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 2
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 1,
        ("2E3hg") := 0,
        ("2E3hu") := 1,
        ("E1hg") := 0,
        ("E1hu") := 3
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("2E3hg") := 0,
        ("2E3hu") := 2,
        ("E1hg") := 0,
        ("E1hu") := 3
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("2E3hg") := 0,
        ("2E3hu") := 2,
        ("E1hg") := 0,
        ("E1hu") := 4
      ),
      rec(
        ("1E3hg") := 0,
        ("1E3hu") := 2,
        ("2E3hg") := 0,
        ("2E3hu") := 2,
        ("E1hg") := 0,
        ("E1hu") := 5
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D6h-D3d#/subgroup_lattice",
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
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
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
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n30",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 3,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n01", "n06" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 3,
        ("covers") := [ "n01", "n07" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n30",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n02", "n05", "n06" ],
        ("id") := "n17",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 6,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n18",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 6,
        ("covers") := [ "n03", "n05", "n07" ],
        ("id") := "n19",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n32",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n01", "n08" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n02", "n08" ],
        ("id") := "n21",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "magnetic-double/C6-C3#",
        ("symbol") := "C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n03", "n08" ],
        ("id") := "n22",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n51",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n04", "n08" ],
        ("id") := "n23",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 6,
        ("record") := "double/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n24",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n25",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n26",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n51",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 3,
        ("covers") := [ "n09", "n10", "n11" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n09", "n12", "n13", "n16", "n17" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 3,
        ("covers") := [ "n09", "n14", "n15" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n30",
        ("class_size") := 3,
        ("covers") := [ "n10", "n12", "n15" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 3,
        ("covers") := [ "n10", "n13", "n14" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n32",
        ("class_size") := 3,
        ("covers") := [ "n11", "n12", "n14", "n18", "n19" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 3,
        ("covers") := [ "n11", "n13", "n15" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n09", "n20", "n21" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "magnetic-double/2C6-C3#",
        ("symbol") := "2C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n10", "n20" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n11", "n20", "n22" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n12", "n20", "n23", "n24" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n13", "n20", "n25" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "magnetic-double/2C3h-C3#",
        ("symbol") := "2C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n14", "n20", "n26" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n21",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n15", "n20" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n16", "n21", "n23", "n25" ],
        ("id") := "n41",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6#",
        ("symbol") := "C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 2,
        ("covers") := [ "n17", "n21", "n24", "n25" ],
        ("id") := "n42",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6b#",
        ("symbol") := "C_6h(S_6)b"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n18", "n22", "n23", "n26" ],
        ("id") := "n43",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n51",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6#",
        ("symbol") := "D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n19", "n22", "n24", "n26" ],
        ("id") := "n44",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n51",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6b#",
        ("symbol") := "D_3d(S_6)b"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 3,
        ("covers") := [ "n27", "n28", "n29", "n30", "n31", "n32", "n33" ],
        ("id") := "n45",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n45",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n27", "n34", "n35", "n36" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-D3#",
        ("symbol") := "2D_6(D_3)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n28", "n34", "n37", "n38", "n41", "n42" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-S6#",
        ("symbol") := "2C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n29", "n34", "n39", "n40" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2C6v-C3v#",
        ("symbol") := "2C_6v(C_3v)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n30", "n35", "n37", "n40" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "double/2D3d#",
        ("symbol") := "2D_3d"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n31", "n35", "n38", "n39" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-D3#",
        ("symbol") := "2D_3h(D_3)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n32", "n36", "n37", "n39", "n43", "n44" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-S6#",
        ("symbol") := "2D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n33", "n36", "n38", "n40" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-C3v#",
        ("symbol") := "2D_3h(C_3v)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n45", "n46", "n47", "n48", "n49", "n50", "n51", "n52" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D3d#",
        ("symbol") := "2D_6h(D_3d)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E3hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E3hg", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E3hg",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3hg", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E3hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E3hu", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E3hu",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3hu", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2D3d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D6h-D3d#/corepresentations",
  ("vector_products") := "magnetic/D6h-D3d#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 11, ("2,1") := 8, ("2,2") := 14, ("3,1") := 11 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 9, ("2,1") := 0, ("2,2") := 14, ("3,1") := 9 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 2, 2, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 11, ("2,1") := 8, ("2,2") := 14, ("3,1") := 11 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 9, ("2,1") := 0, ("2,2") := 14, ("3,1") := 9 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 2, 2, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 8, ("1,3") := 0, ("2,1") := 0, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 11, ("2,1") := 8, ("2,2") := 14, ("3,1") := 11 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 8, ("2,2") := 14, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 9, ("2,1") := 0, ("2,2") := 14, ("3,1") := 9 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 2, 2, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 1, 0, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 26, ("1,3") := 0, ("2,1") := 0, ("2,2") := 54, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 26,
            ("1,3") := 43,
            ("2,1") := 26,
            ("2,2") := 54,
            ("3,1") := 43
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 26, ("2,2") := 54, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 10, ("1,2") := 0, ("1,3") := 37, ("2,1") := 0, ("2,2") := 54, ("3,1") := 37 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 3, 0, 5, 0, 5, 0, 3 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 3, 2, 3 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 3, 0, 5, 0, 5, 0, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 3, 0, 5, 0, 5, 0, 3 ] )
      )
    )
  ]
);
