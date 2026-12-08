# 2D6h-1p (2D_6h1'): data/json/2D6h-1p.json as a GAP record.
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
      "A1g",
      "A2g",
      "B1g",
      "B2g",
      "E1g",
      "E2g",
      "A1u",
      "A2u",
      "B1u",
      "B2u",
      "E1u",
      "E2u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E1hu",
      "E3hu",
      "E5hu"
    ],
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/3/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/5/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/6/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/8/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/9/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/27/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/28/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/29/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/34/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/35/couplings/1",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/36/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/38/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/39/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/41/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/42/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/44/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/45/couplings/0",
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
            ("pointer") := "double/2D6h#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/64/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/65/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hu",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/70/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3hg",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/71/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/72/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/73/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/74/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/75/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/75/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/76/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "B1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/77/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/77/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/78/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/78/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/78/couplings/3",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/79/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/80/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/81/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/81/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/81/couplings/3",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/82/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hg",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/83/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/83/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/83/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "B1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/84/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/84/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/85/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/86/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/86/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E1hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/87/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/87/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/88/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/89/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/89/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/89/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/90/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/90/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/90/couplings/3",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/91/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/91/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/92/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/92/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D6h#/clebsch_gordan/products/92/couplings/2",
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
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        1,
        -1,
        0,
        0,
        0,
        2,
        -2,
        0,
        1,
        -1,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        0,
        0
      ],
      [ 2, -2, 0, 0, -2, 2, 0, 0, 0, 2, -2, 0, -2, 2, 0, 0, 0, 0 ],
      [
        2,
        -2,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        1,
        -1,
        0,
        0,
        0,
        2,
        -2,
        0,
        1,
        -1,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        0,
        0
      ],
      [
        2,
        -2,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        1,
        -1,
        0,
        0,
        0,
        -2,
        2,
        0,
        -1,
        1,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        0,
        0
      ],
      [ 2, -2, 0, 0, -2, 2, 0, 0, 0, -2, 2, 0, 2, -2, 0, 0, 0, 0 ],
      [
        2,
        -2,
        -2*E(12)+E(12)^3,
        2*E(12)+-1*E(12)^3,
        1,
        -1,
        0,
        0,
        0,
        -2,
        2,
        0,
        -1,
        1,
        2*E(12)+-1*E(12)^3,
        -2*E(12)+E(12)^3,
        0,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C6" ],
      [ "bC6" ],
      [ "C3" ],
      [ "bC3" ],
      [ "C2" ],
      [ "C2p" ],
      [ "C2pp" ],
      [ "i" ],
      [ "bi" ],
      [ "sh" ],
      [ "S6" ],
      [ "bS6" ],
      [ "S3" ],
      [ "bS3" ],
      [ "sv" ],
      [ "sd" ]
    ],
    ("rows") := [ [ "E1hg" ], [ "E3hg" ], [ "E5hg" ], [ "E1hu" ], [ "E3hu" ], [ "E5hu" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/72/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hg"
    ),
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/78/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hg"
    ),
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/83/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hg"
    ),
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/87/couplings/0",
      ("case") := "a",
      ("irrep") := "E1hu"
    ),
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/90/couplings/0",
      ("case") := "a",
      ("irrep") := "E3hu"
    ),
    rec(
      ("N") := "double/2D6h#/clebsch_gordan/products/92/couplings/0",
      ("case") := "a",
      ("irrep") := "E5hu"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [
      "A1g",
      "A2g",
      "B1g",
      "B2g",
      "E1g",
      "E2g",
      "A1u",
      "A2u",
      "B1u",
      "B2u",
      "E1u",
      "E2u",
      "E1hg",
      "E3hg",
      "E5hg",
      "E1hu",
      "E3hu",
      "E5hu"
    ],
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
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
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
        ("a") := "A1g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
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
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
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
        ("a") := "A2g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2g",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E5hu",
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
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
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
        ("a") := "A1u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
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
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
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
        ("a") := "A2u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E1hg",
        ("terms") := [ rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E3hg",
        ("terms") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E5hg",
        ("terms") := [ rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E1hu",
        ("terms") := [ rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E3hu",
        ("terms") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2u",
        ("b") := "E5hu",
        ("terms") := [ rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hg",
        ("terms") := [
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1hu", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1hg", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E5hu",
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
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "B1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hg",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hg",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E1hu",
        ("terms") := [
          rec( ("corepresentation") := "B1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hg",
        ("b") := "E5hu",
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
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E3hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5hu",
        ("b") := "E5hu",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D6h#",
    ("abstract_type") := "Z_2 x ((Z_12 x Z_2) : Z_2)",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D6h-1p#",
    ("gap_smallgroup_id") := [ 96, 208 ],
    ("hermann_mauguin") := "^d6/mmm1'",
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "2D_12h1'" ),
    ("symbol") := "2D_6h1'",
    ("symmetry_number") := "rotation/D6h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 12 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 14 )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 28,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 7, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D6h#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec(
              ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
              ("degree") := 12
            )
          ],
          ("irrep") := "A2g",
          ("module") := "double/2D6h#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 6 ),
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "B1g",
          ("module") := "double/2D6h#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 6 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "B2g",
          ("module") := "double/2D6h#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := "double/2D6h#/invariants/molien",
    ("two_vectors") := "magnetic/D6h-1p#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D6h-1p#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D6h-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hg",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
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
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 3, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 2, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5hu",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 1, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 2, 0, 4, 0, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 7, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 0, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 0, 2, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 0, 1, 0, 2, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 4, 0, 3, 0, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 3, 0, 3, 0, 4 ] )
        )
      )
    ]
  ),
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("spin_orbitals") := "double/2D6h#/spin_orbitals",
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec(
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 1,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 1,
        ("E3hu") := 0,
        ("E5hg") := 2,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 1,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0,
        ("E5hg") := 2,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 2,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0,
        ("E5hg") := 2,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 3,
        ("E1hu") := 0,
        ("E3hg") := 2,
        ("E3hu") := 0,
        ("E5hg") := 2,
        ("E5hu") := 0
      )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec(
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 0,
        ("E5hg") := 0,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 0
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 1
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 1,
        ("E5hg") := 0,
        ("E5hu") := 2
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 1,
        ("E3hg") := 0,
        ("E3hu") := 2,
        ("E5hg") := 0,
        ("E5hu") := 2
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 2,
        ("E3hg") := 0,
        ("E3hu") := 2,
        ("E5hg") := 0,
        ("E5hu") := 2
      ),
      rec(
        ("E1hg") := 0,
        ("E1hu") := 3,
        ("E3hg") := 0,
        ("E3hu") := 2,
        ("E5hg") := 0,
        ("E5hu") := 2
      )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D6h-1p#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 2,
        ("record") := "double/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 2,
        ("record") := "double/S2b#",
        ("symbol") := "S_2b"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n101",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n103",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n103",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n09",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n101",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "double/2S2#",
        ("symbol") := "2S_2"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n16",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n17",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n18",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "magnetic-double/2C1-1p#",
        ("symbol") := "2C_11'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n19",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n01", "n05" ],
        ("id") := "n20",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n01", "n06" ],
        ("id") := "n21",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n22",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n01", "n07" ],
        ("id") := "n23",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n01", "n08" ],
        ("id") := "n24",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n01", "n09" ],
        ("id") := "n25",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n02", "n04", "n07" ],
        ("id") := "n26",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n35",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n27",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n35",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 6,
        ("covers") := [ "n02", "n05", "n09" ],
        ("id") := "n28",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n41",
        ("normal") := false,
        ("normalizer") := "n101",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 6,
        ("covers") := [ "n03", "n05", "n09" ],
        ("id") := "n29",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n41",
        ("normal") := false,
        ("normalizer") := "n101",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 6,
        ("covers") := [ "n02", "n06", "n08" ],
        ("id") := "n30",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n47",
        ("normal") := false,
        ("normalizer") := "n103",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2#",
        ("symbol") := "C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 6,
        ("covers") := [ "n03", "n06", "n08" ],
        ("id") := "n31",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n47",
        ("normal") := false,
        ("normalizer") := "n103",
        ("order") := 4,
        ("record") := "magnetic-double/C2h-S2b#",
        ("symbol") := "C_2h(S_2)b"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n01", "n10" ],
        ("id") := "n32",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n16",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n02", "n10" ],
        ("id") := "n33",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n55",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 6,
        ("record") := "double/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n03", "n10" ],
        ("id") := "n34",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n55",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 6,
        ("record") := "double/S6b#",
        ("symbol") := "S_6b"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n04", "n10" ],
        ("id") := "n35",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n60",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 6,
        ("record") := "magnetic-double/C6-C3#",
        ("symbol") := "C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n05", "n10" ],
        ("id") := "n36",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n61",
        ("normal") := false,
        ("normalizer") := "n152",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n06", "n10" ],
        ("id") := "n37",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n62",
        ("normal") := false,
        ("normalizer") := "n154",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n07", "n10" ],
        ("id") := "n38",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n64",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 6,
        ("record") := "magnetic-double/C3h-C3#",
        ("symbol") := "C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n08", "n10" ],
        ("id") := "n39",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n65",
        ("normal") := false,
        ("normalizer") := "n154",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n09", "n10" ],
        ("id") := "n40",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n66",
        ("normal") := false,
        ("normalizer") := "n152",
        ("order") := 6,
        ("record") := "magnetic-double/C3v-C3#",
        ("symbol") := "C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n11", "n12", "n13" ],
        ("id") := "n41",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n17",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n11", "n14", "n15" ],
        ("id") := "n42",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n18",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n11", "n16", "n17" ],
        ("id") := "n43",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n19",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n12", "n14", "n17" ],
        ("id") := "n44",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n20",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n12", "n15", "n16" ],
        ("id") := "n45",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n21",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n13", "n14", "n16" ],
        ("id") := "n46",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n22",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2C2h#",
        ("symbol") := "2C_2h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n13", "n15", "n17" ],
        ("id") := "n47",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n23",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "double/2C2v#",
        ("symbol") := "2C_2v"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n11", "n18", "n19" ],
        ("id") := "n48",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n24",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n12", "n18", "n20" ],
        ("id") := "n49",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n25",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n13", "n18", "n21" ],
        ("id") := "n50",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n26",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2-1p#",
        ("symbol") := "2C_21'"
      ),
      rec(
        ("centralizer") := "n163",
        ("class_size") := 1,
        ("covers") := [ "n14", "n18", "n22" ],
        ("id") := "n51",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n27",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2S2-1p#",
        ("symbol") := "2S_21'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n15", "n18", "n23" ],
        ("id") := "n52",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n28",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n16", "n18", "n24" ],
        ("id") := "n53",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n29",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n17", "n18", "n25" ],
        ("id") := "n54",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n30",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C1v-1p#",
        ("symbol") := "2C_1v1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n11", "n20", "n21" ],
        ("id") := "n55",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n31",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n12", "n19", "n21" ],
        ("id") := "n56",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n32",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n13", "n19", "n20" ],
        ("id") := "n57",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n33",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n11", "n22", "n23" ],
        ("id") := "n58",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n34",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n14", "n19", "n23", "n26", "n27" ],
        ("id") := "n59",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n35",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n15", "n19", "n22" ],
        ("id") := "n60",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n36",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n11", "n24", "n25" ],
        ("id") := "n61",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n37",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n16", "n19", "n25" ],
        ("id") := "n62",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n38",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n17", "n19", "n24" ],
        ("id") := "n63",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n39",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n12", "n22", "n25" ],
        ("id") := "n64",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n40",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n14", "n20", "n25", "n28", "n29" ],
        ("id") := "n65",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n41",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n17", "n20", "n22" ],
        ("id") := "n66",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n42",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n12", "n23", "n24" ],
        ("id") := "n67",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n43",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n15", "n20", "n24" ],
        ("id") := "n68",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n44",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n16", "n20", "n23" ],
        ("id") := "n69",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n45",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n13", "n22", "n24" ],
        ("id") := "n70",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n46",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n14", "n21", "n24", "n30", "n31" ],
        ("id") := "n71",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n47",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-S2#",
        ("symbol") := "2C_2h(S_2)"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n16", "n21", "n22" ],
        ("id") := "n72",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n48",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n13", "n23", "n25" ],
        ("id") := "n73",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n49",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n15", "n21", "n25" ],
        ("id") := "n74",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n50",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n17", "n21", "n23" ],
        ("id") := "n75",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n51",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n11", "n32" ],
        ("id") := "n76",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n52",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2C6#",
        ("symbol") := "2C_6"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n12", "n32" ],
        ("id") := "n77",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n53",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n13", "n32" ],
        ("id") := "n78",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n54",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2D3#",
        ("symbol") := "2D_3"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n14", "n32", "n33", "n34" ],
        ("id") := "n79",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n55",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2S6#",
        ("symbol") := "2S_6"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n15", "n32" ],
        ("id") := "n80",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n56",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2C3h#",
        ("symbol") := "2C_3h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n16", "n32" ],
        ("id") := "n81",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n57",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n17", "n32" ],
        ("id") := "n82",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n58",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n18", "n32" ],
        ("id") := "n83",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n59",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2C3-1p#",
        ("symbol") := "2C_31'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n19", "n32", "n35" ],
        ("id") := "n84",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n60",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2C6-C3#",
        ("symbol") := "2C_6(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n20", "n32", "n36" ],
        ("id") := "n85",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n61",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n21", "n32", "n37" ],
        ("id") := "n86",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n62",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n22", "n32" ],
        ("id") := "n87",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n63",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n23", "n32", "n38" ],
        ("id") := "n88",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n64",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2C3h-C3#",
        ("symbol") := "2C_3h(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n24", "n32", "n39" ],
        ("id") := "n89",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n65",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n25", "n32", "n40" ],
        ("id") := "n90",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n66",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 12,
        ("record") := "magnetic-double/2C3v-C3#",
        ("symbol") := "2C_3v(C_3)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n26", "n33", "n35", "n38" ],
        ("id") := "n91",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n100",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6#",
        ("symbol") := "C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 2,
        ("covers") := [ "n27", "n34", "n35", "n38" ],
        ("id") := "n92",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n100",
        ("normal") := false,
        ("normalizer") := "n150",
        ("order") := 12,
        ("record") := "magnetic-double/C6h-S6b#",
        ("symbol") := "C_6h(S_6)b"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n28", "n33", "n36", "n40" ],
        ("id") := "n93",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n106",
        ("normal") := false,
        ("normalizer") := "n152",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6#",
        ("symbol") := "D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n29", "n34", "n36", "n40" ],
        ("id") := "n94",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n106",
        ("normal") := false,
        ("normalizer") := "n152",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6b#",
        ("symbol") := "D_3d(S_6)b"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n30", "n33", "n37", "n39" ],
        ("id") := "n95",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n112",
        ("normal") := false,
        ("normalizer") := "n154",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6#",
        ("symbol") := "D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 2,
        ("covers") := [ "n31", "n34", "n37", "n39" ],
        ("id") := "n96",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n112",
        ("normal") := false,
        ("normalizer") := "n154",
        ("order") := 12,
        ("record") := "magnetic-double/D3d-S6b#",
        ("symbol") := "D_3d(S_6)b"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n41", "n42", "n43", "n44", "n45", "n46", "n47" ],
        ("id") := "n97",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n67",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "double/2D2h#",
        ("symbol") := "2D_2h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n41", "n48", "n49", "n50", "n55", "n56", "n57" ],
        ("id") := "n98",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n68",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2-1p#",
        ("symbol") := "2D_21'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n42", "n48", "n51", "n52", "n58", "n59", "n60" ],
        ("id") := "n99",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n69",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n43", "n48", "n53", "n54", "n61", "n62", "n63" ],
        ("id") := "n100",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n70",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2C2v-1p#",
        ("symbol") := "2C_2v1'"
      ),
      rec(
        ("centralizer") := "n101",
        ("class_size") := 3,
        ("covers") := [ "n44", "n49", "n51", "n54", "n64", "n65", "n66" ],
        ("id") := "n101",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n71",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n45", "n49", "n52", "n53", "n67", "n68", "n69" ],
        ("id") := "n102",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n72",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2C2v-1p#",
        ("symbol") := "2C_2v1'"
      ),
      rec(
        ("centralizer") := "n103",
        ("class_size") := 3,
        ("covers") := [ "n46", "n50", "n51", "n53", "n70", "n71", "n72" ],
        ("id") := "n103",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n73",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2C2h-1p#",
        ("symbol") := "2C_2h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n47", "n50", "n52", "n54", "n73", "n74", "n75" ],
        ("id") := "n104",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n74",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2C2v-1p#",
        ("symbol") := "2C_2v1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n41", "n58", "n61", "n64", "n67", "n70", "n73" ],
        ("id") := "n105",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n75",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-D2#",
        ("symbol") := "2D_2h(D_2)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n42", "n55", "n61", "n65", "n68", "n71", "n74" ],
        ("id") := "n106",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n76",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n43", "n55", "n58", "n66", "n69", "n72", "n75" ],
        ("id") := "n107",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n77",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n44", "n56", "n59", "n63", "n67", "n71", "n75" ],
        ("id") := "n108",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n78",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n45", "n56", "n60", "n62", "n64", "n72", "n74" ],
        ("id") := "n109",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n79",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n46", "n57", "n59", "n62", "n65", "n69", "n73" ],
        ("id") := "n110",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n80",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2h#",
        ("symbol") := "2D_2h(C_2h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [ "n47", "n57", "n60", "n63", "n66", "n68", "n70" ],
        ("id") := "n111",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n81",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-C2v#",
        ("symbol") := "2D_2h(C_2v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n41", "n76", "n77", "n78" ],
        ("id") := "n112",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n82",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2D6#",
        ("symbol") := "2D_6"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n42", "n76", "n79", "n80" ],
        ("id") := "n113",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n83",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2C6h#",
        ("symbol") := "2C_6h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n43", "n76", "n81", "n82" ],
        ("id") := "n114",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n84",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2C6v#",
        ("symbol") := "2C_6v"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n44", "n77", "n79", "n82" ],
        ("id") := "n115",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n85",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2D3d#",
        ("symbol") := "2D_3d"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n45", "n77", "n80", "n81" ],
        ("id") := "n116",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n86",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2D3h#",
        ("symbol") := "2D_3h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n46", "n78", "n79", "n81" ],
        ("id") := "n117",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n87",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2D3d#",
        ("symbol") := "2D_3d"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n47", "n78", "n80", "n82" ],
        ("id") := "n118",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n88",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "double/2D3h#",
        ("symbol") := "2D_3h"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n48", "n76", "n83", "n84" ],
        ("id") := "n119",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n89",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6-1p#",
        ("symbol") := "2C_61'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n49", "n77", "n83", "n85" ],
        ("id") := "n120",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n90",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3-1p#",
        ("symbol") := "2D_31'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n50", "n78", "n83", "n86" ],
        ("id") := "n121",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n91",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3-1p#",
        ("symbol") := "2D_31'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n51", "n79", "n83", "n87" ],
        ("id") := "n122",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n92",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2S6-1p#",
        ("symbol") := "2S_61'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n52", "n80", "n83", "n88" ],
        ("id") := "n123",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n93",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C3h-1p#",
        ("symbol") := "2C_3h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n53", "n81", "n83", "n89" ],
        ("id") := "n124",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n94",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C3v-1p#",
        ("symbol") := "2C_3v1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n54", "n82", "n83", "n90" ],
        ("id") := "n125",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n95",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C3v-1p#",
        ("symbol") := "2C_3v1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n55", "n76", "n85", "n86" ],
        ("id") := "n126",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n96",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-C6#",
        ("symbol") := "2D_6(C_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n56", "n77", "n84", "n86" ],
        ("id") := "n127",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n97",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-D3#",
        ("symbol") := "2D_6(D_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n57", "n78", "n84", "n85" ],
        ("id") := "n128",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n98",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D6-D3#",
        ("symbol") := "2D_6(D_3)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n58", "n76", "n87", "n88" ],
        ("id") := "n129",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n99",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-C6#",
        ("symbol") := "2C_6h(C_6)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n59", "n79", "n84", "n88", "n91", "n92" ],
        ("id") := "n130",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n100",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-S6#",
        ("symbol") := "2C_6h(S_6)"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n60", "n80", "n84", "n87" ],
        ("id") := "n131",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n101",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6h-C3h#",
        ("symbol") := "2C_6h(C_3h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n61", "n76", "n89", "n90" ],
        ("id") := "n132",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n102",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6v-C6#",
        ("symbol") := "2C_6v(C_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n62", "n81", "n84", "n90" ],
        ("id") := "n133",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n103",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6v-C3v#",
        ("symbol") := "2C_6v(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n63", "n82", "n84", "n89" ],
        ("id") := "n134",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n104",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2C6v-C3v#",
        ("symbol") := "2C_6v(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n64", "n77", "n87", "n90" ],
        ("id") := "n135",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n105",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-D3#",
        ("symbol") := "2D_3d(D_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n65", "n79", "n85", "n90", "n93", "n94" ],
        ("id") := "n136",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n106",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-S6#",
        ("symbol") := "2D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n66", "n82", "n85", "n87" ],
        ("id") := "n137",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n107",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-C3v#",
        ("symbol") := "2D_3d(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n67", "n77", "n88", "n89" ],
        ("id") := "n138",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n108",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-D3#",
        ("symbol") := "2D_3h(D_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n68", "n80", "n85", "n89" ],
        ("id") := "n139",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n109",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-C3h#",
        ("symbol") := "2D_3h(C_3h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n69", "n81", "n85", "n88" ],
        ("id") := "n140",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n110",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-C3v#",
        ("symbol") := "2D_3h(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n70", "n78", "n87", "n89" ],
        ("id") := "n141",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n111",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-D3#",
        ("symbol") := "2D_3d(D_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n71", "n79", "n86", "n89", "n95", "n96" ],
        ("id") := "n142",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n112",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-S6#",
        ("symbol") := "2D_3d(S_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n72", "n81", "n86", "n87" ],
        ("id") := "n143",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n113",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-C3v#",
        ("symbol") := "2D_3d(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n73", "n78", "n88", "n90" ],
        ("id") := "n144",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n114",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-D3#",
        ("symbol") := "2D_3h(D_3)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n74", "n80", "n86", "n90" ],
        ("id") := "n145",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n115",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-C3h#",
        ("symbol") := "2D_3h(C_3h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n75", "n82", "n86", "n88" ],
        ("id") := "n146",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n116",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 24,
        ("record") := "magnetic-double/2D3h-C3v#",
        ("symbol") := "2D_3h(C_3v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 3,
        ("covers") := [
          "n97",
          "n98",
          "n99",
          "n100",
          "n101",
          "n102",
          "n103",
          "n104",
          "n105",
          "n106",
          "n107",
          "n108",
          "n109",
          "n110",
          "n111"
        ],
        ("id") := "n147",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n117",
        ("normal") := false,
        ("normalizer") := "n147",
        ("order") := 32,
        ("record") := "magnetic-double/2D2h-1p#",
        ("symbol") := "2D_2h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n97", "n112", "n113", "n114", "n115", "n116", "n117", "n118" ],
        ("id") := "n148",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n118",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "double/2D6h#",
        ("symbol") := "2D_6h"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n98", "n112", "n119", "n120", "n121", "n126", "n127", "n128" ],
        ("id") := "n149",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n119",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6-1p#",
        ("symbol") := "2D_61'"
      ),
      rec(
        ("centralizer") := "n150",
        ("class_size") := 1,
        ("covers") := [ "n99", "n113", "n119", "n122", "n123", "n129", "n130", "n131" ],
        ("id") := "n150",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n120",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2C6h-1p#",
        ("symbol") := "2C_6h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n100", "n114", "n119", "n124", "n125", "n132", "n133", "n134" ],
        ("id") := "n151",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n121",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2C6v-1p#",
        ("symbol") := "2C_6v1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n101", "n115", "n120", "n122", "n125", "n135", "n136", "n137" ],
        ("id") := "n152",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n122",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D3d-1p#",
        ("symbol") := "2D_3d1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n102", "n116", "n120", "n123", "n124", "n138", "n139", "n140" ],
        ("id") := "n153",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n123",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D3h-1p#",
        ("symbol") := "2D_3h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n103", "n117", "n121", "n122", "n124", "n141", "n142", "n143" ],
        ("id") := "n154",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n124",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D3d-1p#",
        ("symbol") := "2D_3d1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n104", "n118", "n121", "n123", "n125", "n144", "n145", "n146" ],
        ("id") := "n155",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n125",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D3h-1p#",
        ("symbol") := "2D_3h1'"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n105", "n112", "n129", "n132", "n135", "n138", "n141", "n144" ],
        ("id") := "n156",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n126",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D6#",
        ("symbol") := "2D_6h(D_6)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n106", "n113", "n126", "n132", "n136", "n139", "n142", "n145" ],
        ("id") := "n157",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n127",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-C6h#",
        ("symbol") := "2D_6h(C_6h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n107", "n114", "n126", "n129", "n137", "n140", "n143", "n146" ],
        ("id") := "n158",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n128",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-C6v#",
        ("symbol") := "2D_6h(C_6v)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n108", "n115", "n127", "n130", "n134", "n138", "n142", "n146" ],
        ("id") := "n159",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n129",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D3d#",
        ("symbol") := "2D_6h(D_3d)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n109", "n116", "n127", "n131", "n133", "n135", "n143", "n145" ],
        ("id") := "n160",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n130",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D3h#",
        ("symbol") := "2D_6h(D_3h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n110", "n117", "n128", "n130", "n133", "n136", "n140", "n144" ],
        ("id") := "n161",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n131",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D3d#",
        ("symbol") := "2D_6h(D_3d)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [ "n111", "n118", "n128", "n131", "n134", "n137", "n139", "n141" ],
        ("id") := "n162",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n132",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 48,
        ("record") := "magnetic-double/2D6h-D3h#",
        ("symbol") := "2D_6h(D_3h)"
      ),
      rec(
        ("centralizer") := "n51",
        ("class_size") := 1,
        ("covers") := [
          "n147",
          "n148",
          "n149",
          "n150",
          "n151",
          "n152",
          "n153",
          "n154",
          "n155",
          "n156",
          "n157",
          "n158",
          "n159",
          "n160",
          "n161",
          "n162"
        ],
        ("id") := "n163",
        ("kind") := "preimage",
        ("magnetic_type") := "II",
        ("node") := "n133",
        ("normal") := true,
        ("normalizer") := "n163",
        ("order") := 96,
        ("record") := "magnetic-double/2D6h-1p#",
        ("symbol") := "2D_6h1'"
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
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E3hg", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hg",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hg", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hg", ("multiplicity") := 1 )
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
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E3hu", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5hu",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3hu", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E5hu", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D6h#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D6h-1p#/corepresentations",
  ("vector_products") := "magnetic/D6h-1p#/fusion",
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
      ("level") := "E1hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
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
      ("level") := "E5hg",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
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
      ("level") := "E1hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 5, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 4, ("2,1") := 5, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 5, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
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
      ("level") := "E5hu",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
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
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 18, ("1,3") := 0, ("2,1") := 0, ("2,2") := 24, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 18, ("1,3") := 18, ("2,1") := 18, ("2,2") := 24, ("3,1") := 18 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 18, ("2,2") := 24, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 23, ("2,1") := 0, ("2,2") := 24, ("3,1") := 23 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 1, 2, 1, 1, 2, 1, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 4, 2, 3, 1, 3, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 0, 2, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 0, 2, 0, 1, 0, 1 ] )
      )
    )
  ]
);
