# 2O-T (2O(T)): data/json/2O-T.json as a GAP record.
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
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "2E", "T", "E1h", "1G3h", "2G3h" ],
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
        ("a") := "A",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("c") := "2G3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/2/couplings/0",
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
            ("c") := "2G3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] ),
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
        ("a") := "2E",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "2G3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("c") := "E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "1G3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ) ] ),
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
            ("N") := 9,
            ("c") := "1G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1+-2*E(3), ("i") := 3, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+2*E(3), ("i") := 3, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 6+-6*E(12)+3*E(12)^3,
            ("c") := "2G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(12)+-1*E(12)^2+E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12)+-1*E(12)^2+E(12)^3, ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 9,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12)+-2*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+2*E(3), ("i") := 3, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-1*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+2*E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-2*E(3), ("i") := 3, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1G3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2T#/clebsch_gordan/products/10/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 6+6*E(12)+-3*E(12)^3,
            ("c") := "2G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(12)+E(12)^2, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := E(12)+E(12)^2, ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("N") := 6+-6*E(12)+3*E(12)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^2, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12), ("i") := 2, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+E(12)^2, ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 6+6*E(12)+-3*E(12)^3,
            ("c") := "1G3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^2+-1*E(12)^3, ("i") := 3, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(12), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^2+-1*E(12)^3, ("i") := 3, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "2G3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2T#/clebsch_gordan/products/11/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "A",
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
            ("c") := "T",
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
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "1E",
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
            ("N") := 4+-4*E(12)+2*E(12)^3,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+E(12), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+-1*E(12)+-1*E(12)^2+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+-1*E(12)+-1*E(12)^2+E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("c") := "2E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 6,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 2+E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 2+E(3), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12)+E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(12)+-1*E(12)^3, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1+-2*E(3), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+2*E(3), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "1G3h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "2E",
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
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(12), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(12)+E(12)^2, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12)+E(12)^2, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2T#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2T#/clebsch_gordan/products/16/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2G3h",
        ("b") := "2G3h",
        ("couplings") := [
          rec(
            ("N") := 4,
            ("c") := "1E",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+-1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+4*E(12)+-2*E(12)^3,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(12), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(12), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := 1+E(12)+-1*E(12)^2+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(12)+-1*E(12)^2+-1*E(12)^3, ("i") := 2, ("k") := 1 )
                ]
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
      [ 2, -2, 1, -1, 1, -1, 0 ],
      [ 2, -2, E(3), -1*E(3), -1+-1*E(3), 1+E(3), 0 ],
      [ 2, -2, -1+-1*E(3), 1+E(3), E(3), -1*E(3), 0 ]
    ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C3" ], [ "bC3" ], [ "C32" ], [ "bC32" ], [ "C2" ] ],
    ("rows") := [ [ "E1h" ], [ "1G3h" ], [ "2G3h" ] ]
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
      ("irrep") := "1G3h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, E(4) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "2G3h"
    )
  ],
  ("frame") := "magnetic/O-T#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E", "2E", "T", "E1h", "1G3h", "2G3h" ],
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
        ("a") := "A",
        ("b") := "2G3h",
        ("terms") := [ rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1G3h",
        ("terms") := [ rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "2G3h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "1G3h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "2E",
        ("b") := "2G3h",
        ("terms") := [ rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "T",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "2G3h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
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
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "2G3h",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "1G3h",
        ("terms") := [
          rec( ("corepresentation") := "2E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1G3h",
        ("b") := "2G3h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "2G3h",
        ("b") := "2G3h",
        ("terms") := [
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2O#",
    ("H") := "double/2T#",
    ("abstract_type") := "GL(2,3)",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/O-T#",
    ("gap_smallgroup_id") := [ 48, 29 ],
    ("hermann_mauguin") := "^d4'32'",
    ("magnetic_type") := "III",
    ("node") := "n11",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2O_h1'" ),
    ("symbol") := "2O(T)",
    ("symmetry_number") := "rotation/O#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 6 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 ),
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
          rec( ("exponents") := [ 0, 3, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 108 )
        ]
      ),
      ("ring") := "double/2T#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "1E",
          ("module") := "double/2T#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 4 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "2E",
          ("module") := "double/2T#/invariants/binary/semi_invariants/1"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2T#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/O-T#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/O-T#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2O-T.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1G3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "2G3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E", ("multiplicity") := 1 ),
            rec( ("irrep") := "T1", ("multiplicity") := 1 ),
            rec( ("irrep") := "T2", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 1, 4, 4, 7 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 1, 4, 4, 7 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 2, 6, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 3, 2, 6, 5 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 2, 1, 2, 1, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 2, 1, 2, 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 3, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 3, 2, 3 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1G3h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "2G3h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "T2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec(
    ("map") := [ 0, 1, 14, 15, 18, 19, 22, 23, 26, 27, 16, 17, 20, 21, 24, 25, 28, 29, 30, 31, 32, 33, 34, 35 ]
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
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2O#/spin_orbitals",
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
                ("corepresentation") := "1G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^7, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^11, ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^5, ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^7, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(48)^11, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := E(16)^5, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)+-1*E(48)^9, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(48)^13, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "p_z", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(48)+E(48)^9, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^13, ("function") := "p_y", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(16)^3, ("function") := "p_z", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "T1"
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
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^3+2*E(48)^11, ("function") := "d_x2-y2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "d_z2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^3+2*E(48)^11, ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^7, ("function") := "d_z2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^5+-1*E(48)^13, ("function") := "d_x2-y2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(16)^7, ("function") := "d_z2", ("twoMs") := 1 ),
                      rec( ("e") := E(48)^5+E(48)^13, ("function") := "d_x2-y2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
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
                ("corepresentation") := "1G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(16), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^3+E(48)^11, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^7+-1*E(48)^15, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16), ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^3+E(48)^11, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^7+E(48)^15, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^7, ("function") := "d_xy", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^5, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(16)^7, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^5, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "T2"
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
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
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
            ("orbital_id") := "A2"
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
                ("corepresentation") := "1G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -4*E(16)^5, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(48)^7, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(48)^11, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(48)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(48)^11, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 4*E(16)^5, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := -3*E(48)^7, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(48)^11, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(48)^7, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(48)^11, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 4*E(16)^3, ("function") := "f_z3", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(48)+-3*E(48)^9, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 3*E(48)^13, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -5*E(48)+5*E(48)^9, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := 5*E(48)^13, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := 4*E(16)^3, ("function") := "f_z3", ("twoMs") := 1 ),
                      rec( ("e") := -3*E(48)+3*E(48)^9, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 3*E(48)^13, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(48)+-5*E(48)^9, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := 5*E(48)^13, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "T1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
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
                ("corepresentation") := "1G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^3+-1*E(48)^11, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^7+-1*E(48)^15, ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 4*E(16), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(48)^3+-1*E(48)^11, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48)^7+E(48)^15, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^3+-1*E(48)^11, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^7+E(48)^15, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -4*E(16), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^3+-1*E(48)^11, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(48)^7+-1*E(48)^15, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "2G3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(48)^5, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(48), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := 4*E(16)^7, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(48)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(48)^5, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(48), ("function") := "f_yz2", ("twoMs") := -1 ),
                      rec( ("e") := 4*E(16)^7, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(48)^5, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(48), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "T2"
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
      ("irrep") := "E1h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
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
      ("irrep") := "E5h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "1G3h",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := -1*E(16)^5, ("i") := 2 ), rec( ("e") := E(16), ("i") := 4 ) ]
            ),
            rec(
              ("mu") := 2,
              ("terms") := [ rec( ("e") := -1*E(16), ("i") := 1 ), rec( ("e") := E(16)^5, ("i") := 3 ) ]
            )
          ]
        ),
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "2G3h",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := -1*E(16)^7, ("i") := 1 ), rec( ("e") := E(16)^3, ("i") := 3 ) ]
            ),
            rec(
              ("mu") := 2,
              ("terms") := [ rec( ("e") := E(16)^3, ("i") := 2 ), rec( ("e") := -1*E(16)^7, ("i") := 4 ) ]
            )
          ]
        )
      ],
      ("irrep") := "G3h",
      ("terms") := [
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
      ]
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
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(16), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := 1 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 2*E(48)^7+-1*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := E(16)^5, ("twoM") := 3 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 2*E(48)+-1*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 2*E(48)+-1*E(48)^9, ("twoM") := 1 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := -4*E(48)^7+2*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -1*E(16)^5, ("twoM") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := -4*E(48)^7+2*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := -1*E(16)^5, ("twoM") := 3 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16)^3, ("twoM") := -5 ),
                rec( ("e") := -4*E(48)+2*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := E(16)^3, ("twoM") := 3 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 4*E(48)+-2*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 5 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -7 ),
                rec( ("e") := -3*E(48)^3+6*E(48)^11, ("twoM") := -3 ),
                rec( ("e") := -5*E(16), ("twoM") := 1 ),
                rec( ("e") := -1*E(48)^3+2*E(48)^11, ("twoM") := 5 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(48)^3+-2*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := 5*E(16), ("twoM") := -1 ),
                rec( ("e") := 3*E(48)^3+-6*E(48)^11, ("twoM") := 3 ),
                rec( ("e") := -1*E(16), ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := -5 ),
                rec( ("e") := -5*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 3*E(48)^5+3*E(48)^13, ("twoM") := 3 ),
                rec( ("e") := E(16)^7, ("twoM") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 3*E(48)^5+3*E(48)^13, ("twoM") := -3 ),
                rec( ("e") := -5*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := 5 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 5*E(16), ("twoM") := -7 ),
                rec( ("e") := -14*E(16), ("twoM") := 1 ),
                rec( ("e") := -8*E(48)^3+16*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := E(16), ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -9 ),
                rec( ("e") := -8*E(48)^3+16*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := -14*E(16), ("twoM") := -1 ),
                rec( ("e") := 5*E(16), ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 3*E(16), ("twoM") := -7 ),
                rec( ("e") := 8*E(48)^3+-16*E(48)^11, ("twoM") := -3 ),
                rec( ("e") := 6*E(16), ("twoM") := 1 ),
                rec( ("e") := -1*E(16), ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16), ("twoM") := -9 ),
                rec( ("e") := 6*E(16), ("twoM") := -1 ),
                rec( ("e") := 8*E(48)^3+-16*E(48)^11, ("twoM") := 3 ),
                rec( ("e") := 3*E(16), ("twoM") := 7 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := -8*E(48)^5+-8*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := 14*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := -5*E(16)^7, ("twoM") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -14*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 8*E(48)^5+8*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := E(16)^7, ("twoM") := 9 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 6*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := -8*E(48)^5+-8*E(48)^13, ("twoM") := 3 ),
                rec( ("e") := 3*E(16)^7, ("twoM") := 7 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 8*E(48)^5+8*E(48)^13, ("twoM") := -3 ),
                rec( ("e") := -6*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := E(16)^7, ("twoM") := 9 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(48)^3+-2*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := -10*E(16), ("twoM") := -7 ),
                rec( ("e") := -42*E(16), ("twoM") := 1 ),
                rec( ("e") := 15*E(48)^3+-30*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := 4*E(16), ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -4*E(16), ("twoM") := -9 ),
                rec( ("e") := -15*E(48)^3+30*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := 42*E(16), ("twoM") := -1 ),
                rec( ("e") := 10*E(16), ("twoM") := 7 ),
                rec( ("e") := -1*E(48)^3+2*E(48)^11, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := 2*E(48)^7+-1*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := -26*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := -28*E(48)^7+14*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := 11*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := -6*E(48)^7+3*E(48)^15, ("twoM") := 9 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)^7+-3*E(48)^15, ("twoM") := -9 ),
                rec( ("e") := -11*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := 28*E(48)^7+-14*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := 26*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := 7 ),
                rec( ("e") := E(16)^5, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -4*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 15*E(48)^5+15*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := 42*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 10*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := 11 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 10*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 42*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 15*E(48)^5+15*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := -4*E(16)^7, ("twoM") := 9 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)+-3*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := 11*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := 28*E(48)+-14*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -26*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := -2*E(48)+E(48)^9, ("twoM") := 7 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 11 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := -2*E(48)+E(48)^9, ("twoM") := -7 ),
                rec( ("e") := -26*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 28*E(48)+-14*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := 11*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := 6*E(48)+-3*E(48)^9, ("twoM") := 9 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 3,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -2*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := 22*E(48)^7+-11*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := 33*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := 44*E(48)^7+-22*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := 9 ),
                rec( ("e") := E(16)^5, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^5, ("twoM") := -13 ),
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := -9 ),
                rec( ("e") := 44*E(48)^7+-22*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := 33*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := 22*E(48)^7+-11*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := -2*E(16)^5, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -5*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := 20*E(48)^7+-10*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := 9*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := -72*E(48)^7+36*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -35*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := -12*E(48)^7+6*E(48)^15, ("twoM") := 9 ),
                rec( ("e") := -1*E(16)^5, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -13 ),
                rec( ("e") := -12*E(48)^7+6*E(48)^15, ("twoM") := -9 ),
                rec( ("e") := -35*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := -72*E(48)^7+36*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := 9*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := 20*E(48)^7+-10*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := -5*E(16)^5, ("twoM") := 11 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16)^3, ("twoM") := -13 ),
                rec( ("e") := 2*E(48)+-1*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := -44*E(48)+22*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := 33*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := -22*E(48)+11*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := -2*E(16)^3, ("twoM") := 11 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 2*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := 22*E(48)+-11*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := -33*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 44*E(48)+-22*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := -2*E(48)+E(48)^9, ("twoM") := 9 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 13 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16)^3, ("twoM") := -13 ),
                rec( ("e") := -12*E(48)+6*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := 35*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := -72*E(48)+36*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -9*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := 20*E(48)+-10*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := 5*E(16)^3, ("twoM") := 11 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -5*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := -20*E(48)+10*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := 9*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 72*E(48)+-36*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := -35*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := 12*E(48)+-6*E(48)^9, ("twoM") := 9 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 13 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -15 ),
                rec( ("e") := -56*E(48)^3+112*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 273*E(16), ("twoM") := -7 ),
                rec( ("e") := -429*E(16), ("twoM") := 1 ),
                rec( ("e") := 91*E(16), ("twoM") := 9 ),
                rec( ("e") := -8*E(48)^3+16*E(48)^11, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 8*E(48)^3+-16*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := -91*E(16), ("twoM") := -9 ),
                rec( ("e") := 429*E(16), ("twoM") := -1 ),
                rec( ("e") := -273*E(16), ("twoM") := 7 ),
                rec( ("e") := 56*E(48)^3+-112*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := -1*E(16), ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 11*E(16), ("twoM") := -15 ),
                rec( ("e") := -40*E(48)^3+80*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := -645*E(16), ("twoM") := -7 ),
                rec( ("e") := -495*E(16), ("twoM") := 1 ),
                rec( ("e") := -704*E(48)^3+1408*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := 425*E(16), ("twoM") := 9 ),
                rec( ("e") := 40*E(48)^3+-80*E(48)^11, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -40*E(48)^3+80*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := -425*E(16), ("twoM") := -9 ),
                rec( ("e") := 704*E(48)^3+-1408*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := 495*E(16), ("twoM") := -1 ),
                rec( ("e") := 645*E(16), ("twoM") := 7 ),
                rec( ("e") := 40*E(48)^3+-80*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := -11*E(16), ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -15 ),
                rec( ("e") := E(48)^3+-2*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := -3*E(16), ("twoM") := -7 ),
                rec( ("e") := -51*E(48)^3+102*E(48)^11, ("twoM") := -3 ),
                rec( ("e") := -45*E(16), ("twoM") := 1 ),
                rec( ("e") := -13*E(48)^3+26*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := -17*E(16), ("twoM") := 9 ),
                rec( ("e") := -1*E(48)^3+2*E(48)^11, ("twoM") := 13 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(48)^3+-2*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := 17*E(16), ("twoM") := -9 ),
                rec( ("e") := 13*E(48)^3+-26*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := 45*E(16), ("twoM") := -1 ),
                rec( ("e") := 51*E(48)^3+-102*E(48)^11, ("twoM") := 3 ),
                rec( ("e") := 3*E(16), ("twoM") := 7 ),
                rec( ("e") := -1*E(48)^3+2*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := -1*E(16), ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 8*E(48)^5+8*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := 91*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := -429*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 273*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := 56*E(48)^5+56*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := E(16)^7, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^7, ("twoM") := -15 ),
                rec( ("e") := 56*E(48)^5+56*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 273*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -429*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 91*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := 8*E(48)^5+8*E(48)^13, ("twoM") := 13 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 40*E(48)^5+40*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := -425*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := -704*E(48)^5+-704*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := 495*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 645*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := -40*E(48)^5+-40*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := -11*E(16)^7, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -11*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -40*E(48)^5+-40*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 645*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 495*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := -704*E(48)^5+-704*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := -425*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := 40*E(48)^5+40*E(48)^13, ("twoM") := 13 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := -13 ),
                rec( ("e") := -17*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 13*E(48)^5+13*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := -45*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 51*E(48)^5+51*E(48)^13, ("twoM") := 3 ),
                rec( ("e") := -3*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := -1*E(48)^5+-1*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := E(16)^7, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -1*E(48)^5+-1*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := -3*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 51*E(48)^5+51*E(48)^13, ("twoM") := -3 ),
                rec( ("e") := -45*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 13*E(48)^5+13*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := -17*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := E(48)^5+E(48)^13, ("twoM") := 13 )
              ],
              ("mu") := 2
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
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 3,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -15 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 364*E(16), ("twoM") := -7 ),
                rec( ("e") := -858*E(16), ("twoM") := 1 ),
                rec( ("e") := 364*E(16), ("twoM") := 9 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := 13 ),
                rec( ("e") := E(16), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16), ("twoM") := -17 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := 364*E(16), ("twoM") := -9 ),
                rec( ("e") := -858*E(16), ("twoM") := -1 ),
                rec( ("e") := 364*E(16), ("twoM") := 7 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := E(16), ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 229*E(16), ("twoM") := -15 ),
                rec( ("e") := 320*E(48)^3+-640*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 988*E(16), ("twoM") := -7 ),
                rec( ("e") := -4290*E(16), ("twoM") := 1 ),
                rec( ("e") := -4992*E(48)^3+9984*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := -1700*E(16), ("twoM") := 9 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := 13 ),
                rec( ("e") := 37*E(16), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 37*E(16), ("twoM") := -17 ),
                rec( ("e") := -64*E(48)^3+128*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := -1700*E(16), ("twoM") := -9 ),
                rec( ("e") := -4992*E(48)^3+9984*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := -4290*E(16), ("twoM") := -1 ),
                rec( ("e") := 988*E(16), ("twoM") := 7 ),
                rec( ("e") := 320*E(48)^3+-640*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := 229*E(16), ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)^7+-3*E(48)^15, ("twoM") := -15 ),
                rec( ("e") := -20*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := 112*E(48)^7+-56*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := -340*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := 140*E(48)^7+-70*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -28*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := 4*E(16)^5, ("twoM") := 13 ),
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -2*E(48)^7+E(48)^15, ("twoM") := -17 ),
                rec( ("e") := 4*E(16)^5, ("twoM") := -13 ),
                rec( ("e") := -28*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := 140*E(48)^7+-70*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := -340*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := 112*E(48)^7+-56*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := -20*E(16)^5, ("twoM") := 11 ),
                rec( ("e") := 6*E(48)^7+-3*E(48)^15, ("twoM") := 15 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := -64*E(48)^5+-64*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := -364*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 858*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := -364*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := -64*E(48)^5+-64*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := -1*E(16)^7, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^7, ("twoM") := -15 ),
                rec( ("e") := 64*E(48)^5+64*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 364*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -858*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 364*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := 64*E(48)^5+64*E(48)^13, ("twoM") := 13 ),
                rec( ("e") := E(16)^7, ("twoM") := 17 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -37*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := -64*E(48)^5+-64*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := 1700*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := -4992*E(48)^5+-4992*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := 4290*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := -988*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := 320*E(48)^5+320*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := -229*E(16)^7, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 229*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -320*E(48)^5+-320*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 988*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -4290*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 4992*E(48)^5+4992*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := -1700*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := 64*E(48)^5+64*E(48)^13, ("twoM") := 13 ),
                rec( ("e") := 37*E(16)^7, ("twoM") := 17 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 2*E(48)+-1*E(48)^9, ("twoM") := -17 ),
                rec( ("e") := 4*E(16)^3, ("twoM") := -13 ),
                rec( ("e") := -28*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := -140*E(48)+70*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -340*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := -112*E(48)+56*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := -20*E(16)^3, ("twoM") := 11 ),
                rec( ("e") := -6*E(48)+3*E(48)^9, ("twoM") := 15 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)+-3*E(48)^9, ("twoM") := -15 ),
                rec( ("e") := 20*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := 112*E(48)+-56*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := 340*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 140*E(48)+-70*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := 28*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := -4*E(16)^3, ("twoM") := 13 ),
                rec( ("e") := -2*E(48)+E(48)^9, ("twoM") := 17 )
              ],
              ("mu") := 2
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
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 3,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 4,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 4*E(48)^3+-8*E(48)^11, ("twoM") := -19 ),
                rec( ("e") := -225*E(16), ("twoM") := -15 ),
                rec( ("e") := 816*E(48)^3+-1632*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 1428*E(16), ("twoM") := -7 ),
                rec( ("e") := -4862*E(16), ("twoM") := 1 ),
                rec( ("e") := 612*E(16), ("twoM") := 9 ),
                rec( ("e") := 204*E(48)^3+-408*E(48)^11, ("twoM") := 13 ),
                rec( ("e") := -25*E(16), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 25*E(16), ("twoM") := -17 ),
                rec( ("e") := -204*E(48)^3+408*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := -612*E(16), ("twoM") := -9 ),
                rec( ("e") := 4862*E(16), ("twoM") := -1 ),
                rec( ("e") := -1428*E(16), ("twoM") := 7 ),
                rec( ("e") := -816*E(48)^3+1632*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := 225*E(16), ("twoM") := 15 ),
                rec( ("e") := -4*E(48)^3+8*E(48)^11, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 13*E(48)^3+-26*E(48)^11, ("twoM") := -19 ),
                rec( ("e") := -12*E(16), ("twoM") := -15 ),
                rec( ("e") := -362*E(48)^3+724*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := -3990*E(16), ("twoM") := -7 ),
                rec( ("e") := -6006*E(16), ("twoM") := 1 ),
                rec( ("e") := 3562*E(48)^3+-7124*E(48)^11, ("twoM") := 5 ),
                rec( ("e") := -66*E(16), ("twoM") := 9 ),
                rec( ("e") := 115*E(48)^3+-230*E(48)^11, ("twoM") := 13 ),
                rec( ("e") := 90*E(16), ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -90*E(16), ("twoM") := -17 ),
                rec( ("e") := -115*E(48)^3+230*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := 66*E(16), ("twoM") := -9 ),
                rec( ("e") := -3562*E(48)^3+7124*E(48)^11, ("twoM") := -5 ),
                rec( ("e") := 6006*E(16), ("twoM") := -1 ),
                rec( ("e") := 3990*E(16), ("twoM") := 7 ),
                rec( ("e") := 362*E(48)^3+-724*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := 12*E(16), ("twoM") := 15 ),
                rec( ("e") := -13*E(48)^3+26*E(48)^11, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^5, ("twoM") := -19 ),
                rec( ("e") := 10*E(48)^7+-5*E(48)^15, ("twoM") := -15 ),
                rec( ("e") := -4*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := -56*E(48)^7+28*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := -414*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := -308*E(48)^7+154*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := 140*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := -152*E(48)^7+76*E(48)^15, ("twoM") := 9 ),
                rec( ("e") := 23*E(16)^5, ("twoM") := 13 ),
                rec( ("e") := -6*E(48)^7+3*E(48)^15, ("twoM") := 17 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)^7+-3*E(48)^15, ("twoM") := -17 ),
                rec( ("e") := -23*E(16)^5, ("twoM") := -13 ),
                rec( ("e") := 152*E(48)^7+-76*E(48)^15, ("twoM") := -9 ),
                rec( ("e") := -140*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := 308*E(48)^7+-154*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := 414*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := 56*E(48)^7+-28*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := 4*E(16)^5, ("twoM") := 11 ),
                rec( ("e") := -10*E(48)^7+5*E(48)^15, ("twoM") := 15 ),
                rec( ("e") := E(16)^5, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -25*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := -204*E(48)^5+-204*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := 612*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := -4862*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 1428*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := -816*E(48)^5+-816*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := -225*E(16)^7, ("twoM") := 15 ),
                rec( ("e") := -4*E(48)^5+-4*E(48)^13, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -4*E(48)^5+-4*E(48)^13, ("twoM") := -19 ),
                rec( ("e") := -225*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -816*E(48)^5+-816*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 1428*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -4862*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 612*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := -204*E(48)^5+-204*E(48)^13, ("twoM") := 13 ),
                rec( ("e") := -25*E(16)^7, ("twoM") := 17 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -90*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := 115*E(48)^5+115*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := 66*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 3562*E(48)^5+3562*E(48)^13, ("twoM") := -5 ),
                rec( ("e") := 6006*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 3990*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := -362*E(48)^5+-362*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := 12*E(16)^7, ("twoM") := 15 ),
                rec( ("e") := 13*E(48)^5+13*E(48)^13, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 13*E(48)^5+13*E(48)^13, ("twoM") := -19 ),
                rec( ("e") := 12*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -362*E(48)^5+-362*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 3990*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := 6006*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 3562*E(48)^5+3562*E(48)^13, ("twoM") := 5 ),
                rec( ("e") := 66*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := 115*E(48)^5+115*E(48)^13, ("twoM") := 13 ),
                rec( ("e") := -90*E(16)^7, ("twoM") := 17 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 6*E(48)+-3*E(48)^9, ("twoM") := -17 ),
                rec( ("e") := 23*E(16)^3, ("twoM") := -13 ),
                rec( ("e") := 152*E(48)+-76*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := 140*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := 308*E(48)+-154*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -414*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := 56*E(48)+-28*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := -4*E(16)^3, ("twoM") := 11 ),
                rec( ("e") := -10*E(48)+5*E(48)^9, ("twoM") := 15 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(16)^3, ("twoM") := -19 ),
                rec( ("e") := -10*E(48)+5*E(48)^9, ("twoM") := -15 ),
                rec( ("e") := -4*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := 56*E(48)+-28*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := -414*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 308*E(48)+-154*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := 140*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := 152*E(48)+-76*E(48)^9, ("twoM") := 9 ),
                rec( ("e") := 23*E(16)^3, ("twoM") := 13 ),
                rec( ("e") := 6*E(48)+-3*E(48)^9, ("twoM") := 17 )
              ],
              ("mu") := 2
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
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
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 3,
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
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 560*E(48)^3+-1120*E(48)^11, ("twoM") := -19 ),
                rec( ("e") := -4655*E(16), ("twoM") := -15 ),
                rec( ("e") := -27132*E(48)^3+54264*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 77520*E(16), ("twoM") := -7 ),
                rec( ("e") := 58786*E(16), ("twoM") := 1 ),
                rec( ("e") := -54264*E(16), ("twoM") := 9 ),
                rec( ("e") := 2485*E(16), ("twoM") := 17 ),
                rec( ("e") := -52*E(48)^3+104*E(48)^11, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -52*E(48)^3+104*E(48)^11, ("twoM") := -21 ),
                rec( ("e") := 2485*E(16), ("twoM") := -17 ),
                rec( ("e") := -54264*E(16), ("twoM") := -9 ),
                rec( ("e") := 58786*E(16), ("twoM") := -1 ),
                rec( ("e") := 77520*E(16), ("twoM") := 7 ),
                rec( ("e") := -27132*E(48)^3+54264*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := -4655*E(16), ("twoM") := 15 ),
                rec( ("e") := 560*E(48)^3+-1120*E(48)^11, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1900*E(48)^3+-3800*E(48)^11, ("twoM") := -19 ),
                rec( ("e") := -37235*E(16), ("twoM") := -15 ),
                rec( ("e") := 28016*E(48)^3+-56032*E(48)^11, ("twoM") := -11 ),
                rec( ("e") := 410040*E(16), ("twoM") := -7 ),
                rec( ("e") := -803998*E(16), ("twoM") := 1 ),
                rec( ("e") := 56032*E(16), ("twoM") := 9 ),
                rec( ("e") := 100900*E(48)^3+-201800*E(48)^11, ("twoM") := 13 ),
                rec( ("e") := -18055*E(16), ("twoM") := 17 ),
                rec( ("e") := 256*E(48)^3+-512*E(48)^11, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 256*E(48)^3+-512*E(48)^11, ("twoM") := -21 ),
                rec( ("e") := -18055*E(16), ("twoM") := -17 ),
                rec( ("e") := 100900*E(48)^3+-201800*E(48)^11, ("twoM") := -13 ),
                rec( ("e") := 56032*E(16), ("twoM") := -9 ),
                rec( ("e") := -803998*E(16), ("twoM") := -1 ),
                rec( ("e") := 410040*E(16), ("twoM") := 7 ),
                rec( ("e") := 28016*E(48)^3+-56032*E(48)^11, ("twoM") := 11 ),
                rec( ("e") := -37235*E(16), ("twoM") := 15 ),
                rec( ("e") := 1900*E(48)^3+-3800*E(48)^11, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -194*E(16)^5, ("twoM") := -19 ),
                rec( ("e") := 2146*E(48)^7+-1073*E(48)^15, ("twoM") := -15 ),
                rec( ("e") := -1657*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := -4184*E(48)^7+2092*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := -38948*E(48)^7+19474*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -29318*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := -17336*E(48)^7+8668*E(48)^15, ("twoM") := 9 ),
                rec( ("e") := 2042*E(16)^5, ("twoM") := 13 ),
                rec( ("e") := -46*E(48)^7+23*E(48)^15, ("twoM") := 17 ),
                rec( ("e") := -57*E(16)^5, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -57*E(16)^5, ("twoM") := -21 ),
                rec( ("e") := -46*E(48)^7+23*E(48)^15, ("twoM") := -17 ),
                rec( ("e") := 2042*E(16)^5, ("twoM") := -13 ),
                rec( ("e") := -17336*E(48)^7+8668*E(48)^15, ("twoM") := -9 ),
                rec( ("e") := -29318*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := -38948*E(48)^7+19474*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := -4184*E(48)^7+2092*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := -1657*E(16)^5, ("twoM") := 11 ),
                rec( ("e") := 2146*E(48)^7+-1073*E(48)^15, ("twoM") := 15 ),
                rec( ("e") := -194*E(16)^5, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := -3*E(16)^5, ("twoM") := -19 ),
                rec( ("e") := 52*E(48)^7+-26*E(48)^15, ("twoM") := -15 ),
                rec( ("e") := -99*E(16)^5, ("twoM") := -11 ),
                rec( ("e") := 432*E(48)^7+-216*E(48)^15, ("twoM") := -7 ),
                rec( ("e") := 730*E(16)^5, ("twoM") := -3 ),
                rec( ("e") := 504*E(48)^7+-252*E(48)^15, ("twoM") := 1 ),
                rec( ("e") := -126*E(16)^5, ("twoM") := 5 ),
                rec( ("e") := 48*E(48)^7+-24*E(48)^15, ("twoM") := 9 ),
                rec( ("e") := 9*E(16)^5, ("twoM") := 13 ),
                rec( ("e") := -12*E(48)^7+6*E(48)^15, ("twoM") := 17 ),
                rec( ("e") := E(16)^5, ("twoM") := 21 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := E(16)^5, ("twoM") := -21 ),
                rec( ("e") := -12*E(48)^7+6*E(48)^15, ("twoM") := -17 ),
                rec( ("e") := 9*E(16)^5, ("twoM") := -13 ),
                rec( ("e") := 48*E(48)^7+-24*E(48)^15, ("twoM") := -9 ),
                rec( ("e") := -126*E(16)^5, ("twoM") := -5 ),
                rec( ("e") := 504*E(48)^7+-252*E(48)^15, ("twoM") := -1 ),
                rec( ("e") := 730*E(16)^5, ("twoM") := 3 ),
                rec( ("e") := 432*E(48)^7+-216*E(48)^15, ("twoM") := 7 ),
                rec( ("e") := -99*E(16)^5, ("twoM") := 11 ),
                rec( ("e") := 52*E(48)^7+-26*E(48)^15, ("twoM") := 15 ),
                rec( ("e") := -3*E(16)^5, ("twoM") := 19 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 52*E(48)^5+52*E(48)^13, ("twoM") := -21 ),
                rec( ("e") := 2485*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := -54264*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 58786*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := 77520*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := 27132*E(48)^5+27132*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := -4655*E(16)^7, ("twoM") := 15 ),
                rec( ("e") := -560*E(48)^5+-560*E(48)^13, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 560*E(48)^5+560*E(48)^13, ("twoM") := -19 ),
                rec( ("e") := 4655*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -27132*E(48)^5+-27132*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := -77520*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -58786*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 54264*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := -2485*E(16)^7, ("twoM") := 17 ),
                rec( ("e") := -52*E(48)^5+-52*E(48)^13, ("twoM") := 21 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 256*E(48)^5+256*E(48)^13, ("twoM") := -21 ),
                rec( ("e") := 18055*E(16)^7, ("twoM") := -17 ),
                rec( ("e") := 100900*E(48)^5+100900*E(48)^13, ("twoM") := -13 ),
                rec( ("e") := -56032*E(16)^7, ("twoM") := -9 ),
                rec( ("e") := 803998*E(16)^7, ("twoM") := -1 ),
                rec( ("e") := -410040*E(16)^7, ("twoM") := 7 ),
                rec( ("e") := 28016*E(48)^5+28016*E(48)^13, ("twoM") := 11 ),
                rec( ("e") := 37235*E(16)^7, ("twoM") := 15 ),
                rec( ("e") := 1900*E(48)^5+1900*E(48)^13, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1900*E(48)^5+-1900*E(48)^13, ("twoM") := -19 ),
                rec( ("e") := -37235*E(16)^7, ("twoM") := -15 ),
                rec( ("e") := -28016*E(48)^5+-28016*E(48)^13, ("twoM") := -11 ),
                rec( ("e") := 410040*E(16)^7, ("twoM") := -7 ),
                rec( ("e") := -803998*E(16)^7, ("twoM") := 1 ),
                rec( ("e") := 56032*E(16)^7, ("twoM") := 9 ),
                rec( ("e") := -100900*E(48)^5+-100900*E(48)^13, ("twoM") := 13 ),
                rec( ("e") := -18055*E(16)^7, ("twoM") := 17 ),
                rec( ("e") := -256*E(48)^5+-256*E(48)^13, ("twoM") := 21 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 57*E(16)^3, ("twoM") := -21 ),
                rec( ("e") := -46*E(48)+23*E(48)^9, ("twoM") := -17 ),
                rec( ("e") := -2042*E(16)^3, ("twoM") := -13 ),
                rec( ("e") := -17336*E(48)+8668*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := 29318*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := -38948*E(48)+19474*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := -4184*E(48)+2092*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := 1657*E(16)^3, ("twoM") := 11 ),
                rec( ("e") := 2146*E(48)+-1073*E(48)^9, ("twoM") := 15 ),
                rec( ("e") := 194*E(16)^3, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -194*E(16)^3, ("twoM") := -19 ),
                rec( ("e") := -2146*E(48)+1073*E(48)^9, ("twoM") := -15 ),
                rec( ("e") := -1657*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := 4184*E(48)+-2092*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := 38948*E(48)+-19474*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := -29318*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := 17336*E(48)+-8668*E(48)^9, ("twoM") := 9 ),
                rec( ("e") := 2042*E(16)^3, ("twoM") := 13 ),
                rec( ("e") := 46*E(48)+-23*E(48)^9, ("twoM") := 17 ),
                rec( ("e") := -57*E(16)^3, ("twoM") := 21 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "2G3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "G3h", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(16)^3, ("twoM") := -21 ),
                rec( ("e") := 12*E(48)+-6*E(48)^9, ("twoM") := -17 ),
                rec( ("e") := 9*E(16)^3, ("twoM") := -13 ),
                rec( ("e") := -48*E(48)+24*E(48)^9, ("twoM") := -9 ),
                rec( ("e") := -126*E(16)^3, ("twoM") := -5 ),
                rec( ("e") := -504*E(48)+252*E(48)^9, ("twoM") := -1 ),
                rec( ("e") := 730*E(16)^3, ("twoM") := 3 ),
                rec( ("e") := -432*E(48)+216*E(48)^9, ("twoM") := 7 ),
                rec( ("e") := -99*E(16)^3, ("twoM") := 11 ),
                rec( ("e") := -52*E(48)+26*E(48)^9, ("twoM") := 15 ),
                rec( ("e") := -3*E(16)^3, ("twoM") := 19 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 3*E(16)^3, ("twoM") := -19 ),
                rec( ("e") := 52*E(48)+-26*E(48)^9, ("twoM") := -15 ),
                rec( ("e") := 99*E(16)^3, ("twoM") := -11 ),
                rec( ("e") := 432*E(48)+-216*E(48)^9, ("twoM") := -7 ),
                rec( ("e") := -730*E(16)^3, ("twoM") := -3 ),
                rec( ("e") := 504*E(48)+-252*E(48)^9, ("twoM") := 1 ),
                rec( ("e") := 126*E(16)^3, ("twoM") := 5 ),
                rec( ("e") := 48*E(48)+-24*E(48)^9, ("twoM") := 9 ),
                rec( ("e") := -9*E(16)^3, ("twoM") := 13 ),
                rec( ("e") := -12*E(48)+6*E(48)^9, ("twoM") := 17 ),
                rec( ("e") := -1*E(16)^3, ("twoM") := 21 )
              ],
              ("mu") := 2
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2O#/subduction_basis",
    ("full_set") := "double/2O#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1G3h") := 0, ("2G3h") := 0, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 0 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 1 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 3 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1G3h") := 0, ("2G3h") := 0, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 0 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 1 ),
      rec( ("1G3h") := 1, ("2G3h") := 1, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 1 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 2 ),
      rec( ("1G3h") := 2, ("2G3h") := 2, ("E1h") := 3 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/O-T#/subgroup_lattice",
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
        ("class_size") := 12,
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
        ("class_size") := 4,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n12",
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
        ("normalizer") := "n13",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 6,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 4,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 4,
        ("covers") := [ "n02", "n03" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 4,
        ("covers") := [ "n02", "n03" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 3,
        ("covers") := [ "n04" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n13",
        ("order") := 8,
        ("record") := "magnetic-double/2C4-C2#",
        ("symbol") := "2C_4(C_2)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 3,
        ("covers") := [ "n04", "n05" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n13",
        ("order") := 8,
        ("record") := "magnetic-double/2D2-C2#",
        ("symbol") := "2D_2(C_2)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 4,
        ("covers") := [ "n05", "n06", "n07", "n08" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := false,
        ("normalizer") := "n12",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 3,
        ("covers") := [ "n09", "n10", "n11" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n13",
        ("order") := 16,
        ("record") := "magnetic-double/2D4-D2#",
        ("symbol") := "2D_4(D_2)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n10" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 24,
        ("record") := "double/2T#",
        ("symbol") := "2T"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n12", "n13", "n14" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 48,
        ("record") := "magnetic-double/2O-T#",
        ("symbol") := "2O(T)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "2E", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1G3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ],
      ("corepresentation") := "2G3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    )
  ],
  ("unitary_irreps") := "double/2T#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/O-T#/corepresentations",
  ("vector_products") := "magnetic/O-T#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 2, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 4, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 2, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 4, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1G3h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 2, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 4, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "2G3h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 4, ("2,1") := 2, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 4, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 14, ("1,3") := 18, ("2,1") := 10, ("2,2") := 28, ("3,1") := 18 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 14, ("1,3") := 22, ("2,1") := 14, ("2,2") := 28, ("3,1") := 22 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 14, ("1,3") := 22, ("2,1") := 14, ("2,2") := 28, ("3,1") := 22 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 10, ("1,3") := 18, ("2,1") := 14, ("2,2") := 28, ("3,1") := 18 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 2, 1, 2, 1, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 2, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 2, 1, 2, 1, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 2, 1, 1 ] )
      )
    )
  ]
);
