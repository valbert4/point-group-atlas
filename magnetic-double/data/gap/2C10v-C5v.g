# 2C10v-C5v (2C_10v(C_5v)): data/json/2C10v-C5v.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C10",
      ("element_order") := 10,
      ("inverse_class") := "bC10",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC10",
      ("element_order") := 10,
      ("inverse_class") := "C10",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C103",
      ("element_order") := 10,
      ("inverse_class") := "bC103",
      ("power_map") := "C52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC103",
      ("element_order") := 10,
      ("inverse_class") := "C103",
      ("power_map") := "C52"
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
      ("class") := "sv",
      ("element_order") := 2,
      ("inverse_class") := "sv",
      ("power_map") := "E"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E1", "E2", "E1h", "E3h", "1E5h", "2E5h" ],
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
            ("pointer") := "double/2C5v#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2C5v#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/3/couplings/0",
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
            ("pointer") := "double/2C5v#/clebsch_gordan/products/4/couplings/0",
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
            ("pointer") := "double/2C5v#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "2E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "1E5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(5)^2+-1*E(5)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(5)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(5)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/8/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 1+-1*E(5)^2+-1*E(5)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(5), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(5), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "2E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 2+2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(20)^4+E(20)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(20)+E(20)^3+-1*E(20)^5+E(20)^7, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(20)^4+-1*E(20)^5, ("i") := 1, ("k") := 1 ) ]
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
            ("N") := 2+-1*E(5)^2+-1*E(5)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(5)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(5)^3, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "1E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4,
            ("c") := "2E5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 3+E(5)^2+E(5)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 2+E(5)+E(5)^2+E(5)^3, ("i") := 1, ("k") := 2 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -2+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 2, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 3+E(5)^2+E(5)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(5), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(5), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(20)^3+-1*E(20)^7,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(20)^3, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+E(20)^2+-1*E(20)^4+E(20)^5+E(20)^6, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(20)^3+E(20)^7,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(20)^3, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+E(20)^2+-1*E(20)^4+-1*E(20)^5+E(20)^6, ("i") := 1, ("k") := 1 )
                ]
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
            ("N") := 4+-2*E(5)^2+-2*E(5)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(5)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(5)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(5)^2+2*E(5)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(5)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(5)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/16/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(5)^2+-1*E(5)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(5)^3, ("i") := 2, ("k") := 1 ) ]
              ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(5)^3, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/17/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 2+E(20)^3+-1*E(20)^7,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(20)^7, ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(20)^2+-1*E(20)^5, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-1*E(20)^3+E(20)^7,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(20)^7, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(20)^2+E(20)^5, ("i") := 1, ("k") := 1 ) ]
              )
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
            ("N") := 6+2*E(5)^2+2*E(5)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(5)+E(5)^2+E(5)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -2+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-2*E(5)^2+-2*E(5)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(5)^2+E(5)^3,
            ("c") := "E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(5)^3, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(5)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("N") := 2+2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(20), ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1*E(20)^5+-1*E(20)^6, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [ rec( ("e") := 1+-1*E(20), ("i") := 2, ("k") := 1 ) ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := E(20)^5+-1*E(20)^6, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E5h",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5v#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 2, -2, -1*E(5)^2+-1*E(5)^3, E(5)^2+E(5)^3, -1+-1*E(5)^2+-1*E(5)^3, 1+E(5)^2+E(5)^3, 0, 0 ],
      [ 2, -2, 1+E(5)^2+E(5)^3, -1+-1*E(5)^2+-1*E(5)^3, E(5)^2+E(5)^3, -1*E(5)^2+-1*E(5)^3, 0, 0 ],
      [ 1, -1, -1, 1, 1, -1, E(4), -1*E(4) ],
      [ 1, -1, -1, 1, 1, -1, -1*E(4), E(4) ]
    ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C5" ], [ "bC5" ], [ "C52" ], [ "bC52" ], [ "sv" ], [ "bsv" ] ],
    ("rows") := [ [ "E1h" ], [ "E3h" ], [ "1E5h" ], [ "2E5h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(5)^2 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(5) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3h"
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
    )
  ],
  ("frame") := "magnetic/C10v-C5v#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "E1", "E2", "E1h", "E3h", "1E5h", "2E5h" ],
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
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ]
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
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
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
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "1E5h",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E5h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E5h",
        ("b") := "2E5h",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C10v#",
    ("H") := "double/2C5v#",
    ("abstract_type") := "(Z_10 x Z_2) : Z_2",
    ("centralizer") := rec( ("normalizer_index") := 20, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/C10v-C5v#",
    ("gap_smallgroup_id") := [ 40, 8 ],
    ("hermann_mauguin") := "^d10'mm'",
    ("magnetic_type") := "III",
    ("node") := "n10",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_10h1'" ),
    ("symbol") := "2C_10v(C_5v)",
    ("symmetry_number") := "rotation/C10v#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ],
          ("degree") := 10
        ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 12
        )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 24,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 6, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C5v#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 10 )
          ],
          ("irrep") := "A2",
          ("module") := "double/2C5v#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 5 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 7 )
          ],
          ("irrep") := "1E5h",
          ("module") := "double/2C5v#/invariants/binary/semi_invariants/1"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 5 ),
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 7 )
          ],
          ("irrep") := "2E5h",
          ("module") := "double/2C5v#/invariants/binary/semi_invariants/2"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2C5v#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/C10v-C5v#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C10v-C5v#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C10v-C5v.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E4", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 0, 0, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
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
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 2, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 0, 1, 0, 0, 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 0, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1 ]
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
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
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
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E4", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 0, 0, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 1, 1, 0, 0, 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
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
            rec( ("irrep") := "B1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 ),
            rec( ("irrep") := "E2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E3", ("multiplicity") := 1 ),
            rec( ("irrep") := "E4", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 2, 3, 5, 6, 8 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 3, 4, 6 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 5, 7, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 3, 5, 6 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 2, 1, 2, 1, 2, 2, 2, 1, 2, 1 ] ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 1, 2, 1, 2, 2, 2, 1, 2, 1, 2 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 2, 2, 1, 2, 1, 2, 1, 2, 1, 2 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 0, 2, 1, 2, 1, 2, 1, 2, 1, 2, 2 ]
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
        rec( ("irrep") := "B1", ("multiplicity") := 1 ),
        rec( ("irrep") := "E4", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1", ("multiplicity") := 1 ),
        rec( ("irrep") := "E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 6, 7, 8, 9, 14, 15, 16, 17, 31, 30, 32, 33, 35, 34, 36, 37, 39, 38 ]
  ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C10", ("elements") := [ 2, 4 ], ("sign") := -1 ),
    rec( ("class") := "bC10", ("elements") := [ 3, 5 ], ("sign") := -1 ),
    rec( ("class") := "C5", ("elements") := [ 6, 8 ], ("sign") := 1 ),
    rec( ("class") := "bC5", ("elements") := [ 7, 9 ], ("sign") := 1 ),
    rec( ("class") := "C103", ("elements") := [ 10, 12 ], ("sign") := -1 ),
    rec( ("class") := "bC103", ("elements") := [ 11, 13 ], ("sign") := -1 ),
    rec( ("class") := "C52", ("elements") := [ 14, 16 ], ("sign") := 1 ),
    rec( ("class") := "bC52", ("elements") := [ 15, 17 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 18, 19 ], ("sign") := -1 ),
    rec(
      ("class") := "sv",
      ("elements") := [ 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 ],
      ("sign") := -1
    ),
    rec(
      ("class") := "sd",
      ("elements") := [ 30, 31, 32, 33, 34, 35, 36, 37, 38, 39 ],
      ("sign") := 1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2C10v#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := E(4), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(5), ("function") := "s", ("twoMs") := 1 ) ],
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
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(5), ("function") := "p_z", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(5), ("function") := "p_x", ("twoMs") := -1 ),
                      rec(
                        ("e") := E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
                        ("function") := "p_y",
                        ("twoMs") := -1
                      )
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
                      rec( ("e") := E(4), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(5)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(20)^7, ("function") := "p_y", ("twoMs") := 1 )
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
                    ("components") := [ rec( ("e") := E(4), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(5), ("function") := "d_z2", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec(
                        ("e") := E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
                        ("function") := "d_yz",
                        ("twoMs") := -1
                      ),
                      rec( ("e") := -1*E(5), ("function") := "d_zx", ("twoMs") := -1 )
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
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(20)^7, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(5)^3, ("function") := "d_zx", ("twoMs") := 1 )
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
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(5)^3, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(20)^7, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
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
                      rec( ("e") := E(8)^3, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "d_xy", ("twoMs") := -1 )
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
                      rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "d_xy", ("twoMs") := 1 ),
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(4), ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(5), ("function") := "f_z3", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(5), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec(
                        ("e") := E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
                        ("function") := "f_yz2",
                        ("twoMs") := -1
                      )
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
                      rec( ("e") := E(4), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(5)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(20)^7, ("function") := "f_yz2", ("twoMs") := 1 )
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
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(5)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(20)^7, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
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
                      rec( ("e") := -1*E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(8)^3, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8), ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "f_xyz", ("twoMs") := -1 )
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
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(8)^3, ("function") := "f_xyz", ("twoMs") := -1 )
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
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(5)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(20)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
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
                      rec( ("e") := -1*E(8)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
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
                      rec( ("e") := E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(8)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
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
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5), ("i") := 2 ) ] )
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(5)^3, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "1E5h",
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
          ("corepresentation") := "2E5h",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := E(8), ("i") := 1 ), rec( ("e") := E(8), ("i") := 2 ) ]
            )
          ]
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
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(5)^3, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E7h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E9h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 79,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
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
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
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
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := -19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(5)^3, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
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
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := -19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := -9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E9h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5), ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(4), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(5)^3, ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := -1*E(8)^3,
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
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
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 5 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -5 )
              ],
              ("factor") := E(8),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "2E5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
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
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2C10v#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E5h") := 0, ("2E5h") := 0, ("E1h") := 1, ("E3h") := 0 ),
      rec( ("1E5h") := 0, ("2E5h") := 0, ("E1h") := 1, ("E3h") := 1 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 1, ("E3h") := 1 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 1, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 2, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 3, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 3, ("E3h") := 3 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E5h") := 0, ("2E5h") := 0, ("E1h") := 1, ("E3h") := 0 ),
      rec( ("1E5h") := 0, ("2E5h") := 0, ("E1h") := 1, ("E3h") := 1 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 1, ("E3h") := 1 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 1, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 2, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 3, ("E3h") := 2 ),
      rec( ("1E5h") := 1, ("2E5h") := 1, ("E1h") := 3, ("E3h") := 3 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C10v-C5v#/subgroup_lattice",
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
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 5,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "magnetic-double/2C1v-C1#",
        ("symbol") := "2C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 5,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n08",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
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
        ("record") := "magnetic-double/2C2v-C1v#",
        ("symbol") := "2C_2v(C_1v)"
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
        ("centralizer") := "n12",
        ("class_size") := 2,
        ("covers") := [ "n02", "n07" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 10,
        ("record") := "magnetic-double/C10-C5#",
        ("symbol") := "C_10(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n03", "n07" ],
        ("id") := "n11",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n13",
        ("order") := 10,
        ("record") := "magnetic-double/C5v-C5#",
        ("symbol") := "C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n04", "n09", "n10" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2C10-C5#",
        ("symbol") := "2C_10(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n05", "n09", "n11" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "magnetic-double/2C5v-C5#",
        ("symbol") := "2C_5v(C_5)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n09" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 20,
        ("record") := "double/2C5v#",
        ("symbol") := "2C_5v"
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
        ("record") := "magnetic-double/2C10v-C5v#",
        ("symbol") := "2C_10v(C_5v)"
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
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "1E5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "2E5h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "2E5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E5h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2C5v#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C10v-C5v#/corepresentations",
  ("vector_products") := "magnetic/C10v-C5v#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 9, ("2,1") := 3, ("2,2") := 7, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 5, ("2,1") := 7, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 7, ("2,2") := 7, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 7, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 2, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 1, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 1, 0, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 5, ("2,2") := 11, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 8, ("2,1") := 4, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 6, ("2,1") := 4, ("2,2") := 11, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 4, ("2,1") := 2, ("2,2") := 11, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1, 0, 1, 0, 0, 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 1, 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2E5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 7, ("1,3") := 9, ("2,1") := 3, ("2,2") := 7, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 5, ("2,1") := 7, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 3, ("2,1") := 7, ("2,2") := 7, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 7, ("2,1") := 5, ("2,2") := 7, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 2, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 10 ], ("numerator") := [ 1, 0, 0, 0, 1, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 1, 0, 0, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 9, ("1,2") := 18, ("1,3") := 27, ("2,1") := 15, ("2,2") := 32, ("3,1") := 27 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 18, ("1,3") := 25, ("2,1") := 18, ("2,2") := 32, ("3,1") := 25 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 14, ("1,3") := 21, ("2,1") := 18, ("2,2") := 32, ("3,1") := 21 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 15, ("1,3") := 23, ("2,1") := 14, ("2,2") := 32, ("3,1") := 23 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 10 ],
          ("numerator") := [ 2, 1, 3, 3, 3, 4, 4, 3, 3, 3, 1, 2 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 5 ], ("numerator") := [ 2, 0, 1, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 1, 2, 1, 2, 2, 2, 1, 2, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 2, 2, 3, 3, 3, 1, 2 ] )
      )
    )
  ]
);
