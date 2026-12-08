# 2D10-C10 (2D_10(C_10)): data/json/2D10-C10.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := true,
      ("class") := "C2p",
      ("element_order") := 2,
      ("inverse_class") := "C2p",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := true,
      ("class") := "C2pp",
      ("element_order") := 2,
      ("inverse_class") := "C2pp",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [
      "A",
      "B",
      "1E1",
      "2E1",
      "1E2",
      "2E2",
      "1E3",
      "2E3",
      "1E4",
      "2E4",
      "1E1h",
      "2E1h",
      "1E3h",
      "2E3h",
      "1E5h",
      "2E5h",
      "1E7h",
      "2E7h",
      "1E9h",
      "2E9h"
    ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/83/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/89/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "2E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "1E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/93/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/94/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/95/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/97/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/99/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/100/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/101/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/103/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/104/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/105/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/106/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/107/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/108/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/109/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/110/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/111/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/112/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/113/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/114/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/115/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/116/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/117/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/118/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/119/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/121/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/122/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/123/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/124/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/125/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/126/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E3h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/127/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/128/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/129/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/130/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/131/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/132/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/133/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/134/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/135/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/136/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/137/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/138/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/139/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/140/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/141/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/142/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/143/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/144/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E7h",
        ("couplings") := [
          rec(
            ("c") := "2E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/145/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/146/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/147/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/148/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "2E7h",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/149/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/150/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/151/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("couplings") := [
          rec(
            ("c") := "2E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/152/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/153/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E9h",
        ("b") := "2E9h",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C10#/clebsch_gordan/products/154/couplings/0",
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
        E(20),
        -1*E(20),
        -1*E(5)^3,
        E(5)^3,
        E(20)^3,
        -1*E(20)^3,
        E(5),
        -1*E(5),
        E(4),
        -1*E(4),
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1*E(20)^7,
        E(20)^7,
        -1*E(5)^2,
        E(5)^2,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7
      ],
      [
        1,
        -1,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        -1*E(5)^2,
        E(5)^2,
        -1*E(20)^7,
        E(20)^7,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1*E(4),
        E(4),
        E(5),
        -1*E(5),
        E(20)^3,
        -1*E(20)^3,
        -1*E(5)^3,
        E(5)^3,
        E(20),
        -1*E(20)
      ],
      [
        1,
        -1,
        E(20)^3,
        -1*E(20)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        E(5)^3,
        -1*E(5)^3,
        -1*E(4),
        E(4),
        E(5)^2,
        -1*E(5)^2,
        -1*E(20),
        E(20),
        -1*E(5),
        E(5),
        -1*E(20)^7,
        E(20)^7
      ],
      [
        1,
        -1,
        -1*E(20)^7,
        E(20)^7,
        -1*E(5),
        E(5),
        -1*E(20),
        E(20),
        E(5)^2,
        -1*E(5)^2,
        E(4),
        -1*E(4),
        E(5)^3,
        -1*E(5)^3,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        E(20)^3,
        -1*E(20)^3
      ],
      [ 1, -1, E(4), -1*E(4), -1, 1, -1*E(4), E(4), 1, -1, E(4), -1*E(4), 1, -1, E(4), -1*E(4), -1, 1, -1*E(4), E(4) ],
      [ 1, -1, -1*E(4), E(4), -1, 1, E(4), -1*E(4), 1, -1, -1*E(4), E(4), 1, -1, -1*E(4), E(4), -1, 1, E(4), -1*E(4) ],
      [
        1,
        -1,
        E(20)^7,
        -1*E(20)^7,
        -1*E(5),
        E(5),
        E(20),
        -1*E(20),
        E(5)^2,
        -1*E(5)^2,
        -1*E(4),
        E(4),
        E(5)^3,
        -1*E(5)^3,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        -1*E(20)^3,
        E(20)^3
      ],
      [
        1,
        -1,
        -1*E(20)^3,
        E(20)^3,
        1+E(5)+E(5)^2+E(5)^3,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(5)^3,
        -1*E(5)^3,
        E(4),
        -1*E(4),
        E(5)^2,
        -1*E(5)^2,
        E(20),
        -1*E(20),
        -1*E(5),
        E(5),
        E(20)^7,
        -1*E(20)^7
      ],
      [
        1,
        -1,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(5)^2,
        E(5)^2,
        E(20)^7,
        -1*E(20)^7,
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        E(4),
        -1*E(4),
        E(5),
        -1*E(5),
        -1*E(20)^3,
        E(20)^3,
        -1*E(5)^3,
        E(5)^3,
        -1*E(20),
        E(20)
      ],
      [
        1,
        -1,
        -1*E(20),
        E(20),
        -1*E(5)^3,
        E(5)^3,
        -1*E(20)^3,
        E(20)^3,
        E(5),
        -1*E(5),
        -1*E(4),
        E(4),
        -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3,
        1+E(5)+E(5)^2+E(5)^3,
        E(20)^7,
        -1*E(20)^7,
        -1*E(5)^2,
        E(5)^2,
        -1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C10" ],
      [ "bC10" ],
      [ "C5" ],
      [ "bC5" ],
      [ "C103" ],
      [ "bC103" ],
      [ "C52" ],
      [ "bC52" ],
      [ "C2" ],
      [ "bC2" ],
      [ "C53" ],
      [ "bC53" ],
      [ "C107" ],
      [ "bC107" ],
      [ "C54" ],
      [ "bC54" ],
      [ "C109" ],
      [ "bC109" ]
    ],
    ("rows") := [
      [ "1E1h" ],
      [ "2E1h" ],
      [ "1E3h" ],
      [ "2E3h" ],
      [ "1E5h" ],
      [ "2E5h" ],
      [ "1E7h" ],
      [ "2E7h" ],
      [ "1E9h" ],
      [ "2E9h" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E5h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E5h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E7h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E7h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "1E9h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2E9h"
    )
  ],
  ("frame") := "magnetic/D10-C10#/frame",
  ("fusion") := rec(
    ("corepresentations") := [
      "A",
      "B",
      "1E1",
      "2E1",
      "1E2",
      "2E2",
      "1E3",
      "2E3",
      "1E4",
      "2E4",
      "1E1h",
      "2E1h",
      "1E3h",
      "2E3h",
      "1E5h",
      "2E5h",
      "1E7h",
      "2E7h",
      "1E9h",
      "2E9h"
    ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E4",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E4",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E1h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E1h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E3h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E3h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E7h",
        ("terms") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E7h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "2E7h",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E7h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "1E9h",
        ("terms") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E9h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E9h",
        ("b") := "2E9h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D10#",
    ("H") := "double/2C10#",
    ("abstract_type") := "Dih(40)",
    ("centralizer") := rec( ("normalizer_index") := 40, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D10-C10#",
    ("gap_smallgroup_id") := [ 40, 6 ],
    ("hermann_mauguin") := "^d102'2'",
    ("magnetic_type") := "III",
    ("node") := "n08",
    ("normalizer") := rec( ("index") := 8, ("symbol") := "2D_20h1'" ),
    ("symbol") := "2D_10(C_10)",
    ("symmetry_number") := "rotation/D10#/group/symmetry_number"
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
      ("ring") := "double/2C10#/invariants/binary",
      ("semi_invariants") := [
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
          ("irrep") := "B",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/0"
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
          ("irrep") := "1E1",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/1"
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
          ("irrep") := "2E1",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/2"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 16 )
          ],
          ("irrep") := "1E2",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/3"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 16 )
          ],
          ("irrep") := "2E2",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/4"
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
          ("irrep") := "1E3",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/5"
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
          ("irrep") := "2E3",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/6"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 )
          ],
          ("irrep") := "1E4",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/7"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 8 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 )
          ],
          ("irrep") := "2E4",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/8"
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
          ("irrep") := "1E1h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/9"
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
          ("irrep") := "2E1h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/10"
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
          ("irrep") := "1E3h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/11"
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
          ("irrep") := "2E3h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/12"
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
          ("irrep") := "1E5h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/13"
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
          ("irrep") := "2E5h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/14"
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
          ("irrep") := "1E7h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/15"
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
          ("irrep") := "2E7h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/16"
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
          ("irrep") := "1E9h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/17"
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
          ("irrep") := "2E9h",
          ("module") := "double/2C10#/invariants/binary/semi_invariants/18"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2C10#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D10-C10#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D10-C10#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D10-C10.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E1h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E1h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E3h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E3h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E5h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E5h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E7h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E7h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "1E9h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "2E9h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 1,
          ("operator_span") := 1,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 4,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 1, 3, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 1, 3, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 3, 1, 3, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 3, 1, 0, 0, 0, 0, 0, 0, 1, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 3, 1, 0, 0, 0, 0, 0, 0, 1, 3 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 4 ),
            rec( ("irrep") := "E1", ("multiplicity") := 3 ),
            rec( ("irrep") := "E2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 10,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 4, 3, 9, 6, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 4, 3, 9, 6, 10 ] ),
          ("magnetic") := rec( ("count") := [ 0, 7, 5, 10, 6 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 7, 5, 10, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 4, 3, 5, 3, 1, 0, 0, 1, 3, 5, 3, 4 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 4, 3, 5, 3, 1, 0, 0, 1, 3, 5, 3, 4 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 7, 5, 3, 1, 0, 0, 1, 3, 5, 7 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 10 ],
            ("numerator") := [ 0, 7, 5, 3, 1, 0, 0, 1, 3, 5, 7 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 16, 17, 12, 13, 8, 9, 4, 5 ]
  ),
  ("representative") := 20,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C10", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC10", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C5", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC5", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C103", ("elements") := [ 10, 12 ], ("sign") := 1 ),
    rec( ("class") := "bC103", ("elements") := [ 11, 13 ], ("sign") := 1 ),
    rec( ("class") := "C52", ("elements") := [ 14, 16 ], ("sign") := 1 ),
    rec( ("class") := "bC52", ("elements") := [ 15, 17 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 18, 19 ], ("sign") := 1 ),
    rec(
      ("class") := "C2p",
      ("elements") := [ 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 ],
      ("sign") := -1
    ),
    rec(
      ("class") := "C2pp",
      ("elements") := [ 30, 31, 32, 33, 34, 35, 36, 37, 38, 39 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D10#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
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
                ("corepresentation") := "2E1h",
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
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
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
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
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
                ("corepresentation") := "1E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
                ("corepresentation") := "2E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
                ("corepresentation") := "1E1h",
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
                ("corepresentation") := "2E1h",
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
            ("orbital_id") := "A1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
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
                ("corepresentation") := "2E1h",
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
                ("corepresentation") := "1E3h",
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
              ),
              rec(
                ("corepresentation") := "2E3h",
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
              )
            ],
            ("orbital_id") := "E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3h",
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
                ("corepresentation") := "2E3h",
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
                ("corepresentation") := "1E5h",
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
                ("corepresentation") := "2E5h",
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
            ("orbital_id") := "E2"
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
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  )
                ]
              )
            ],
            ("orbital_id") := "A2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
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
              ),
              rec(
                ("corepresentation") := "2E1h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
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
                ("corepresentation") := "1E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
                ("corepresentation") := "2E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
              )
            ],
            ("orbital_id") := "E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
                ("corepresentation") := "2E3h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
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
              ),
              rec(
                ("corepresentation") := "1E5h",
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
                ("corepresentation") := "2E5h",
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
              )
            ],
            ("orbital_id") := "E2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E5h",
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
              ),
              rec(
                ("corepresentation") := "2E5h",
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
                ("corepresentation") := "1E7h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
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
                ("corepresentation") := "2E7h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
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
              )
            ],
            ("orbital_id") := "E3"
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
          ("corepresentation") := "1E1h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E1h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E1h",
      ("terms") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E3h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E3h",
      ("terms") := [
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E5h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E5h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E5h",
      ("terms") := [
        rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E7h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E7h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E7h",
      ("terms") := [
        rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E9h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(8)^3, ("i") := 2 ) ] ) ]
        ),
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "2E9h",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "E9h",
      ("terms") := [
        rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 )
      ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 132,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 21 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 19 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E1h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -21 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 3 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -3 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E3h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -5 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 15 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("corepresentation") := "1E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E7h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 13 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "1E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -11 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -9 ) ], ("mu") := 1 )
          ]
        ),
        rec(
          ("corepresentation") := "2E9h",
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
    ("from") := "double/2D10#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("1E1h") := 1,
        ("1E3h") := 0,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 0,
        ("2E5h") := 0,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 0,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 1
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 2,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 2
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 2,
        ("1E9h") := 2,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 2,
        ("2E9h") := 2
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("1E1h") := 1,
        ("1E3h") := 0,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 0,
        ("2E5h") := 0,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 0,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 0,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 0,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 0,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 0,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 0
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 1,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 1
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 1,
        ("1E9h") := 2,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 1,
        ("2E9h") := 2
      ),
      rec(
        ("1E1h") := 1,
        ("1E3h") := 1,
        ("1E5h") := 1,
        ("1E7h") := 2,
        ("1E9h") := 2,
        ("2E1h") := 1,
        ("2E3h") := 1,
        ("2E5h") := 1,
        ("2E7h") := 2,
        ("2E9h") := 2
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D10-C10#/subgroup_lattice",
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
        ("centralizer") := "n05",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n05",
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
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 5,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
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
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n12",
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
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n12",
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
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n13",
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
        ("record") := "magnetic-double/D5-C5#",
        ("symbol") := "D_5(C_5)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n04", "n09" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "double/2C10#",
        ("symbol") := "2C_10"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n05", "n09", "n10" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2D5-C5#",
        ("symbol") := "2D_5(C_5)"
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
        ("record") := "magnetic-double/2D5-C5#",
        ("symbol") := "2D_5(C_5)"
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
        ("record") := "magnetic-double/2D10-C10#",
        ("symbol") := "2D_10(C_10)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E3h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E9h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E3h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E9h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E7h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E3", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E7h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E1h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E9h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E7h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "2E1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E9h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E7h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C10#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D10-C10#/corepresentations",
  ("vector_products") := "magnetic/D10-C10#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 10, ("1,3") := 9, ("2,1") := 6, ("2,2") := 18, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 10, ("1,3") := 13, ("2,1") := 10, ("2,2") := 18, ("3,1") := 13 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 10, ("1,3") := 13, ("2,1") := 10, ("2,2") := 18, ("3,1") := 13 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 6, ("1,3") := 9, ("2,1") := 10, ("2,2") := 18, ("3,1") := 9 ),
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
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 29,
            ("1,3") := 33,
            ("2,1") := 21,
            ("2,2") := 54,
            ("3,1") := 33
          ),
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
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 29,
            ("1,3") := 41,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 41
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 21,
            ("1,3") := 33,
            ("2,1") := 29,
            ("2,2") := 54,
            ("3,1") := 33
          ),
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
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 4, 3, 5, 3, 1, 0, 0, 1, 3, 5, 3, 4 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 4, 3, 2, 1, 0, 0, 0, 1, 2, 3 ]
        )
      )
    )
  ]
);
