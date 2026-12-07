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
  ("splitting") := [
    rec(
      ("irrep") := "E1h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("irrep") := "E5h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("irrep") := "G3h",
      ("terms") := [
        rec( ("corepresentation") := "1G3h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "2G3h", ("multiplicity") := 1 )
      ]
    )
  ],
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
