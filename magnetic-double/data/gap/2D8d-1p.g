# 2D8d-1p (2D_8d1'): data/json/2D8d-1p.json as a GAP record.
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
      ("class") := "C4",
      ("element_order") := 8,
      ("inverse_class") := "bC4",
      ("power_map") := "C2"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC4",
      ("element_order") := 8,
      ("inverse_class") := "C4",
      ("power_map") := "C2"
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
      ("class") := "C2",
      ("element_order") := 2,
      ("inverse_class") := "C2",
      ("power_map") := "E"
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
      ("class") := "S16",
      ("element_order") := 32,
      ("inverse_class") := "bS16",
      ("power_map") := "C8"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS16",
      ("element_order") := 32,
      ("inverse_class") := "S16",
      ("power_map") := "C8"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S163",
      ("element_order") := 32,
      ("inverse_class") := "bS163",
      ("power_map") := "C83"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS163",
      ("element_order") := 32,
      ("inverse_class") := "S163",
      ("power_map") := "C83"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S165",
      ("element_order") := 32,
      ("inverse_class") := "bS165",
      ("power_map") := "bC83"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS165",
      ("element_order") := 32,
      ("inverse_class") := "S165",
      ("power_map") := "bC83"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S167",
      ("element_order") := 32,
      ("inverse_class") := "bS167",
      ("power_map") := "bC8"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS167",
      ("element_order") := 32,
      ("inverse_class") := "S167",
      ("power_map") := "bC8"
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
    ("corepresentations") := [
      "A1",
      "A2",
      "B1",
      "B2",
      "E1",
      "E2",
      "E3",
      "E4",
      "E5",
      "E6",
      "E7",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h"
    ],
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/3/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/7/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/9/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/10/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/11/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/12/couplings/0",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/34/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/35/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/37/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/40/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/41/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/42/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/44/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/45/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/52/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/54/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/56/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/57/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/58/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/59/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/64/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/65/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/70/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/71/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/73/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/75/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/76/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/77/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/78/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/79/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/80/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/81/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/82/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/83/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/83/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/84/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/85/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/86/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E13h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E15h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/87/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/88/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/88/couplings/2",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/89/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/89/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/90/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/91/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/92/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/93/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/93/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/94/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/94/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/95/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/95/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/95/couplings/2",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/96/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/96/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/96/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/97/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/97/couplings/1",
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/98/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/98/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/99/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/99/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/100/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/100/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/101/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/101/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/101/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/102/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/102/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/103/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/103/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/103/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/104/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/104/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/105/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/105/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/106/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/106/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/106/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/107/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/107/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/108/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/108/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D8d#/clebsch_gordan/products/109/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/109/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/109/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/110/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/110/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/110/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/111/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/111/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/112/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/112/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/113/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/113/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/114/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/114/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/114/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/115/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/115/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/116/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/116/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/117/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/117/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/118/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/118/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/118/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/119/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/119/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/120/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/120/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13h",
        ("b") := "E13h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/121/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/121/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/121/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E13h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/122/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/122/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E15h",
        ("b") := "E15h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/123/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/123/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D8d#/clebsch_gordan/products/123/couplings/2",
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
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        0,
        0,
        E(32)^7+-1*E(32)^9,
        -1*E(32)^7+E(32)^9,
        E(32)^5+-1*E(32)^11,
        -1*E(32)^5+E(32)^11,
        E(32)^3+-1*E(32)^13,
        -1*E(32)^3+E(32)^13,
        E(32)+-1*E(32)^15,
        -1*E(32)+E(32)^15,
        0
      ],
      [
        2,
        -2,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        0,
        0,
        -1*E(32)^5+E(32)^11,
        E(32)^5+-1*E(32)^11,
        -1*E(32)+E(32)^15,
        E(32)+-1*E(32)^15,
        -1*E(32)^7+E(32)^9,
        E(32)^7+-1*E(32)^9,
        E(32)^3+-1*E(32)^13,
        -1*E(32)^3+E(32)^13,
        0
      ],
      [
        2,
        -2,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        0,
        0,
        E(32)^3+-1*E(32)^13,
        -1*E(32)^3+E(32)^13,
        E(32)^7+-1*E(32)^9,
        -1*E(32)^7+E(32)^9,
        -1*E(32)+E(32)^15,
        E(32)+-1*E(32)^15,
        E(32)^5+-1*E(32)^11,
        -1*E(32)^5+E(32)^11,
        0
      ],
      [
        2,
        -2,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        0,
        0,
        -1*E(32)+E(32)^15,
        E(32)+-1*E(32)^15,
        E(32)^3+-1*E(32)^13,
        -1*E(32)^3+E(32)^13,
        -1*E(32)^5+E(32)^11,
        E(32)^5+-1*E(32)^11,
        E(32)^7+-1*E(32)^9,
        -1*E(32)^7+E(32)^9,
        0
      ],
      [
        2,
        -2,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        0,
        0,
        E(32)+-1*E(32)^15,
        -1*E(32)+E(32)^15,
        -1*E(32)^3+E(32)^13,
        E(32)^3+-1*E(32)^13,
        E(32)^5+-1*E(32)^11,
        -1*E(32)^5+E(32)^11,
        -1*E(32)^7+E(32)^9,
        E(32)^7+-1*E(32)^9,
        0
      ],
      [
        2,
        -2,
        -1*E(16)^3+E(16)^5,
        E(16)^3+-1*E(16)^5,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        0,
        0,
        -1*E(32)^3+E(32)^13,
        E(32)^3+-1*E(32)^13,
        -1*E(32)^7+E(32)^9,
        E(32)^7+-1*E(32)^9,
        E(32)+-1*E(32)^15,
        -1*E(32)+E(32)^15,
        -1*E(32)^5+E(32)^11,
        E(32)^5+-1*E(32)^11,
        0
      ],
      [
        2,
        -2,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        -1*E(8)+E(8)^3,
        E(8)+-1*E(8)^3,
        -1*E(16)+E(16)^7,
        E(16)+-1*E(16)^7,
        0,
        0,
        E(32)^5+-1*E(32)^11,
        -1*E(32)^5+E(32)^11,
        E(32)+-1*E(32)^15,
        -1*E(32)+E(32)^15,
        E(32)^7+-1*E(32)^9,
        -1*E(32)^7+E(32)^9,
        -1*E(32)^3+E(32)^13,
        E(32)^3+-1*E(32)^13,
        0
      ],
      [
        2,
        -2,
        E(16)+-1*E(16)^7,
        -1*E(16)+E(16)^7,
        E(8)+-1*E(8)^3,
        -1*E(8)+E(8)^3,
        E(16)^3+-1*E(16)^5,
        -1*E(16)^3+E(16)^5,
        0,
        0,
        -1*E(32)^7+E(32)^9,
        E(32)^7+-1*E(32)^9,
        -1*E(32)^5+E(32)^11,
        E(32)^5+-1*E(32)^11,
        -1*E(32)^3+E(32)^13,
        E(32)^3+-1*E(32)^13,
        -1*E(32)+E(32)^15,
        E(32)+-1*E(32)^15,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C8" ],
      [ "bC8" ],
      [ "C4" ],
      [ "bC4" ],
      [ "C83" ],
      [ "bC83" ],
      [ "C2" ],
      [ "C2p" ],
      [ "S16" ],
      [ "bS16" ],
      [ "S163" ],
      [ "bS163" ],
      [ "S165" ],
      [ "bS165" ],
      [ "S167" ],
      [ "bS167" ],
      [ "sd" ]
    ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "E5h" ], [ "E7h" ], [ "E9h" ], [ "E11h" ], [ "E13h" ], [ "E15h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/88/couplings/0",
      ("case") := "a",
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/96/couplings/0",
      ("case") := "a",
      ("irrep") := "E3h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/103/couplings/0",
      ("case") := "a",
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/109/couplings/0",
      ("case") := "a",
      ("irrep") := "E7h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/114/couplings/0",
      ("case") := "a",
      ("irrep") := "E9h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/118/couplings/0",
      ("case") := "a",
      ("irrep") := "E11h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/121/couplings/0",
      ("case") := "a",
      ("irrep") := "E13h"
    ),
    rec(
      ("N") := "double/2D8d#/clebsch_gordan/products/123/couplings/0",
      ("case") := "a",
      ("irrep") := "E15h"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "A1",
      "A2",
      "B1",
      "B2",
      "E1",
      "E2",
      "E3",
      "E4",
      "E5",
      "E6",
      "E7",
      "E1h",
      "E3h",
      "E5h",
      "E7h",
      "E9h",
      "E11h",
      "E13h",
      "E15h"
    ],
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
        ("a") := "A1",
        ("b") := "E13h",
        ("terms") := [ rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E15h",
        ("terms") := [ rec( ("corepresentation") := "E15h", ("multiplicity") := 1 ) ]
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
        ("a") := "A2",
        ("b") := "E13h",
        ("terms") := [ rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E15h",
        ("terms") := [ rec( ("corepresentation") := "E15h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E15h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E13h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E15h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E15h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E13h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E15h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E15h",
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
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E15h",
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
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E15h",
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
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E5h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E7h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E9h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E11h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E11h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E13h",
        ("b") := "E13h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E13h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E15h",
        ("b") := "E15h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D8d#",
    ("abstract_type") := "Q_64 : Z_2",
    ("centralizer") := rec( ("normalizer_index") := 32, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D8d-1p#",
    ("gap_smallgroup_id") := [ 128, 994 ],
    ("hermann_mauguin") := "^d-162m1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_16h1'" ),
    ("symbol") := "2D_8d1'",
    ("symmetry_number") := "rotation/D8d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 32 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 34 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 68,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 17, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D8d#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 32
            )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D8d#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 16 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 18 )
          ],
          ("irrep") := "B1",
          ("module") := "double/2D8d#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ],
              ("degree") := 16
            ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 18
            )
          ],
          ("irrep") := "B2",
          ("module") := "double/2D8d#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := "double/2D8d#/invariants/molien",
    ("two_vectors") := "magnetic/D8d-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D8d-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D8d-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E9h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E11h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E13h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E15h",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 16 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 2 )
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
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 2, 0, 4, 0, 3, 0, 1, 1, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 16 ],
            ("numerator") := [ 0, 0, 3, 0, 1, 1, 0, 3, 0, 4, 0, 2, 0, 0, 2, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D8d#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 1
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 0,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 1
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 0,
        ("E1h") := 1,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 1
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("E11h") := 0,
        ("E13h") := 0,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 0,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 0
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 0,
        ("E9h") := 1
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 0,
        ("E7h") := 1,
        ("E9h") := 1
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 0,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 1
      ),
      rec(
        ("E11h") := 1,
        ("E13h") := 1,
        ("E15h") := 1,
        ("E1h") := 0,
        ("E3h") := 1,
        ("E5h") := 1,
        ("E7h") := 1,
        ("E9h") := 1
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D8d-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n52",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n52",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n52",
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
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n16",
        ("class_size") := 16,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n16",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n17",
        ("class_size") := 16,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n17",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n16",
        ("class_size") := 8,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n17",
        ("class_size") := 8,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n28",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n52",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n16",
        ("class_size") := 8,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n17",
        ("class_size") := 8,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n28",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n05", "n06" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n05", "n07" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08", "n09" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n16",
        ("class_size") := 8,
        ("covers") := [ "n06", "n08", "n10" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n17",
        ("class_size") := 8,
        ("covers") := [ "n07", "n08", "n11" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n28",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n05" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n05", "n10" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 8,
        ("covers") := [ "n06", "n09", "n10" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n27",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n05", "n11" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 8,
        ("covers") := [ "n07", "n09", "n11" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n28",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n12" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 16,
        ("record") := "double/2C8#",
        ("symbol") := "2C_8"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n12", "n13" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n12", "n14" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n48",
        ("order") := 16,
        ("record") := "double/2C4v#",
        ("symbol") := "2C_4v"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n12", "n15", "n18" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n22",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 16,
        ("record") := "magnetic-double/2C4-1p#",
        ("symbol") := "2C_41'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n13", "n15", "n16", "n19", "n20" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 16,
        ("record") := "magnetic-double/2D2-1p#",
        ("symbol") := "2D_21'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n14", "n15", "n17", "n21", "n22" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n24",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 16,
        ("record") := "magnetic-double/2C2v-1p#",
        ("symbol") := "2C_2v1'"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n12" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 16,
        ("record") := "magnetic-double/2C8-C4#",
        ("symbol") := "2C_8(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n12", "n19" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-C4#",
        ("symbol") := "2D_4(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n13", "n18", "n19" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-D2#",
        ("symbol") := "2D_4(D_2)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n12", "n21" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n28",
        ("normal") := false,
        ("normalizer") := "n48",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C4#",
        ("symbol") := "2C_4v(C_4)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 4,
        ("covers") := [ "n14", "n18", "n21" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C2v#",
        ("symbol") := "2C_4v(C_2v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n24" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n30",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "double/2D8#",
        ("symbol") := "2D_8"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n23" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n31",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "double/2S16#",
        ("symbol") := "2S_16"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n25" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n32",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "double/2C8v#",
        ("symbol") := "2C_8v"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n23", "n26", "n29" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n33",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "magnetic-double/2C8-1p#",
        ("symbol") := "2C_81'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n24", "n26", "n27", "n30", "n31" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n34",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 32,
        ("record") := "magnetic-double/2D4-1p#",
        ("symbol") := "2D_41'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n25", "n26", "n28", "n32", "n33" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n35",
        ("normal") := false,
        ("normalizer") := "n48",
        ("order") := 32,
        ("record") := "magnetic-double/2C4v-1p#",
        ("symbol") := "2C_4v1'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n30" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "magnetic-double/2D8-C8#",
        ("symbol") := "2D_8(C_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n24", "n29", "n30" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 32,
        ("record") := "magnetic-double/2D8-D4#",
        ("symbol") := "2D_8(D_4)"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n23" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n38",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "magnetic-double/2S16-C8#",
        ("symbol") := "2S_16(C_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n23", "n32" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n39",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 32,
        ("record") := "magnetic-double/2C8v-C8#",
        ("symbol") := "2C_8v(C_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 2,
        ("covers") := [ "n25", "n29", "n32" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n40",
        ("normal") := false,
        ("normalizer") := "n48",
        ("order") := 32,
        ("record") := "magnetic-double/2C8v-C4v#",
        ("symbol") := "2C_8v(C_4v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n34", "n35", "n36" ],
        ("id") := "n45",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n41",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "double/2D8d#",
        ("symbol") := "2D_8d"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n34", "n37", "n38", "n40", "n41" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n42",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2D8-1p#",
        ("symbol") := "2D_81'"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n35", "n37", "n42" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n43",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2S16-1p#",
        ("symbol") := "2S_161'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n36", "n37", "n39", "n43", "n44" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n44",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2C8v-1p#",
        ("symbol") := "2C_8v1'"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n34", "n42", "n43" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2D8d-D8#",
        ("symbol") := "2D_8d(D_8)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n35", "n40", "n43" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n46",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2D8d-S16#",
        ("symbol") := "2D_8d(S_16)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n36", "n40", "n42" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n47",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 64,
        ("record") := "magnetic-double/2D8d-C8v#",
        ("symbol") := "2D_8d(C_8v)"
      ),
      rec(
        ("centralizer") := "n08",
        ("class_size") := 1,
        ("covers") := [ "n45", "n46", "n47", "n48", "n49", "n50", "n51" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n48",
        ("normal") := true,
        ("normalizer") := "n52",
        ("order") := 128,
        ("record") := "magnetic-double/2D8d-1p#",
        ("symbol") := "2D_8d1'"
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
        rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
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
        rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E11h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E11h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E13h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E13h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E15h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E13h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E15h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D8d#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D8d-1p#/corepresentations",
  ("vector_products") := "magnetic/D8d-1p#/fusion",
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
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1, 0, 2 ]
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
      ("level") := "E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 0, ("2,2") := 6, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 4, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 0, ("2,2") := 6, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 4, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E11h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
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
      ("level") := "E13h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1 ]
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
      ("level") := "E15h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1, 0, 2 ]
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
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1, 0, 2 ]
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
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 16 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 1, 0, 1 ]
        )
      )
    )
  ]
);
