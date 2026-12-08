# 2D5h-C5h (2D_5h(C_5h)): data/json/2D5h-C5h.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "C2",
      ("element_order") := 2,
      ("inverse_class") := "C2",
      ("power_map") := "E"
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
    ("corepresentations") := [
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp"
    ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/83/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/89/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "E7hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "E3hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "E9hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "E1hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/93/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "E5hpp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/94/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "E5hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/95/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "E9hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "E1hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/97/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "E7hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "E3hp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/99/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/100/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/101/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/103/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/104/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/105/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/106/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/107/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/108/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/109/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/110/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/111/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/112/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/113/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/114/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/115/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/116/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/117/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/118/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/119/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/121/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/122/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/123/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/124/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/125/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/126/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/127/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/128/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/129/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/130/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/131/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/132/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/133/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/134/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/135/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/136/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/137/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2p",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/138/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "Ap",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/139/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E1hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/140/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/141/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/142/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/143/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E3hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/145/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/147/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E5hpp",
        ("couplings") := [
          rec(
            ("c") := "App",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/149/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "2E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/151/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E7hpp",
        ("couplings") := [
          rec(
            ("c") := "1E2pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/152/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "2E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/153/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E9hpp",
        ("couplings") := [
          rec(
            ("c") := "1E1pp",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5h#/clebsch_gordan/products/154/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [
        1,
        -1,
        -1*E(5)^3,
        E(5)^3,
        E(5),
        -1*E(5),
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1*E(5)^2,
        E(5)^2,
        E(4),
        -1*E(4),
        -1*E(20)^7,
        E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20),
        -1*E(20),
        E(20)^3,
        -1*E(20)^3
      ],
      [
        1,
        -1,
        -1*E(5),
        E(5),
        E(5)^2,
        -1*E(5)^2,
        E(5)^3,
        -1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        E(4),
        -1*E(4),
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        E(20)^3,
        -1*E(20)^3,
        -1*E(20)^7,
        E(20)^7,
        -1*E(20),
        E(20)
      ],
      [ 1, -1, -1, 1, 1, -1, 1, -1, -1, 1, E(4), -1*E(4), E(4), -1*E(4), -1*E(4), E(4), E(4), -1*E(4), -1*E(4), E(4) ],
      [
        1,
        -1,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        E(5)^3,
        -1*E(5)^3,
        E(5)^2,
        -1*E(5)^2,
        -1*E(5),
        E(5),
        E(4),
        -1*E(4),
        E(20),
        -1*E(20),
        E(20)^7,
        -1*E(20)^7,
        -1*E(20)^3,
        E(20)^3,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7
      ],
      [
        1,
        -1,
        -1*E(5)^2,
        E(5)^2,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        E(5),
        -1*E(5),
        -1*E(5)^3,
        E(5)^3,
        E(4),
        -1*E(4),
        -1*E(20)^3,
        E(20)^3,
        -1*E(20),
        E(20),
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        E(20)^7,
        -1*E(20)^7
      ],
      [
        1,
        -1,
        -1*E(5)^2,
        E(5)^2,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        E(5),
        -1*E(5),
        -1*E(5)^3,
        E(5)^3,
        -1*E(4),
        E(4),
        E(20)^3,
        -1*E(20)^3,
        E(20),
        -1*E(20),
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        -1*E(20)^7,
        E(20)^7
      ],
      [
        1,
        -1,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        E(5)^3,
        -1*E(5)^3,
        E(5)^2,
        -1*E(5)^2,
        -1*E(5),
        E(5),
        -1*E(4),
        E(4),
        -1*E(20),
        E(20),
        -1*E(20)^7,
        E(20)^7,
        E(20)^3,
        -1*E(20)^3,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7
      ],
      [ 1, -1, -1, 1, 1, -1, 1, -1, -1, 1, -1*E(4), E(4), -1*E(4), E(4), E(4), -1*E(4), -1*E(4), E(4), E(4), -1*E(4) ],
      [
        1,
        -1,
        -1*E(5),
        E(5),
        E(5)^2,
        -1*E(5)^2,
        E(5)^3,
        -1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        -1*E(4),
        E(4),
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        -1*E(20)^3,
        E(20)^3,
        E(20)^7,
        -1*E(20)^7,
        E(20),
        -1*E(20)
      ],
      [
        1,
        -1,
        -1*E(5)^3,
        E(5)^3,
        E(5),
        -1*E(5),
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1*E(5)^2,
        E(5)^2,
        -1*E(4),
        E(4),
        E(20)^7,
        -1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20),
        E(20),
        -1*E(20)^3,
        E(20)^3
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C5" ],
      [ "bC5" ],
      [ "C52" ],
      [ "bC52" ],
      [ "C53" ],
      [ "bC53" ],
      [ "C54" ],
      [ "bC54" ],
      [ "sh" ],
      [ "bsh" ],
      [ "S5" ],
      [ "bS5" ],
      [ "S57" ],
      [ "bS57" ],
      [ "S53" ],
      [ "bS53" ],
      [ "S59" ],
      [ "bS59" ]
    ],
    ("rows") := [
      [ "E1hp" ],
      [ "E3hp" ],
      [ "E5hp" ],
      [ "E7hp" ],
      [ "E9hp" ],
      [ "E1hpp" ],
      [ "E3hpp" ],
      [ "E5hpp" ],
      [ "E7hpp" ],
      [ "E9hpp" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3hp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5hp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E7hp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E9hp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1hpp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3hpp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E5hpp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E7hpp"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E9hpp"
    )
  ],
  ("frame") := "magnetic/D5h-C5h#/frame",
  ("fusion") := rec(
    ("corepresentations") := [
      "Ap",
      "1E1p",
      "2E1p",
      "1E2p",
      "2E2p",
      "App",
      "1E1pp",
      "2E1pp",
      "1E2pp",
      "2E2pp",
      "E1hp",
      "E3hp",
      "E5hp",
      "E7hp",
      "E9hp",
      "E1hpp",
      "E3hpp",
      "E5hpp",
      "E7hpp",
      "E9hpp"
    ],
    ("products") := [
      rec(
        ("a") := "Ap",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "Ap",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1p",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1p",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2p",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2p",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "App",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1pp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1pp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2pp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2pp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2p", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "Ap", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E1hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1hpp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E3hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3hpp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E5hpp",
        ("terms") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E5hpp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E7hpp",
        ("terms") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E7hpp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E9hpp",
        ("b") := "E9hpp",
        ("terms") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D5h#",
    ("H") := "double/2C5h#",
    ("abstract_type") := "Dih(40)",
    ("centralizer") := rec( ("normalizer_index") := 20, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D5h-C5h#",
    ("gap_smallgroup_id") := [ 40, 6 ],
    ("hermann_mauguin") := "^d-10m'2'",
    ("magnetic_type") := "III",
    ("node") := "n09",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_10h1'" ),
    ("symbol") := "2D_5h(C_5h)",
    ("symmetry_number") := "rotation/D5h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 20 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 20 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 40,
        ("terms") := [
          rec( ("exponents") := [ 0, 1, 1 ], ("value") := -1 ),
          rec( ("exponents") := [ 20, 0, 0 ], ("value") := 1 )
        ]
      ),
      ("ring") := "double/2C5h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 )
          ],
          ("irrep") := "1E1p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 )
          ],
          ("irrep") := "2E1p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 16 )
          ],
          ("irrep") := "1E2p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/2"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 16 )
          ],
          ("irrep") := "2E2p",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/3"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ],
              ("degree") := 10
            ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 10
            )
          ],
          ("irrep") := "App",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/4"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 18
            )
          ],
          ("irrep") := "1E1pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/5"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 18
            )
          ],
          ("irrep") := "2E1pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/6"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 6 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 14
            )
          ],
          ("irrep") := "1E2pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/7"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 6 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 14
            )
          ],
          ("irrep") := "2E2pp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/8"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 1 ),
            rec(
              ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ],
              ("degree") := 19
            )
          ],
          ("irrep") := "E1hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/9"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 3 ),
            rec(
              ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ],
              ("degree") := 17
            )
          ],
          ("irrep") := "E3hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/10"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 5 ),
            rec(
              ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ],
              ("degree") := 15
            )
          ],
          ("irrep") := "E5hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/11"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 7 ),
            rec(
              ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ],
              ("degree") := 13
            )
          ],
          ("irrep") := "E7hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/12"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(8), ("generator") := 1 ) ], ("degree") := 9 ),
            rec(
              ("components") := [ rec( ("e") := E(8), ("generator") := 2 ) ],
              ("degree") := 11
            )
          ],
          ("irrep") := "E9hp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/13"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 19
            )
          ],
          ("irrep") := "E1hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/14"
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
              ("degree") := 17
            )
          ],
          ("irrep") := "E3hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/15"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 5
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 15
            )
          ],
          ("irrep") := "E5hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/16"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 7
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 13
            )
          ],
          ("irrep") := "E7hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/17"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 1 ) ],
              ("degree") := 9
            ),
            rec(
              ("components") := [ rec( ("e") := -1*E(8)^3, ("generator") := 2 ) ],
              ("degree") := 11
            )
          ],
          ("irrep") := "E9hpp",
          ("module") := "double/2C5h#/invariants/binary/semi_invariants/18"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2C5h#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D5h-C5h#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D5h-C5h#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D5h-C5h.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E1hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E3hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E5hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E7hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E9hp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E1hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E3hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E5hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E7hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "E9hpp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 4,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 3, 0, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 2, 0, 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 1, 0, 0, 1, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 3, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 1, 0, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 4 ),
            rec( ("irrep") := "E2p", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1pp", ("multiplicity") := 3 ),
            rec( ("irrep") := "E2pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 4, 0, 9, 3, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 3, 1, 6, 6 ] ),
          ("magnetic") := rec( ("count") := [ 0, 7, 1, 10, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 5, 3, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 4, 0, 5, 3, 1, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 3, 1, 3, 5, 0, 4 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 7, 1, 3, 5 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 5 ], ("numerator") := [ 0, 0, 5, 3, 1, 7 ] )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 2, 3, 6, 7, 8, 9, 4, 5, 20, 21, 22, 23, 26, 27, 28, 29, 24, 25 ]
  ),
  ("representative") := 10,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C5", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC5", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C52", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC52", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec(
      ("class") := "C2",
      ("elements") := [ 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 ],
      ("sign") := -1
    ),
    rec( ("class") := "sh", ("elements") := [ 20, 21 ], ("sign") := 1 ),
    rec( ("class") := "S5", ("elements") := [ 22, 24 ], ("sign") := 1 ),
    rec( ("class") := "bS5", ("elements") := [ 23, 25 ], ("sign") := 1 ),
    rec( ("class") := "S53", ("elements") := [ 26, 28 ], ("sign") := 1 ),
    rec( ("class") := "bS53", ("elements") := [ 27, 29 ], ("sign") := 1 ),
    rec(
      ("class") := "sv",
      ("elements") := [ 30, 31, 32, 33, 34, 35, 36, 37, 38, 39 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D5h#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E1hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A1p"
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
                ("corepresentation") := "E7hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E1p"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E9hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A2pp"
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
                ("corepresentation") := "E1hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E1hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A1p"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(8), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E2p"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E1hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E1pp"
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
                ("corepresentation") := "E7hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E1p"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E3hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(8)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E2p"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E9hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E9hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A2pp"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E5hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(8), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7hp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E5hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E7hpp",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "E2pp"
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
          ("corepresentation") := "E1hp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1hpp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1h",
      ("terms") := [
        rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3hpp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] ) ]
        )
      ],
      ("irrep") := "E3h",
      ("terms") := [
        rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5hp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E5hpp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E5h",
      ("terms") := [
        rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7hp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E7hpp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] ) ]
        )
      ],
      ("irrep") := "E7h",
      ("terms") := [
        rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E9hp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E9hpp",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E9h",
      ("terms") := [
        rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 132,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 21 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E1hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -21 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E3hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E5hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "E7hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "E9hpp",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D5h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 0,
        ("E3hpp") := 0,
        ("E5hp") := 0,
        ("E5hpp") := 0,
        ("E7hp") := 0,
        ("E7hpp") := 0,
        ("E9hp") := 0,
        ("E9hpp") := 0
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 0,
        ("E5hpp") := 0,
        ("E7hp") := 0,
        ("E7hpp") := 0,
        ("E9hp") := 0,
        ("E9hpp") := 0
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 0,
        ("E7hpp") := 0,
        ("E9hp") := 0,
        ("E9hpp") := 0
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 0,
        ("E9hpp") := 0
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 2,
        ("E9hpp") := 2
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 2,
        ("E7hpp") := 2,
        ("E9hp") := 2,
        ("E9hpp") := 2
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("E1hp") := 0,
        ("E1hpp") := 0,
        ("E3hp") := 0,
        ("E3hpp") := 0,
        ("E5hp") := 0,
        ("E5hpp") := 0,
        ("E7hp") := 0,
        ("E7hpp") := 0,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 0,
        ("E1hpp") := 0,
        ("E3hp") := 0,
        ("E3hpp") := 0,
        ("E5hp") := 0,
        ("E5hpp") := 0,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 0,
        ("E1hpp") := 0,
        ("E3hp") := 0,
        ("E3hpp") := 0,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 0,
        ("E1hpp") := 0,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 1,
        ("E1hpp") := 1,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 2,
        ("E1hpp") := 2,
        ("E3hp") := 1,
        ("E3hpp") := 1,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      ),
      rec(
        ("E1hp") := 2,
        ("E1hpp") := 2,
        ("E3hp") := 2,
        ("E3hpp") := 2,
        ("E5hp") := 1,
        ("E5hpp") := 1,
        ("E7hp") := 1,
        ("E7hpp") := 1,
        ("E9hp") := 1,
        ("E9hpp") := 1
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D5h-C5h#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n04",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n03",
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
        ("centralizer") := "n04",
        ("class_size") := 5,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 5,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 5,
        ("record") := "double/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 5,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n01", "n07" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 10,
        ("record") := "double/2C5#",
        ("symbol") := "2C_5"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n02", "n07" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 10,
        ("record") := "magnetic-double/D5-C5#",
        ("symbol") := "D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n03", "n07" ],
        ("id") := "n11",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n14",
        ("order") := 10,
        ("record") := "magnetic-double/C5v-C5#",
        ("symbol") := "C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n04", "n09", "n10" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2D5-C5#",
        ("symbol") := "2D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n05", "n09" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "double/2C5h#",
        ("symbol") := "2C_5h"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n09", "n11" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2C5v-C5#",
        ("symbol") := "2C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n08", "n12", "n13", "n14" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 40,
        ("record") := "magnetic-double/2D5h-C5h#",
        ("symbol") := "2D_5h(C_5h)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E1hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E3hpp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E3hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E9hpp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E5hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E5hpp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E7hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E1hpp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E9hp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E7hpp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E1hpp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E3hp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E3hpp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E9hp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E2pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E5hpp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E5hp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "App", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E7hpp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E1hp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E2pp", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "E9hpp",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E7hp", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1pp", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C5h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D5h-C5h#/corepresentations",
  ("vector_products") := "magnetic/D5h-C5h#/fusion",
  ("vector_series") := [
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
      ("level") := "E1hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E3hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E5hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E7hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E9hp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E1hpp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E3hpp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E5hpp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E7hpp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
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
      ("level") := "E9hpp",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 10, ("1,3") := 1, ("2,1") := 0, ("2,2") := 18, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 10, ("1,3") := 13, ("2,1") := 10, ("2,2") := 18, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 10, ("2,2") := 18, ("3,1") := 1 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 0, ("1,3") := 9, ("2,1") := 0, ("2,2") := 18, ("3,1") := 9 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 2, 0, 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 2, 0, 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 29, ("1,3") := 11, ("2,1") := 4, ("2,2") := 54, ("3,1") := 11 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 29,
            ("1,3") := 41,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 41
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 11, ("2,1") := 29, ("2,2") := 54, ("3,1") := 11 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 12, ("1,2") := 4, ("1,3") := 33, ("2,1") := 4, ("2,2") := 54, ("3,1") := 33 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 4, 3, 5, 3, 1, 0, 0, 1, 3, 5, 3, 4 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 4, 3, 2, 1, 0, 0, 0, 1, 2, 3 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 4, 0, 5, 3, 1, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 4, 0, 5, 3, 1, 3 ] )
      )
    )
  ]
);
