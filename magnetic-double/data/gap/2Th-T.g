# 2Th-T (2T_h(T)): data/json/2Th-T.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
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
      ("inverse_class") := "bS65",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS6",
      ("element_order") := 12,
      ("inverse_class") := "S65",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S65",
      ("element_order") := 12,
      ("inverse_class") := "bS6",
      ("power_map") := "C32"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS65",
      ("element_order") := 12,
      ("inverse_class") := "S6",
      ("power_map") := "C32"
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
    ("corepresentations") := [ "A", "1E", "T", "E1h", "1G3h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("c") := "1G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "1G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1G3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 4 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2, ("k") := 3 ) ] ),
              rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2T#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/9/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 6,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(3), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 6,
            ("c") := "E1h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(12), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 3, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("c") := "1G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/10/couplings/1",
            ("separation") := "row order"
          ),
          rec(
            ("N") := 3,
            ("c") := "1G3h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 4,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2T#/clebsch_gordan/products/12/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("c") := "1E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 2, ("k") := 4 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "1E",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 3 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(3), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(3), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 3, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 4, ("k") := 4 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12), ("i") := 3, ("k") := 4 ),
                  rec( ("e") := -1*E(12), ("i") := 4, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 3,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 3, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 4, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 4,
            ("c") := "T",
            ("kappa") := 4,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 4 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 4 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 3 ),
                  rec( ("e") := -1*E(4), ("i") := 3, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 4, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 4 ),
                  rec( ("e") := -1, ("i") := 3, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 4, ("k") := 2 )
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
    ("characters") := [ [ 2, -2, 1, -1, 0 ], [ 4, -4, -1, 1, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C3", "C32" ], [ "bC3", "bC32" ], [ "C2" ] ],
    ("rows") := [ [ "E1h" ], [ "1G3h", "2G3h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1G3h", ("partner") := "2G3h" )
  ],
  ("frame") := "magnetic/Th-T#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E", "T", "E1h", "1G3h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1G3h",
        ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 4 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2Th#",
    ("H") := "double/2T#",
    ("abstract_type") := "((Z_4 x Z_2) : Z_2) : Z_3",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/Th-T#",
    ("gap_smallgroup_id") := [ 48, 33 ],
    ("hermann_mauguin") := "^dm'-3'",
    ("magnetic_type") := "III",
    ("node") := "n16",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2O_h1'" ),
    ("symbol") := "2T_h(T)",
    ("symmetry_number") := "rotation/Th#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 6 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 12 )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 0, 3, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 108 )
        ]
      ),
      ("ring") := "double/2T#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "c",
          ("irrep") := "1E",
          ("module") := "double/2T#/invariants/binary/semi_invariants/0",
          ("partner") := "2E"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E",
          ("module") := "double/2T#/invariants/binary/semi_invariants/1",
          ("partner") := "1E"
        )
      ]
    ),
    ("higher") := [
      rec(
        ("case") := "c",
        ("corepresentation") := "1G3h",
        ("dim") := 4,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 4 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 5 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 6 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 7 ) ], ("degree") := 6 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 8 ) ], ("degree") := 6 )
        ],
        ("members") := [ "1G3h", "2G3h" ],
        ("same_as") := "magnetic-double/2T-1p#/invariants/higher/0/ring"
      )
    ],
    ("molien") := rec(
      ("irreps") := "double/2T#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("hilbert_series") := "double/2T#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1G3h", "2G3h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/Th-T#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/Th-T#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2Th-T.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 1, 0, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 1, 2, 0, 2, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 1, 2, 0, 2, 0, 1, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1G3h", "2G3h" ],
        ("case") := "c",
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "1G3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 3, 7, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 3, 7 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 3, 7, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 3, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 2, 2, 4, 2, 3, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 2, 2, 4, 2, 3, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 1, 0, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 1, 2, 0, 2, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 1, 1, 2, 0, 2, 0, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 3, 7, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 3, 7 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 3, 7, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 3, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 2, 2, 4, 2, 3, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 2, 2, 4, 2, 3, 1 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "Tu", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1G3h",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
        rec( ("irrep") := "Au", ("multiplicity") := 1 ),
        rec( ("irrep") := "Tu", ("multiplicity") := 3 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 ]
  ),
  ("representative") := 24,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 2, 4, 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 3, 5, 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C32", ("elements") := [ 10, 12, 14, 16 ], ("sign") := 1 ),
    rec( ("class") := "bC32", ("elements") := [ 11, 13, 15, 17 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 18, 19, 20, 21, 22, 23 ], ("sign") := 1 ),
    rec( ("class") := "i", ("elements") := [ 24 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 25 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 26, 28, 30, 32 ], ("sign") := -1 ),
    rec( ("class") := "bS6", ("elements") := [ 27, 29, 31, 33 ], ("sign") := -1 ),
    rec( ("class") := "S65", ("elements") := [ 34, 36, 38, 40 ], ("sign") := -1 ),
    rec( ("class") := "bS65", ("elements") := [ 35, 37, 39, 41 ], ("sign") := -1 ),
    rec( ("class") := "sh", ("elements") := [ 42, 43, 44, 45, 46, 47 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2Th#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Ag"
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
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "1G3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(12), ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := -1+-1*E(3), ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(12), ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := 1+E(3), ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(12)+E(12)^3, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(3), ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(12)+E(12)^3, ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(3), ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "Tu"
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
                ("corepresentation") := "1G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := 1+2*E(3), ("function") := "d_x2-y2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := -1 ),
                      rec( ("e") := 1+2*E(3), ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := -1 ),
                      rec( ("e") := -1+-2*E(3), ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := 1+2*E(3), ("function") := "d_x2-y2", ("twoMs") := 1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "1Eg",
            ("partner") := "2Eg"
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
                      rec( ("e") := E(4), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := E(3), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(12)+-1*E(12)^3, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1, ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := E(3), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(12)+E(12)^3, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := 1+E(3), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(12), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -1+-1*E(3), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(12), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "Tg"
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
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "f_xyz", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "f_xyz", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "Au"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 2, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(4), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -6, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 4, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(4), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 6, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 4, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 2, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -4, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 10, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := -4, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -10, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "1G3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 2, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(12)+3*E(12)^3, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := -6, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 4*E(3), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(12)+E(12)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(12)+-3*E(12)^3, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 6, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 4*E(3), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(12)+-1*E(12)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := -3*E(12), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 6, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -4+-4*E(3), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(12), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(12), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 6, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 4+4*E(3), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(12), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1G3h",
                ("dim") := 4,
                ("from") := rec( ("irrep") := "1G3hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 2+2*E(3), ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := 4, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(12), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 10+10*E(3), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(12), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -2+-2*E(3), ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 4, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(12), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -10+-10*E(3), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(12), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 2*E(3), ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 4, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(12)+-1*E(12)^3, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 10*E(3), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -5*E(12)+5*E(12)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 3
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 2*E(3), ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -4, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(12)+-1*E(12)^3, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 10*E(3), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(12)+5*E(12)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 4
                  )
                ]
              )
            ],
            ("orbital_id") := "Tu"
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
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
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
          ("corepresentation") := "1G3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := 1, ("i") := 3 ) ] ),
            rec( ("mu") := 4, ("terms") := [ rec( ("e") := 1, ("i") := 4 ) ] )
          ]
        )
      ],
      ("irrep") := "1G3hg",
      ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E1hu",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1G3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := -1, ("i") := 3 ) ] ),
            rec( ("mu") := 4, ("terms") := [ rec( ("e") := -1, ("i") := 4 ) ] )
          ]
        )
      ],
      ("irrep") := "1G3hu",
      ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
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
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := -3 ), rec( ("e") := -1+-2*E(3), ("twoM") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1+2*E(3), ("twoM") := -1 ), rec( ("e") := -1, ("twoM") := 3 ) ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("e") := -1+-2*E(3), ("twoM") := -1 ), rec( ("e") := -1, ("twoM") := 3 ) ],
              ("mu") := 3
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := -3 ), rec( ("e") := -1+-2*E(3), ("twoM") := 1 ) ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 5, ("twoM") := -3 ), rec( ("e") := -1, ("twoM") := 5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("twoM") := -5 ), rec( ("e") := 5, ("twoM") := 3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -3 ),
                rec( ("e") := -2+-4*E(3), ("twoM") := 1 ),
                rec( ("e") := 1, ("twoM") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -5 ),
                rec( ("e") := -2+-4*E(3), ("twoM") := -1 ),
                rec( ("e") := 1, ("twoM") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -5 ),
                rec( ("e") := 2+4*E(3), ("twoM") := -1 ),
                rec( ("e") := 1, ("twoM") := 3 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -3 ),
                rec( ("e") := -2+-4*E(3), ("twoM") := 1 ),
                rec( ("e") := -1, ("twoM") := 5 )
              ],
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
              ("components") := [ rec( ("e") := 1, ("twoM") := -7 ), rec( ("e") := 7, ("twoM") := 1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -7, ("twoM") := -1 ), rec( ("e") := -1, ("twoM") := 7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := -3 ), rec( ("e") := -1, ("twoM") := 5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := -5 ), rec( ("e") := -1, ("twoM") := 3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -7 ),
                rec( ("e") := 3+6*E(3), ("twoM") := -3 ),
                rec( ("e") := -5, ("twoM") := 1 ),
                rec( ("e") := 1+2*E(3), ("twoM") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1+-2*E(3), ("twoM") := -5 ),
                rec( ("e") := 5, ("twoM") := -1 ),
                rec( ("e") := -3+-6*E(3), ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -5 ),
                rec( ("e") := 5, ("twoM") := -1 ),
                rec( ("e") := 3+6*E(3), ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 7 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -7 ),
                rec( ("e") := 3+6*E(3), ("twoM") := -3 ),
                rec( ("e") := 5, ("twoM") := 1 ),
                rec( ("e") := 1+2*E(3), ("twoM") := 5 )
              ],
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
                rec( ("e") := 1, ("twoM") := -7 ),
                rec( ("e") := 14, ("twoM") := 1 ),
                rec( ("e") := 1, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -9 ),
                rec( ("e") := 14, ("twoM") := -1 ),
                rec( ("e") := 1, ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("twoM") := -7 ),
                rec( ("e") := -14, ("twoM") := 1 ),
                rec( ("e") := 8+16*E(3), ("twoM") := 5 ),
                rec( ("e") := 1, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -9 ),
                rec( ("e") := 8+16*E(3), ("twoM") := -5 ),
                rec( ("e") := -14, ("twoM") := -1 ),
                rec( ("e") := 5, ("twoM") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -9 ),
                rec( ("e") := -8+-16*E(3), ("twoM") := -5 ),
                rec( ("e") := -14, ("twoM") := -1 ),
                rec( ("e") := 5, ("twoM") := 7 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -5, ("twoM") := -7 ),
                rec( ("e") := 14, ("twoM") := 1 ),
                rec( ("e") := 8+16*E(3), ("twoM") := 5 ),
                rec( ("e") := -1, ("twoM") := 9 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 3*E(4), ("twoM") := -7 ),
                rec( ("e") := 16*E(12)+-8*E(12)^3, ("twoM") := -3 ),
                rec( ("e") := 6*E(4), ("twoM") := 1 ),
                rec( ("e") := -1*E(4), ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(4), ("twoM") := -9 ),
                rec( ("e") := 6*E(4), ("twoM") := -1 ),
                rec( ("e") := 16*E(12)+-8*E(12)^3, ("twoM") := 3 ),
                rec( ("e") := 3*E(4), ("twoM") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := E(4), ("twoM") := -9 ),
                rec( ("e") := -6*E(4), ("twoM") := -1 ),
                rec( ("e") := 16*E(12)+-8*E(12)^3, ("twoM") := 3 ),
                rec( ("e") := -3*E(4), ("twoM") := 7 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 3*E(4), ("twoM") := -7 ),
                rec( ("e") := -16*E(12)+8*E(12)^3, ("twoM") := -3 ),
                rec( ("e") := 6*E(4), ("twoM") := 1 ),
                rec( ("e") := -1*E(4), ("twoM") := 9 )
              ],
              ("mu") := 4
            )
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
                rec( ("e") := 1, ("twoM") := -11 ),
                rec( ("e") := -22, ("twoM") := -3 ),
                rec( ("e") := -11, ("twoM") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 11, ("twoM") := -5 ),
                rec( ("e") := 22, ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("twoM") := -7 ),
                rec( ("e") := -6, ("twoM") := 1 ),
                rec( ("e") := 1, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -9 ),
                rec( ("e") := 6, ("twoM") := -1 ),
                rec( ("e") := -5, ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -11 ),
                rec( ("e") := 20, ("twoM") := -3 ),
                rec( ("e") := -14+-28*E(3), ("twoM") := 1 ),
                rec( ("e") := -5, ("twoM") := 5 ),
                rec( ("e") := -2+-4*E(3), ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 2+4*E(3), ("twoM") := -9 ),
                rec( ("e") := 5, ("twoM") := -5 ),
                rec( ("e") := 14+28*E(3), ("twoM") := -1 ),
                rec( ("e") := -20, ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 11 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -2+-4*E(3), ("twoM") := -9 ),
                rec( ("e") := 5, ("twoM") := -5 ),
                rec( ("e") := -14+-28*E(3), ("twoM") := -1 ),
                rec( ("e") := -20, ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 11 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -11 ),
                rec( ("e") := -20, ("twoM") := -3 ),
                rec( ("e") := -14+-28*E(3), ("twoM") := 1 ),
                rec( ("e") := 5, ("twoM") := 5 ),
                rec( ("e") := -2+-4*E(3), ("twoM") := 9 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -11 ),
                rec( ("e") := 13, ("twoM") := -7 ),
                rec( ("e") := -6+-12*E(3), ("twoM") := -3 ),
                rec( ("e") := 42, ("twoM") := 1 ),
                rec( ("e") := 21+42*E(3), ("twoM") := 5 ),
                rec( ("e") := -7, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 7, ("twoM") := -9 ),
                rec( ("e") := -21+-42*E(3), ("twoM") := -5 ),
                rec( ("e") := -42, ("twoM") := -1 ),
                rec( ("e") := 6+12*E(3), ("twoM") := 3 ),
                rec( ("e") := -13, ("twoM") := 7 ),
                rec( ("e") := -1+-2*E(3), ("twoM") := 11 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 7, ("twoM") := -9 ),
                rec( ("e") := 21+42*E(3), ("twoM") := -5 ),
                rec( ("e") := -42, ("twoM") := -1 ),
                rec( ("e") := -6+-12*E(3), ("twoM") := 3 ),
                rec( ("e") := -13, ("twoM") := 7 ),
                rec( ("e") := 1+2*E(3), ("twoM") := 11 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -11 ),
                rec( ("e") := -13, ("twoM") := -7 ),
                rec( ("e") := -6+-12*E(3), ("twoM") := -3 ),
                rec( ("e") := -42, ("twoM") := 1 ),
                rec( ("e") := 21+42*E(3), ("twoM") := 5 ),
                rec( ("e") := 7, ("twoM") := 9 )
              ],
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
                rec( ("e") := 13, ("twoM") := -11 ),
                rec( ("e") := -143, ("twoM") := 5 ),
                rec( ("e") := 2, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 2, ("twoM") := -13 ),
                rec( ("e") := -143, ("twoM") := -5 ),
                rec( ("e") := 13, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -7 ),
                rec( ("e") := -2, ("twoM") := 1 ),
                rec( ("e") := 1, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -9 ),
                rec( ("e") := -2, ("twoM") := -1 ),
                rec( ("e") := 1, ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 3, ("twoM") := -11 ),
                rec( ("e") := 57, ("twoM") := -3 ),
                rec( ("e") := 5, ("twoM") := 5 ),
                rec( ("e") := -1, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -13 ),
                rec( ("e") := 5, ("twoM") := -5 ),
                rec( ("e") := 57, ("twoM") := 3 ),
                rec( ("e") := 3, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5, ("twoM") := -11 ),
                rec( ("e") := 33, ("twoM") := -3 ),
                rec( ("e") := -88+-176*E(3), ("twoM") := 1 ),
                rec( ("e") := 55, ("twoM") := 5 ),
                rec( ("e") := -8+-16*E(3), ("twoM") := 9 ),
                rec( ("e") := 3, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 3, ("twoM") := -13 ),
                rec( ("e") := -8+-16*E(3), ("twoM") := -9 ),
                rec( ("e") := 55, ("twoM") := -5 ),
                rec( ("e") := -88+-176*E(3), ("twoM") := -1 ),
                rec( ("e") := 33, ("twoM") := 3 ),
                rec( ("e") := 5, ("twoM") := 11 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 3, ("twoM") := -13 ),
                rec( ("e") := 8+16*E(3), ("twoM") := -9 ),
                rec( ("e") := 55, ("twoM") := -5 ),
                rec( ("e") := 88+176*E(3), ("twoM") := -1 ),
                rec( ("e") := 33, ("twoM") := 3 ),
                rec( ("e") := 5, ("twoM") := 11 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -5, ("twoM") := -11 ),
                rec( ("e") := -33, ("twoM") := -3 ),
                rec( ("e") := -88+-176*E(3), ("twoM") := 1 ),
                rec( ("e") := -55, ("twoM") := 5 ),
                rec( ("e") := -8+-16*E(3), ("twoM") := 9 ),
                rec( ("e") := -3, ("twoM") := 13 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 7*E(4), ("twoM") := -11 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("twoM") := -7 ),
                rec( ("e") := -63*E(4), ("twoM") := -3 ),
                rec( ("e") := -24*E(12)+12*E(12)^3, ("twoM") := 1 ),
                rec( ("e") := 25*E(4), ("twoM") := 5 ),
                rec( ("e") := 12*E(12)+-6*E(12)^3, ("twoM") := 9 ),
                rec( ("e") := -1*E(4), ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(4), ("twoM") := -13 ),
                rec( ("e") := 12*E(12)+-6*E(12)^3, ("twoM") := -9 ),
                rec( ("e") := 25*E(4), ("twoM") := -5 ),
                rec( ("e") := -24*E(12)+12*E(12)^3, ("twoM") := -1 ),
                rec( ("e") := -63*E(4), ("twoM") := 3 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("twoM") := 7 ),
                rec( ("e") := 7*E(4), ("twoM") := 11 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := E(4), ("twoM") := -13 ),
                rec( ("e") := 12*E(12)+-6*E(12)^3, ("twoM") := -9 ),
                rec( ("e") := -25*E(4), ("twoM") := -5 ),
                rec( ("e") := -24*E(12)+12*E(12)^3, ("twoM") := -1 ),
                rec( ("e") := 63*E(4), ("twoM") := 3 ),
                rec( ("e") := -52*E(12)+26*E(12)^3, ("twoM") := 7 ),
                rec( ("e") := -7*E(4), ("twoM") := 11 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 7*E(4), ("twoM") := -11 ),
                rec( ("e") := 52*E(12)+-26*E(12)^3, ("twoM") := -7 ),
                rec( ("e") := -63*E(4), ("twoM") := -3 ),
                rec( ("e") := 24*E(12)+-12*E(12)^3, ("twoM") := 1 ),
                rec( ("e") := 25*E(4), ("twoM") := 5 ),
                rec( ("e") := -12*E(12)+6*E(12)^3, ("twoM") := 9 ),
                rec( ("e") := -1*E(4), ("twoM") := 13 )
              ],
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
                rec( ("e") := 1, ("twoM") := -15 ),
                rec( ("e") := 21, ("twoM") := -7 ),
                rec( ("e") := 99, ("twoM") := 1 ),
                rec( ("e") := 7, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("twoM") := -9 ),
                rec( ("e") := -99, ("twoM") := -1 ),
                rec( ("e") := -21, ("twoM") := 7 ),
                rec( ("e") := -1, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -11 ),
                rec( ("e") := 13, ("twoM") := -3 ),
                rec( ("e") := -13, ("twoM") := 5 ),
                rec( ("e") := -1, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -13 ),
                rec( ("e") := 13, ("twoM") := -5 ),
                rec( ("e") := -13, ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -15 ),
                rec( ("e") := 49+98*E(3), ("twoM") := -3 ),
                rec( ("e") := -51, ("twoM") := 1 ),
                rec( ("e") := 14+28*E(3), ("twoM") := 5 ),
                rec( ("e") := -14, ("twoM") := 9 ),
                rec( ("e") := 1+2*E(3), ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1+-2*E(3), ("twoM") := -13 ),
                rec( ("e") := 14, ("twoM") := -9 ),
                rec( ("e") := -14+-28*E(3), ("twoM") := -5 ),
                rec( ("e") := 51, ("twoM") := -1 ),
                rec( ("e") := -49+-98*E(3), ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -13 ),
                rec( ("e") := 14, ("twoM") := -9 ),
                rec( ("e") := 14+28*E(3), ("twoM") := -5 ),
                rec( ("e") := 51, ("twoM") := -1 ),
                rec( ("e") := 49+98*E(3), ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -15 ),
                rec( ("e") := 49+98*E(3), ("twoM") := -3 ),
                rec( ("e") := 51, ("twoM") := 1 ),
                rec( ("e") := 14+28*E(3), ("twoM") := 5 ),
                rec( ("e") := 14, ("twoM") := 9 ),
                rec( ("e") := 1+2*E(3), ("twoM") := 13 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 49+98*E(3), ("twoM") := -15 ),
                rec( ("e") := -2460, ("twoM") := -11 ),
                rec( ("e") := 2145, ("twoM") := -3 ),
                rec( ("e") := -6435+-12870*E(3), ("twoM") := 1 ),
                rec( ("e") := -9438, ("twoM") := 5 ),
                rec( ("e") := 3250+6500*E(3), ("twoM") := 9 ),
                rec( ("e") := 345, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -345, ("twoM") := -13 ),
                rec( ("e") := -3250+-6500*E(3), ("twoM") := -9 ),
                rec( ("e") := 9438, ("twoM") := -5 ),
                rec( ("e") := 6435+12870*E(3), ("twoM") := -1 ),
                rec( ("e") := -2145, ("twoM") := 3 ),
                rec( ("e") := 2460, ("twoM") := 11 ),
                rec( ("e") := -49+-98*E(3), ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -345, ("twoM") := -13 ),
                rec( ("e") := 3250+6500*E(3), ("twoM") := -9 ),
                rec( ("e") := 9438, ("twoM") := -5 ),
                rec( ("e") := -6435+-12870*E(3), ("twoM") := -1 ),
                rec( ("e") := -2145, ("twoM") := 3 ),
                rec( ("e") := 2460, ("twoM") := 11 ),
                rec( ("e") := 49+98*E(3), ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 49+98*E(3), ("twoM") := -15 ),
                rec( ("e") := 2460, ("twoM") := -11 ),
                rec( ("e") := -2145, ("twoM") := -3 ),
                rec( ("e") := -6435+-12870*E(3), ("twoM") := 1 ),
                rec( ("e") := 9438, ("twoM") := 5 ),
                rec( ("e") := 3250+6500*E(3), ("twoM") := 9 ),
                rec( ("e") := -345, ("twoM") := 13 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -15 ),
                rec( ("e") := -17+-34*E(3), ("twoM") := -11 ),
                rec( ("e") := -171, ("twoM") := -7 ),
                rec( ("e") := 11+22*E(3), ("twoM") := -3 ),
                rec( ("e") := 99, ("twoM") := 1 ),
                rec( ("e") := 77+154*E(3), ("twoM") := 5 ),
                rec( ("e") := 7, ("twoM") := 9 ),
                rec( ("e") := -7+-14*E(3), ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 7+14*E(3), ("twoM") := -13 ),
                rec( ("e") := -7, ("twoM") := -9 ),
                rec( ("e") := -77+-154*E(3), ("twoM") := -5 ),
                rec( ("e") := -99, ("twoM") := -1 ),
                rec( ("e") := -11+-22*E(3), ("twoM") := 3 ),
                rec( ("e") := 171, ("twoM") := 7 ),
                rec( ("e") := 17+34*E(3), ("twoM") := 11 ),
                rec( ("e") := -1, ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -7+-14*E(3), ("twoM") := -13 ),
                rec( ("e") := -7, ("twoM") := -9 ),
                rec( ("e") := 77+154*E(3), ("twoM") := -5 ),
                rec( ("e") := -99, ("twoM") := -1 ),
                rec( ("e") := 11+22*E(3), ("twoM") := 3 ),
                rec( ("e") := 171, ("twoM") := 7 ),
                rec( ("e") := -17+-34*E(3), ("twoM") := 11 ),
                rec( ("e") := -1, ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -15 ),
                rec( ("e") := -17+-34*E(3), ("twoM") := -11 ),
                rec( ("e") := 171, ("twoM") := -7 ),
                rec( ("e") := 11+22*E(3), ("twoM") := -3 ),
                rec( ("e") := -99, ("twoM") := 1 ),
                rec( ("e") := 77+154*E(3), ("twoM") := 5 ),
                rec( ("e") := -7, ("twoM") := 9 ),
                rec( ("e") := -7+-14*E(3), ("twoM") := 13 )
              ],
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
                rec( ("e") := 51, ("twoM") := -15 ),
                rec( ("e") := 4862, ("twoM") := 1 ),
                rec( ("e") := 952, ("twoM") := 9 ),
                rec( ("e") := 23, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 23, ("twoM") := -17 ),
                rec( ("e") := 952, ("twoM") := -9 ),
                rec( ("e") := 4862, ("twoM") := -1 ),
                rec( ("e") := 51, ("twoM") := 15 )
              ],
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
                rec( ("e") := 5, ("twoM") := -11 ),
                rec( ("e") := -11, ("twoM") := -3 ),
                rec( ("e") := 7, ("twoM") := 5 ),
                rec( ("e") := -1, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -13 ),
                rec( ("e") := 7, ("twoM") := -5 ),
                rec( ("e") := -11, ("twoM") := 3 ),
                rec( ("e") := 5, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 7, ("twoM") := -15 ),
                rec( ("e") := -212, ("twoM") := -7 ),
                rec( ("e") := -110, ("twoM") := 1 ),
                rec( ("e") := 60, ("twoM") := 9 ),
                rec( ("e") := -1, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -17 ),
                rec( ("e") := 60, ("twoM") := -9 ),
                rec( ("e") := -110, ("twoM") := -1 ),
                rec( ("e") := -212, ("twoM") := 7 ),
                rec( ("e") := 7, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 39, ("twoM") := -15 ),
                rec( ("e") := 936+1872*E(3), ("twoM") := -3 ),
                rec( ("e") := -2210, ("twoM") := 1 ),
                rec( ("e") := 1456+2912*E(3), ("twoM") := 5 ),
                rec( ("e") := -280, ("twoM") := 9 ),
                rec( ("e") := 40+80*E(3), ("twoM") := 13 ),
                rec( ("e") := 19, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 19, ("twoM") := -17 ),
                rec( ("e") := 40+80*E(3), ("twoM") := -13 ),
                rec( ("e") := -280, ("twoM") := -9 ),
                rec( ("e") := 1456+2912*E(3), ("twoM") := -5 ),
                rec( ("e") := -2210, ("twoM") := -1 ),
                rec( ("e") := 936+1872*E(3), ("twoM") := 3 ),
                rec( ("e") := 39, ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 19, ("twoM") := -17 ),
                rec( ("e") := -40+-80*E(3), ("twoM") := -13 ),
                rec( ("e") := -280, ("twoM") := -9 ),
                rec( ("e") := -1456+-2912*E(3), ("twoM") := -5 ),
                rec( ("e") := -2210, ("twoM") := -1 ),
                rec( ("e") := -936+-1872*E(3), ("twoM") := 3 ),
                rec( ("e") := 39, ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -39, ("twoM") := -15 ),
                rec( ("e") := 936+1872*E(3), ("twoM") := -3 ),
                rec( ("e") := 2210, ("twoM") := 1 ),
                rec( ("e") := 1456+2912*E(3), ("twoM") := 5 ),
                rec( ("e") := 280, ("twoM") := 9 ),
                rec( ("e") := 40+80*E(3), ("twoM") := 13 ),
                rec( ("e") := -19, ("twoM") := 17 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 11+22*E(3), ("twoM") := -15 ),
                rec( ("e") := 124, ("twoM") := -11 ),
                rec( ("e") := 572, ("twoM") := -3 ),
                rec( ("e") := 286+572*E(3), ("twoM") := 1 ),
                rec( ("e") := -364, ("twoM") := 5 ),
                rec( ("e") := -168+-336*E(3), ("twoM") := 9 ),
                rec( ("e") := 52, ("twoM") := 13 ),
                rec( ("e") := -1+-2*E(3), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1+-2*E(3), ("twoM") := -17 ),
                rec( ("e") := 52, ("twoM") := -13 ),
                rec( ("e") := -168+-336*E(3), ("twoM") := -9 ),
                rec( ("e") := -364, ("twoM") := -5 ),
                rec( ("e") := 286+572*E(3), ("twoM") := -1 ),
                rec( ("e") := 572, ("twoM") := 3 ),
                rec( ("e") := 124, ("twoM") := 11 ),
                rec( ("e") := 11+22*E(3), ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -17 ),
                rec( ("e") := 52, ("twoM") := -13 ),
                rec( ("e") := 168+336*E(3), ("twoM") := -9 ),
                rec( ("e") := -364, ("twoM") := -5 ),
                rec( ("e") := -286+-572*E(3), ("twoM") := -1 ),
                rec( ("e") := 572, ("twoM") := 3 ),
                rec( ("e") := 124, ("twoM") := 11 ),
                rec( ("e") := -11+-22*E(3), ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 11+22*E(3), ("twoM") := -15 ),
                rec( ("e") := -124, ("twoM") := -11 ),
                rec( ("e") := -572, ("twoM") := -3 ),
                rec( ("e") := 286+572*E(3), ("twoM") := 1 ),
                rec( ("e") := 364, ("twoM") := 5 ),
                rec( ("e") := -168+-336*E(3), ("twoM") := 9 ),
                rec( ("e") := -52, ("twoM") := 13 ),
                rec( ("e") := -1+-2*E(3), ("twoM") := 17 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 7, ("twoM") := -15 ),
                rec( ("e") := 172, ("twoM") := -7 ),
                rec( ("e") := -176+-352*E(3), ("twoM") := -3 ),
                rec( ("e") := -110, ("twoM") := 1 ),
                rec( ("e") := 32+64*E(3), ("twoM") := 5 ),
                rec( ("e") := 60, ("twoM") := 9 ),
                rec( ("e") := 16+32*E(3), ("twoM") := 13 ),
                rec( ("e") := -1, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -17 ),
                rec( ("e") := 16+32*E(3), ("twoM") := -13 ),
                rec( ("e") := 60, ("twoM") := -9 ),
                rec( ("e") := 32+64*E(3), ("twoM") := -5 ),
                rec( ("e") := -110, ("twoM") := -1 ),
                rec( ("e") := -176+-352*E(3), ("twoM") := 3 ),
                rec( ("e") := 172, ("twoM") := 7 ),
                rec( ("e") := 7, ("twoM") := 15 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -17 ),
                rec( ("e") := -16+-32*E(3), ("twoM") := -13 ),
                rec( ("e") := 60, ("twoM") := -9 ),
                rec( ("e") := -32+-64*E(3), ("twoM") := -5 ),
                rec( ("e") := -110, ("twoM") := -1 ),
                rec( ("e") := 176+352*E(3), ("twoM") := 3 ),
                rec( ("e") := 172, ("twoM") := 7 ),
                rec( ("e") := 7, ("twoM") := 15 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("twoM") := -15 ),
                rec( ("e") := -172, ("twoM") := -7 ),
                rec( ("e") := -176+-352*E(3), ("twoM") := -3 ),
                rec( ("e") := 110, ("twoM") := 1 ),
                rec( ("e") := 32+64*E(3), ("twoM") := 5 ),
                rec( ("e") := -60, ("twoM") := 9 ),
                rec( ("e") := 16+32*E(3), ("twoM") := 13 ),
                rec( ("e") := 1, ("twoM") := 17 )
              ],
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
                rec( ("e") := 1, ("twoM") := -19 ),
                rec( ("e") := -342, ("twoM") := -3 ),
                rec( ("e") := -152, ("twoM") := 5 ),
                rec( ("e") := -19, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 19, ("twoM") := -13 ),
                rec( ("e") := 152, ("twoM") := -5 ),
                rec( ("e") := 342, ("twoM") := 3 ),
                rec( ("e") := -1, ("twoM") := 19 )
              ],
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
                rec( ("e") := 39, ("twoM") := -15 ),
                rec( ("e") := -442, ("twoM") := 1 ),
                rec( ("e") := 408, ("twoM") := 9 ),
                rec( ("e") := -5, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("twoM") := -17 ),
                rec( ("e") := -408, ("twoM") := -9 ),
                rec( ("e") := 442, ("twoM") := -1 ),
                rec( ("e") := -39, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -19 ),
                rec( ("e") := -140, ("twoM") := -11 ),
                rec( ("e") := 78, ("twoM") := -3 ),
                rec( ("e") := -572, ("twoM") := 5 ),
                rec( ("e") := 121, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -121, ("twoM") := -13 ),
                rec( ("e") := 572, ("twoM") := -5 ),
                rec( ("e") := -78, ("twoM") := 3 ),
                rec( ("e") := 140, ("twoM") := 11 ),
                rec( ("e") := -1, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 15, ("twoM") := -15 ),
                rec( ("e") := 348, ("twoM") := -7 ),
                rec( ("e") := -286, ("twoM") := 1 ),
                rec( ("e") := -84, ("twoM") := 9 ),
                rec( ("e") := 7, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("twoM") := -17 ),
                rec( ("e") := 84, ("twoM") := -9 ),
                rec( ("e") := 286, ("twoM") := -1 ),
                rec( ("e") := -348, ("twoM") := 7 ),
                rec( ("e") := -15, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 10*E(12)+-5*E(12)^3, ("twoM") := -19 ),
                rec( ("e") := -924*E(4), ("twoM") := -7 ),
                rec( ("e") := 1332*E(12)+-666*E(12)^3, ("twoM") := -3 ),
                rec( ("e") := -2596*E(4), ("twoM") := 1 ),
                rec( ("e") := 1200*E(12)+-600*E(12)^3, ("twoM") := 5 ),
                rec( ("e") := -324*E(4), ("twoM") := 9 ),
                rec( ("e") := 18*E(12)+-9*E(12)^3, ("twoM") := 13 ),
                rec( ("e") := 4*E(4), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -4*E(4), ("twoM") := -17 ),
                rec( ("e") := -18*E(12)+9*E(12)^3, ("twoM") := -13 ),
                rec( ("e") := 324*E(4), ("twoM") := -9 ),
                rec( ("e") := -1200*E(12)+600*E(12)^3, ("twoM") := -5 ),
                rec( ("e") := 2596*E(4), ("twoM") := -1 ),
                rec( ("e") := -1332*E(12)+666*E(12)^3, ("twoM") := 3 ),
                rec( ("e") := 924*E(4), ("twoM") := 7 ),
                rec( ("e") := -10*E(12)+5*E(12)^3, ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 4*E(4), ("twoM") := -17 ),
                rec( ("e") := -18*E(12)+9*E(12)^3, ("twoM") := -13 ),
                rec( ("e") := -324*E(4), ("twoM") := -9 ),
                rec( ("e") := -1200*E(12)+600*E(12)^3, ("twoM") := -5 ),
                rec( ("e") := -2596*E(4), ("twoM") := -1 ),
                rec( ("e") := -1332*E(12)+666*E(12)^3, ("twoM") := 3 ),
                rec( ("e") := -924*E(4), ("twoM") := 7 ),
                rec( ("e") := -10*E(12)+5*E(12)^3, ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -10*E(12)+5*E(12)^3, ("twoM") := -19 ),
                rec( ("e") := -924*E(4), ("twoM") := -7 ),
                rec( ("e") := -1332*E(12)+666*E(12)^3, ("twoM") := -3 ),
                rec( ("e") := -2596*E(4), ("twoM") := 1 ),
                rec( ("e") := -1200*E(12)+600*E(12)^3, ("twoM") := 5 ),
                rec( ("e") := -324*E(4), ("twoM") := 9 ),
                rec( ("e") := -18*E(12)+9*E(12)^3, ("twoM") := 13 ),
                rec( ("e") := 4*E(4), ("twoM") := 17 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 33+66*E(3), ("twoM") := -19 ),
                rec( ("e") := -4999, ("twoM") := -15 ),
                rec( ("e") := -21896, ("twoM") := -7 ),
                rec( ("e") := 92378+184756*E(3), ("twoM") := -3 ),
                rec( ("e") := -4862, ("twoM") := 1 ),
                rec( ("e") := -76024+-152048*E(3), ("twoM") := 5 ),
                rec( ("e") := 54128, ("twoM") := 9 ),
                rec( ("e") := -7939+-15878*E(3), ("twoM") := 13 ),
                rec( ("e") := 2973, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -2973, ("twoM") := -17 ),
                rec( ("e") := 7939+15878*E(3), ("twoM") := -13 ),
                rec( ("e") := -54128, ("twoM") := -9 ),
                rec( ("e") := 76024+152048*E(3), ("twoM") := -5 ),
                rec( ("e") := 4862, ("twoM") := -1 ),
                rec( ("e") := -92378+-184756*E(3), ("twoM") := 3 ),
                rec( ("e") := 21896, ("twoM") := 7 ),
                rec( ("e") := 4999, ("twoM") := 15 ),
                rec( ("e") := -33+-66*E(3), ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -2973, ("twoM") := -17 ),
                rec( ("e") := -7939+-15878*E(3), ("twoM") := -13 ),
                rec( ("e") := -54128, ("twoM") := -9 ),
                rec( ("e") := -76024+-152048*E(3), ("twoM") := -5 ),
                rec( ("e") := 4862, ("twoM") := -1 ),
                rec( ("e") := 92378+184756*E(3), ("twoM") := 3 ),
                rec( ("e") := 21896, ("twoM") := 7 ),
                rec( ("e") := 4999, ("twoM") := 15 ),
                rec( ("e") := 33+66*E(3), ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 33+66*E(3), ("twoM") := -19 ),
                rec( ("e") := 4999, ("twoM") := -15 ),
                rec( ("e") := 21896, ("twoM") := -7 ),
                rec( ("e") := 92378+184756*E(3), ("twoM") := -3 ),
                rec( ("e") := 4862, ("twoM") := 1 ),
                rec( ("e") := -76024+-152048*E(3), ("twoM") := 5 ),
                rec( ("e") := -54128, ("twoM") := 9 ),
                rec( ("e") := -7939+-15878*E(3), ("twoM") := 13 ),
                rec( ("e") := -2973, ("twoM") := 17 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -19 ),
                rec( ("e") := -51+-102*E(3), ("twoM") := -15 ),
                rec( ("e") := 628, ("twoM") := -11 ),
                rec( ("e") := 532+1064*E(3), ("twoM") := -7 ),
                rec( ("e") := 78, ("twoM") := -3 ),
                rec( ("e") := -858+-1716*E(3), ("twoM") := 1 ),
                rec( ("e") := -572, ("twoM") := 5 ),
                rec( ("e") := 132+264*E(3), ("twoM") := 9 ),
                rec( ("e") := 121, ("twoM") := 13 ),
                rec( ("e") := -11+-22*E(3), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 11+22*E(3), ("twoM") := -17 ),
                rec( ("e") := -121, ("twoM") := -13 ),
                rec( ("e") := -132+-264*E(3), ("twoM") := -9 ),
                rec( ("e") := 572, ("twoM") := -5 ),
                rec( ("e") := 858+1716*E(3), ("twoM") := -1 ),
                rec( ("e") := -78, ("twoM") := 3 ),
                rec( ("e") := -532+-1064*E(3), ("twoM") := 7 ),
                rec( ("e") := -628, ("twoM") := 11 ),
                rec( ("e") := 51+102*E(3), ("twoM") := 15 ),
                rec( ("e") := -1, ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -11+-22*E(3), ("twoM") := -17 ),
                rec( ("e") := -121, ("twoM") := -13 ),
                rec( ("e") := 132+264*E(3), ("twoM") := -9 ),
                rec( ("e") := 572, ("twoM") := -5 ),
                rec( ("e") := -858+-1716*E(3), ("twoM") := -1 ),
                rec( ("e") := -78, ("twoM") := 3 ),
                rec( ("e") := 532+1064*E(3), ("twoM") := 7 ),
                rec( ("e") := -628, ("twoM") := 11 ),
                rec( ("e") := -51+-102*E(3), ("twoM") := 15 ),
                rec( ("e") := -1, ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -19 ),
                rec( ("e") := -51+-102*E(3), ("twoM") := -15 ),
                rec( ("e") := -628, ("twoM") := -11 ),
                rec( ("e") := 532+1064*E(3), ("twoM") := -7 ),
                rec( ("e") := -78, ("twoM") := -3 ),
                rec( ("e") := -858+-1716*E(3), ("twoM") := 1 ),
                rec( ("e") := 572, ("twoM") := 5 ),
                rec( ("e") := 132+264*E(3), ("twoM") := 9 ),
                rec( ("e") := -121, ("twoM") := 13 ),
                rec( ("e") := -11+-22*E(3), ("twoM") := 17 )
              ],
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
                rec( ("e") := 39, ("twoM") := -19 ),
                rec( ("e") := -8398, ("twoM") := -3 ),
                rec( ("e") := -11628, ("twoM") := 5 ),
                rec( ("e") := -513, ("twoM") := 13 ),
                rec( ("e") := 20, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 20, ("twoM") := -21 ),
                rec( ("e") := -513, ("twoM") := -13 ),
                rec( ("e") := -11628, ("twoM") := -5 ),
                rec( ("e") := -8398, ("twoM") := 3 ),
                rec( ("e") := 39, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -15 ),
                rec( ("e") := 12, ("twoM") := -7 ),
                rec( ("e") := -26, ("twoM") := 1 ),
                rec( ("e") := 12, ("twoM") := 9 ),
                rec( ("e") := 1, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("twoM") := -17 ),
                rec( ("e") := 12, ("twoM") := -9 ),
                rec( ("e") := -26, ("twoM") := -1 ),
                rec( ("e") := 12, ("twoM") := 7 ),
                rec( ("e") := 1, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 11, ("twoM") := -19 ),
                rec( ("e") := 259, ("twoM") := -11 ),
                rec( ("e") := 1430, ("twoM") := -3 ),
                rec( ("e") := -610, ("twoM") := 5 ),
                rec( ("e") := -65, ("twoM") := 13 ),
                rec( ("e") := -1, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("twoM") := -21 ),
                rec( ("e") := -65, ("twoM") := -13 ),
                rec( ("e") := -610, ("twoM") := -5 ),
                rec( ("e") := 1430, ("twoM") := 3 ),
                rec( ("e") := 259, ("twoM") := 11 ),
                rec( ("e") := 11, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 663, ("twoM") := -19 ),
                rec( ("e") := 41990, ("twoM") := -3 ),
                rec( ("e") := -100776+-201552*E(3), ("twoM") := 1 ),
                rec( ("e") := 77520, ("twoM") := 5 ),
                rec( ("e") := -25840+-51680*E(3), ("twoM") := 9 ),
                rec( ("e") := 6555, ("twoM") := 13 ),
                rec( ("e") := -360+-720*E(3), ("twoM") := 17 ),
                rec( ("e") := 248, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 248, ("twoM") := -21 ),
                rec( ("e") := -360+-720*E(3), ("twoM") := -17 ),
                rec( ("e") := 6555, ("twoM") := -13 ),
                rec( ("e") := -25840+-51680*E(3), ("twoM") := -9 ),
                rec( ("e") := 77520, ("twoM") := -5 ),
                rec( ("e") := -100776+-201552*E(3), ("twoM") := -1 ),
                rec( ("e") := 41990, ("twoM") := 3 ),
                rec( ("e") := 663, ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 248, ("twoM") := -21 ),
                rec( ("e") := 360+720*E(3), ("twoM") := -17 ),
                rec( ("e") := 6555, ("twoM") := -13 ),
                rec( ("e") := 25840+51680*E(3), ("twoM") := -9 ),
                rec( ("e") := 77520, ("twoM") := -5 ),
                rec( ("e") := 100776+201552*E(3), ("twoM") := -1 ),
                rec( ("e") := 41990, ("twoM") := 3 ),
                rec( ("e") := 663, ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -663, ("twoM") := -19 ),
                rec( ("e") := -41990, ("twoM") := -3 ),
                rec( ("e") := -100776+-201552*E(3), ("twoM") := 1 ),
                rec( ("e") := -77520, ("twoM") := 5 ),
                rec( ("e") := -25840+-51680*E(3), ("twoM") := 9 ),
                rec( ("e") := -6555, ("twoM") := 13 ),
                rec( ("e") := -360+-720*E(3), ("twoM") := 17 ),
                rec( ("e") := -248, ("twoM") := 21 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 4443*E(4), ("twoM") := -19 ),
                rec( ("e") := -109502*E(12)+54751*E(12)^3, ("twoM") := -15 ),
                rec( ("e") := -594626*E(4), ("twoM") := -3 ),
                rec( ("e") := -620364*E(12)+310182*E(12)^3, ("twoM") := 1 ),
                rec( ("e") := 620568*E(4), ("twoM") := 5 ),
                rec( ("e") := 413712*E(12)+-206856*E(12)^3, ("twoM") := 9 ),
                rec( ("e") := -193905*E(4), ("twoM") := 13 ),
                rec( ("e") := -11526*E(12)+5763*E(12)^3, ("twoM") := 17 ),
                rec( ("e") := -320*E(4), ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -320*E(4), ("twoM") := -21 ),
                rec( ("e") := -11526*E(12)+5763*E(12)^3, ("twoM") := -17 ),
                rec( ("e") := -193905*E(4), ("twoM") := -13 ),
                rec( ("e") := 413712*E(12)+-206856*E(12)^3, ("twoM") := -9 ),
                rec( ("e") := 620568*E(4), ("twoM") := -5 ),
                rec( ("e") := -620364*E(12)+310182*E(12)^3, ("twoM") := -1 ),
                rec( ("e") := -594626*E(4), ("twoM") := 3 ),
                rec( ("e") := -109502*E(12)+54751*E(12)^3, ("twoM") := 15 ),
                rec( ("e") := 4443*E(4), ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 320*E(4), ("twoM") := -21 ),
                rec( ("e") := -11526*E(12)+5763*E(12)^3, ("twoM") := -17 ),
                rec( ("e") := 193905*E(4), ("twoM") := -13 ),
                rec( ("e") := 413712*E(12)+-206856*E(12)^3, ("twoM") := -9 ),
                rec( ("e") := -620568*E(4), ("twoM") := -5 ),
                rec( ("e") := -620364*E(12)+310182*E(12)^3, ("twoM") := -1 ),
                rec( ("e") := 594626*E(4), ("twoM") := 3 ),
                rec( ("e") := -109502*E(12)+54751*E(12)^3, ("twoM") := 15 ),
                rec( ("e") := -4443*E(4), ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 4443*E(4), ("twoM") := -19 ),
                rec( ("e") := 109502*E(12)+-54751*E(12)^3, ("twoM") := -15 ),
                rec( ("e") := -594626*E(4), ("twoM") := -3 ),
                rec( ("e") := 620364*E(12)+-310182*E(12)^3, ("twoM") := 1 ),
                rec( ("e") := 620568*E(4), ("twoM") := 5 ),
                rec( ("e") := -413712*E(12)+206856*E(12)^3, ("twoM") := 9 ),
                rec( ("e") := -193905*E(4), ("twoM") := 13 ),
                rec( ("e") := 11526*E(12)+-5763*E(12)^3, ("twoM") := 17 ),
                rec( ("e") := -320*E(4), ("twoM") := 21 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 363, ("twoM") := -19 ),
                rec( ("e") := -9020+-18040*E(3), ("twoM") := -15 ),
                rec( ("e") := -102831, ("twoM") := -11 ),
                rec( ("e") := 167310, ("twoM") := -3 ),
                rec( ("e") := 56680+113360*E(3), ("twoM") := 1 ),
                rec( ("e") := -53310, ("twoM") := 5 ),
                rec( ("e") := -50784+-101568*E(3), ("twoM") := 9 ),
                rec( ("e") := -13065, ("twoM") := 13 ),
                rec( ("e") := 4660+9320*E(3), ("twoM") := 17 ),
                rec( ("e") := -3, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("twoM") := -21 ),
                rec( ("e") := 4660+9320*E(3), ("twoM") := -17 ),
                rec( ("e") := -13065, ("twoM") := -13 ),
                rec( ("e") := -50784+-101568*E(3), ("twoM") := -9 ),
                rec( ("e") := -53310, ("twoM") := -5 ),
                rec( ("e") := 56680+113360*E(3), ("twoM") := -1 ),
                rec( ("e") := 167310, ("twoM") := 3 ),
                rec( ("e") := -102831, ("twoM") := 11 ),
                rec( ("e") := -9020+-18040*E(3), ("twoM") := 15 ),
                rec( ("e") := 363, ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("twoM") := -21 ),
                rec( ("e") := -4660+-9320*E(3), ("twoM") := -17 ),
                rec( ("e") := -13065, ("twoM") := -13 ),
                rec( ("e") := 50784+101568*E(3), ("twoM") := -9 ),
                rec( ("e") := -53310, ("twoM") := -5 ),
                rec( ("e") := -56680+-113360*E(3), ("twoM") := -1 ),
                rec( ("e") := 167310, ("twoM") := 3 ),
                rec( ("e") := -102831, ("twoM") := 11 ),
                rec( ("e") := 9020+18040*E(3), ("twoM") := 15 ),
                rec( ("e") := 363, ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := -363, ("twoM") := -19 ),
                rec( ("e") := -9020+-18040*E(3), ("twoM") := -15 ),
                rec( ("e") := 102831, ("twoM") := -11 ),
                rec( ("e") := -167310, ("twoM") := -3 ),
                rec( ("e") := 56680+113360*E(3), ("twoM") := 1 ),
                rec( ("e") := 53310, ("twoM") := 5 ),
                rec( ("e") := -50784+-101568*E(3), ("twoM") := 9 ),
                rec( ("e") := 13065, ("twoM") := 13 ),
                rec( ("e") := 4660+9320*E(3), ("twoM") := 17 ),
                rec( ("e") := 3, ("twoM") := 21 )
              ],
              ("mu") := 4
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 4,
          ("from") := rec( ("irrep") := "1G3hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 7+14*E(3), ("twoM") := -19 ),
                rec( ("e") := 14, ("twoM") := -15 ),
                rec( ("e") := -77+-154*E(3), ("twoM") := -11 ),
                rec( ("e") := -1368, ("twoM") := -7 ),
                rec( ("e") := -546+-1092*E(3), ("twoM") := -3 ),
                rec( ("e") := -364, ("twoM") := 1 ),
                rec( ("e") := 14+28*E(3), ("twoM") := 5 ),
                rec( ("e") := 168, ("twoM") := 9 ),
                rec( ("e") := 91+182*E(3), ("twoM") := 13 ),
                rec( ("e") := 14, ("twoM") := 17 ),
                rec( ("e") := -1+-2*E(3), ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1+-2*E(3), ("twoM") := -21 ),
                rec( ("e") := 14, ("twoM") := -17 ),
                rec( ("e") := 91+182*E(3), ("twoM") := -13 ),
                rec( ("e") := 168, ("twoM") := -9 ),
                rec( ("e") := 14+28*E(3), ("twoM") := -5 ),
                rec( ("e") := -364, ("twoM") := -1 ),
                rec( ("e") := -546+-1092*E(3), ("twoM") := 3 ),
                rec( ("e") := -1368, ("twoM") := 7 ),
                rec( ("e") := -77+-154*E(3), ("twoM") := 11 ),
                rec( ("e") := 14, ("twoM") := 15 ),
                rec( ("e") := 7+14*E(3), ("twoM") := 19 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("twoM") := -21 ),
                rec( ("e") := 14, ("twoM") := -17 ),
                rec( ("e") := -91+-182*E(3), ("twoM") := -13 ),
                rec( ("e") := 168, ("twoM") := -9 ),
                rec( ("e") := -14+-28*E(3), ("twoM") := -5 ),
                rec( ("e") := -364, ("twoM") := -1 ),
                rec( ("e") := 546+1092*E(3), ("twoM") := 3 ),
                rec( ("e") := -1368, ("twoM") := 7 ),
                rec( ("e") := 77+154*E(3), ("twoM") := 11 ),
                rec( ("e") := 14, ("twoM") := 15 ),
                rec( ("e") := -7+-14*E(3), ("twoM") := 19 )
              ],
              ("mu") := 3
            ),
            rec(
              ("components") := [
                rec( ("e") := 7+14*E(3), ("twoM") := -19 ),
                rec( ("e") := -14, ("twoM") := -15 ),
                rec( ("e") := -77+-154*E(3), ("twoM") := -11 ),
                rec( ("e") := 1368, ("twoM") := -7 ),
                rec( ("e") := -546+-1092*E(3), ("twoM") := -3 ),
                rec( ("e") := 364, ("twoM") := 1 ),
                rec( ("e") := 14+28*E(3), ("twoM") := 5 ),
                rec( ("e") := -168, ("twoM") := 9 ),
                rec( ("e") := 91+182*E(3), ("twoM") := 13 ),
                rec( ("e") := -14, ("twoM") := 17 ),
                rec( ("e") := -1+-2*E(3), ("twoM") := 21 )
              ],
              ("mu") := 4
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2Th#/subduction_basis",
    ("full_set") := "double/2Th#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1G3h") := 0, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("E1h") := 0 ),
      rec( ("1G3h") := 1, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("E1h") := 1 ),
      rec( ("1G3h") := 2, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("E1h") := 3 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1G3h") := 0, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("E1h") := 0 ),
      rec( ("1G3h") := 1, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("E1h") := 1 ),
      rec( ("1G3h") := 2, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("E1h") := 3 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/Th-T#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n14",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n14",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 6,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n14",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 4,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C2#",
        ("symbol") := "2C_2h(C_2)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 3,
        ("covers") := [ "n04", "n06" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 4,
        ("covers") := [ "n05", "n07" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n08", "n09", "n10" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 16,
        ("record") := "magnetic-double/2D2h-D2#",
        ("symbol") := "2D_2h(D_2)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 24,
        ("record") := "double/2T#",
        ("symbol") := "2T"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 1,
        ("covers") := [ "n11", "n12", "n13" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n14",
        ("order") := 48,
        ("record") := "magnetic-double/2Th-T#",
        ("symbol") := "2T_h(T)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T", ("multiplicity") := 1 )
      ],
      ("corepresentation") := "1G3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 4 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T", ("multiplicity") := 3 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2T#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/Th-T#/corepresentations",
  ("vector_products") := "magnetic/Th-T#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 7, ("2,1") := 5, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 1, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 24, ("2,1") := 16, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 16, ("1,3") := 24, ("2,1") := 8, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1G3h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 5, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 1, ("1,3") := 7, ("2,1") := 5, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 1, ("2,2") := 4, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 1, 0, 2, 0, 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 16, ("1,3") := 16, ("2,1") := 16, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 8, ("1,3") := 24, ("2,1") := 16, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 16, ("1,3") := 24, ("2,1") := 8, ("2,2") := 20, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 3, 2, 4, 2, 2, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    )
  ]
);
