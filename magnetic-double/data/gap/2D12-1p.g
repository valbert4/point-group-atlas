# 2D12-1p (2D_121'): data/json/2D12-1p.json as a GAP record.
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
      ("class") := "C12",
      ("element_order") := 24,
      ("inverse_class") := "bC12",
      ("power_map") := "bC6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC12",
      ("element_order") := 24,
      ("inverse_class") := "C12",
      ("power_map") := "bC6"
    ),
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
      ("class") := "C3",
      ("element_order") := 12,
      ("inverse_class") := "bC3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC3",
      ("element_order") := 12,
      ("inverse_class") := "C3",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C125",
      ("element_order") := 24,
      ("inverse_class") := "bC125",
      ("power_map") := "C6"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC125",
      ("element_order") := 24,
      ("inverse_class") := "C125",
      ("power_map") := "C6"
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
      ("ambivalent") := true,
      ("class") := "C2pp",
      ("element_order") := 2,
      ("inverse_class") := "C2pp",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E4", "E5", "E1h", "E3h", "E5h", "E7h", "E9h", "E11h" ],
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
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/23/couplings/0",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/24/couplings/0",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/25/couplings/0",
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
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/26/couplings/0",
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
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/27/couplings/0",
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
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/28/couplings/0",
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
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/29/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/30/couplings/0",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/31/couplings/0",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/32/couplings/0",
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
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/33/couplings/0",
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
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/34/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/35/couplings/1",
            ("separation") := "unique"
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/36/couplings/0",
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
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/37/couplings/0",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/38/couplings/0",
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
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/40/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/41/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/42/couplings/0",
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
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/43/couplings/0",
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
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/44/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/45/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/46/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/48/couplings/0",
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
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E11h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5h",
        ("couplings") := [
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7h",
        ("couplings") := [
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/52/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/53/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/54/couplings/1",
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
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/55/couplings/0",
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
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/56/couplings/0",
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
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/57/couplings/0",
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
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/58/couplings/0",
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
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/59/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/59/couplings/2",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/60/couplings/1",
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
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/61/couplings/0",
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
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/62/couplings/0",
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
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/63/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/64/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/65/couplings/1",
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
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/66/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/68/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/69/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E9h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/70/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/71/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/72/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9h",
        ("b") := "E11h",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D12#/clebsch_gordan/products/73/couplings/1",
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
            ("pointer") := "double/2D12#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D12#/clebsch_gordan/products/74/couplings/2",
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
      [ "C2p" ],
      [ "C2pp" ]
    ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "E5h" ], [ "E7h" ], [ "E9h" ], [ "E11h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/54/couplings/0",
      ("case") := "a",
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/60/couplings/0",
      ("case") := "a",
      ("irrep") := "E3h"
    ),
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/65/couplings/0",
      ("case") := "a",
      ("irrep") := "E5h"
    ),
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/69/couplings/0",
      ("case") := "a",
      ("irrep") := "E7h"
    ),
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/72/couplings/0",
      ("case") := "a",
      ("irrep") := "E9h"
    ),
    rec(
      ("N") := "double/2D12#/clebsch_gordan/products/74/couplings/0",
      ("case") := "a",
      ("irrep") := "E11h"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E4", "E5", "E1h", "E3h", "E5h", "E7h", "E9h", "E11h" ],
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
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E11h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E9h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5h",
        ("terms") := [ rec( ("corepresentation") := "E7h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7h",
        ("terms") := [ rec( ("corepresentation") := "E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E11h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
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
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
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
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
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
    ("G") := "double/2D12#",
    ("abstract_type") := "Z_3 : ((Z_8 x Z_2) : Z_2)",
    ("centralizer") := rec( ("normalizer_index") := 48, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D12-1p#",
    ("gap_smallgroup_id") := [ 96, 111 ],
    ("hermann_mauguin") := "^d12221'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_24h1'" ),
    ("symbol") := "2D_121'",
    ("symmetry_number") := "rotation/D12#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 24 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 26 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 52,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 13, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D12#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 24
            )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 12 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 14 )
          ],
          ("irrep") := "B1",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ],
              ("degree") := 12
            ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 14
            )
          ],
          ("irrep") := "B2",
          ("module") := "double/2D12#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := "double/2D12#/invariants/molien",
    ("two_vectors") := "magnetic/D12-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D12-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D12-1p.json.gz",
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
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 1, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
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
            rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1 ]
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
            rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1 ]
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
            rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1 ]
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
            rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ], ("magnetic-toroidal") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1 ]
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
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 1, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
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
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 1, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2 ]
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
            rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 1, 4, 2, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 1, 4, 2, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 3, 6, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 4, 3, 6, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 3, 2, 1, 0, 0, 0, 0, 1, 2, 3, 4 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 12 ],
            ("numerator") := [ 0, 4, 3, 2, 1, 0, 0, 0, 0, 1, 2, 3, 4 ]
          )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D12#/spin_orbitals",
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
    ("lattice") := "magnetic/D12-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n61",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n61",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n55",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 12,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 12,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n22",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 6,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 6,
        ("covers") := [ "n01" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n61",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 6,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 6,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n01", "n05" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 2,
        ("covers") := [ "n02", "n05" ],
        ("id") := "n14",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := false,
        ("normalizer") := "n55",
        ("order") := 6,
        ("record") := "magnetic-double/C6-C3#",
        ("symbol") := "C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 4,
        ("covers") := [ "n03", "n05" ],
        ("id") := "n15",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n46",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 4,
        ("covers") := [ "n04", "n05" ],
        ("id") := "n16",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n06" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n06", "n07" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n06", "n09", "n10" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 6,
        ("covers") := [ "n07", "n09", "n11" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n22",
        ("class_size") := 6,
        ("covers") := [ "n08", "n09", "n12" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n06" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n06", "n11" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n16",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 6,
        ("covers") := [ "n07", "n10", "n11" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n37",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n06", "n12" ],
        ("id") := "n26",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n18",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 6,
        ("covers") := [ "n08", "n10", "n12" ],
        ("id") := "n27",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n19",
        ("normal") := false,
        ("normalizer") := "n38",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n06", "n13" ],
        ("id") := "n28",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n20",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n07", "n13" ],
        ("id") := "n29",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n56",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n08", "n13" ],
        ("id") := "n30",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n57",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n09", "n13" ],
        ("id") := "n31",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n23",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n10", "n13", "n14" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 12,
        ("record") := "magnetic-double/2C6-C3#",
        ("symbol") := "2C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n11", "n13", "n15" ],
        ("id") := "n33",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n56",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n12", "n13", "n16" ],
        ("id") := "n34",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n57",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n17", "n18", "n19" ],
        ("id") := "n35",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n27",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n17", "n20", "n23" ],
        ("id") := "n36",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 16,
        ("record") := "magnetic-double/2C4-1p#",
        ("symbol") := "2C_41'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n18", "n20", "n21", "n24", "n25" ],
        ("id") := "n37",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "magnetic-double/2D2-1p#",
        ("symbol") := "2D_21'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n19", "n20", "n22", "n26", "n27" ],
        ("id") := "n38",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "magnetic-double/2D2-1p#",
        ("symbol") := "2D_21'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n17", "n24", "n26" ],
        ("id") := "n39",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-C4#",
        ("symbol") := "2D_4(C_4)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n18", "n23", "n26" ],
        ("id") := "n40",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-D2#",
        ("symbol") := "2D_4(D_2)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n19", "n23", "n24" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n33",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-D2#",
        ("symbol") := "2D_4(D_2)"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n17", "n28" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "double/2C12#",
        ("symbol") := "2C_12"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n18", "n28", "n29" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "double/2D6#",
        ("symbol") := "2D_6"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n19", "n28", "n30" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "double/2D6#",
        ("symbol") := "2D_6"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n20", "n28", "n31", "n32" ],
        ("id") := "n45",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n37",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "magnetic-double/2C6-1p#",
        ("symbol") := "2C_61'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n21", "n29", "n31", "n33" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n38",
        ("normal") := false,
        ("normalizer") := "n56",
        ("order") := 24,
        ("record") := "magnetic-double/2D3-1p#",
        ("symbol") := "2D_31'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n22", "n30", "n31", "n34" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n39",
        ("normal") := false,
        ("normalizer") := "n57",
        ("order") := 24,
        ("record") := "magnetic-double/2D3-1p#",
        ("symbol") := "2D_31'"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n23", "n28" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n40",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "magnetic-double/2C12-C6#",
        ("symbol") := "2C_12(C_6)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n24", "n28", "n33" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n41",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-C6#",
        ("symbol") := "2D_6(C_6)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n25", "n29", "n32", "n33" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := false,
        ("normalizer") := "n56",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-D3#",
        ("symbol") := "2D_6(D_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n26", "n28", "n34" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n43",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-C6#",
        ("symbol") := "2D_6(C_6)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 2,
        ("covers") := [ "n27", "n30", "n32", "n34" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n44",
        ("normal") := false,
        ("normalizer") := "n57",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-D3#",
        ("symbol") := "2D_6(D_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n35", "n36", "n37", "n38", "n39", "n40", "n41" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n45",
        ("normal") := false,
        ("normalizer") := "n53",
        ("order") := 32,
        ("record") := "magnetic-double/2D4-1p#",
        ("symbol") := "2D_41'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n35", "n42", "n43", "n44" ],
        ("id") := "n54",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n46",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "double/2D12#",
        ("symbol") := "2D_12"
      ),
      rec(
        ("centralizer") := "n55",
        ("class_size") := 1,
        ("covers") := [ "n36", "n42", "n45", "n48" ],
        ("id") := "n55",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n47",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2C12-1p#",
        ("symbol") := "2C_121'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n37", "n43", "n45", "n46", "n49", "n50" ],
        ("id") := "n56",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n48",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2D6-1p#",
        ("symbol") := "2D_61'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n38", "n44", "n45", "n47", "n51", "n52" ],
        ("id") := "n57",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n49",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2D6-1p#",
        ("symbol") := "2D_61'"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n39", "n42", "n49", "n51" ],
        ("id") := "n58",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n50",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2D12-C12#",
        ("symbol") := "2D_12(C_12)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n40", "n43", "n48", "n51" ],
        ("id") := "n59",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n51",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2D12-D6#",
        ("symbol") := "2D_12(D_6)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n41", "n44", "n48", "n49" ],
        ("id") := "n60",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n52",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 48,
        ("record") := "magnetic-double/2D12-D6#",
        ("symbol") := "2D_12(D_6)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n53", "n54", "n55", "n56", "n57", "n58", "n59", "n60" ],
        ("id") := "n61",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n53",
        ("normal") := true,
        ("normalizer") := "n61",
        ("order") := 96,
        ("record") := "magnetic-double/2D12-1p#",
        ("symbol") := "2D_121'"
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
  ("vector_corepresentations") := "magnetic/D12-1p#/corepresentations",
  ("vector_products") := "magnetic/D12-1p#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
        )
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
      ("level") := "E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 12 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 12 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] )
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
      ("level") := "E7h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 12 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 12 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 1, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 4, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E9h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 1, 0, 1, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E11h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 7, ("2,1") := 1, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 4, ("2,1") := 7, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 7, ("2,1") := 7, ("2,2") := 6, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 20, ("2,1") := 8, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 17, ("1,3") := 17, ("2,1") := 17, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 20, ("2,1") := 17, ("2,2") := 23, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 1, 1, 3, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 12 ],
          ("numerator") := [ 2, 4, 2, 2, 0, 0, 0, 0, 0, 1, 1, 3, 1 ]
        )
      )
    )
  ]
);
