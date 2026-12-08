# 2C10-C5 (2C_10(C_5)): data/json/2C10-C5.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "C10",
      ("element_order") := 10,
      ("inverse_class") := "bC109",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC10",
      ("element_order") := 10,
      ("inverse_class") := "C109",
      ("power_map") := "bC5"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C103",
      ("element_order") := 10,
      ("inverse_class") := "bC107",
      ("power_map") := "C53"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC103",
      ("element_order") := 10,
      ("inverse_class") := "C107",
      ("power_map") := "C53"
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
      ("class") := "bC2",
      ("element_order") := 2,
      ("inverse_class") := "bC2",
      ("power_map") := "E"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C107",
      ("element_order") := 10,
      ("inverse_class") := "bC103",
      ("power_map") := "C52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC107",
      ("element_order") := 10,
      ("inverse_class") := "C103",
      ("power_map") := "C52"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "C109",
      ("element_order") := 10,
      ("inverse_class") := "bC10",
      ("power_map") := "bC54"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bC109",
      ("element_order") := 10,
      ("inverse_class") := "C10",
      ("power_map") := "bC54"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E1", "1E2", "A5h", "1E1h", "1E3h" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A5h",
        ("couplings") := [
          rec(
            ("c") := "A5h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("c") := "1E1h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2C5#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "A5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^2, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A5h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 1, ("k") := 2 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "A5h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^3, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A5h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A5h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^2, ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("i") := 1, ("k") := 1 ) ]
              )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "A5h",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^2, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5), ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("couplings") := [
          rec(
            ("N") := 4+2*E(5)^2+2*E(5)^3,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(5)^2, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(5)^2, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 4+-2*E(5)^2+-2*E(5)^3,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(5)^2, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(5)^2, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^2, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C5#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 2+-2*E(5)^2+-2*E(5)^3,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(5), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(5), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 6+2*E(5)^2+2*E(5)^3,
            ("c") := "A",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(5), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(5), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(5)^2, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, -1, -1, 1, 1, -1 ],
      [ 2, -2, -1*E(5)^2+-1*E(5)^3, E(5)^2+E(5)^3, -1+-1*E(5)^2+-1*E(5)^3, 1+E(5)^2+E(5)^3 ],
      [ 2, -2, 1+E(5)^2+E(5)^3, -1+-1*E(5)^2+-1*E(5)^3, E(5)^2+E(5)^3, -1*E(5)^2+-1*E(5)^3 ]
    ],
    ("classes") := [
      [ "E" ],
      [ "bE" ],
      [ "C5", "C54" ],
      [ "bC5", "bC54" ],
      [ "C52", "C53" ],
      [ "bC52", "bC53" ]
    ],
    ("rows") := [ [ "A5h" ], [ "1E1h", "2E1h" ], [ "1E3h", "2E3h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A5h"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1h", ("partner") := "2E1h" ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E3h", ("partner") := "2E3h" )
  ],
  ("frame") := "magnetic/C10-C5#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E1", "1E2", "A5h", "1E1h", "1E3h" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A5h",
        ("terms") := [ rec( ("corepresentation") := "A5h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "A5h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "A5h", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "A5h",
        ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "A5h", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "A5h",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "1E1h",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A5h",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E1h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1h",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2C10#",
    ("H") := "double/2C5#",
    ("abstract_type") := "Z_10 x Z_2",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "2C_infh1'" ),
    ("cover_of") := "magnetic/C10-C5#",
    ("gap_smallgroup_id") := [ 20, 5 ],
    ("hermann_mauguin") := "^d10'",
    ("magnetic_type") := "III",
    ("node") := "n04",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "2D_infh1'"
    ),
    ("symbol") := "2C_10(C_5)",
    ("symmetry_number") := "rotation/C10#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
        rec(
          ("components") := [ rec( ("e") := 1, ("generator") := 2 ), rec( ("e") := -1, ("generator") := 3 ) ],
          ("degree") := 10
        ),
        rec(
          ("components") := [
            rec( ("generator") := 2, ("q") := [ 1, 1 ] ),
            rec( ("generator") := 3, ("q") := [ 1, 1 ] )
          ],
          ("degree") := 10,
          ("factor") := E(4)
        )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 20,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 0, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 10, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C5#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "c",
          ("irrep") := "1E1",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/0",
          ("partner") := "2E1"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/1",
          ("partner") := "1E1"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E2",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/2",
          ("partner") := "2E2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E2",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/3",
          ("partner") := "1E2"
        ),
        rec(
          ("case") := "a",
          ("generators") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("generator") := 1 ),
                rec( ("e") := -1*E(4), ("generator") := 2 )
              ],
              ("degree") := 5
            ),
            rec(
              ("components") := [
                rec( ("e") := E(4), ("generator") := 1 ),
                rec( ("e") := -1, ("generator") := 2 )
              ],
              ("degree") := 5
            )
          ],
          ("irrep") := "A5h",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/4"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E1h",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/5",
          ("partner") := "2E1h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E1h",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/6",
          ("partner") := "1E1h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3h",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/7",
          ("partner") := "2E3h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3h",
          ("module") := "double/2C5#/invariants/binary/semi_invariants/8",
          ("partner") := "1E3h"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2C5#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C5#/invariants/molien/levels/1/hilbert_series",
          ("members") := [ "1E1h", "2E1h" ]
        ),
        rec(
          ("case") := "c",
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C5#/invariants/molien/levels/2/hilbert_series",
          ("members") := [ "1E3h", "2E3h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/C10-C5#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/C10-C5#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2C10-C5.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A5h",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 10 ], ("numerator") := [ 0, 0, 0, 0, 0, 2 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E1h", "2E1h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 3, 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 3, 3, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("blocks") := [ "1E3h", "2E3h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2", ("multiplicity") := 1 )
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
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 3, 3, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 3, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 1, 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 2, 0, 2, 0, 2, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 1 ),
            rec( ("irrep") := "B", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec( ("magnetic") := [ 0, 1, 2 ], ("magnetic-toroidal") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 1, 1, 3 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 3, 3, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 3, 3, 3, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 1, 2, 0, 0, 0, 2, 0, 0, 0, 2, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 2 ),
            rec( ("irrep") := "B", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E2", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E3", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E4", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 4, 8, 10, 14 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 4, 8, 10, 14 ] ),
          ("magnetic") := rec( ("count") := [ 2, 6, 8, 12, 14 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 6, 8, 12, 14 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 1, 10 ],
            ("numerator") := [ 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 2 ]
          )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E4", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E3h",
      ("terms") := [
        rec( ("irrep") := "A", ("multiplicity") := 1 ),
        rec( ("irrep") := "B", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 4, 5, 8, 9, 12, 13, 16, 17 ] ),
  ("representative") := 2,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C10", ("elements") := [ 2 ], ("sign") := -1 ),
    rec( ("class") := "bC10", ("elements") := [ 3 ], ("sign") := -1 ),
    rec( ("class") := "C5", ("elements") := [ 4 ], ("sign") := 1 ),
    rec( ("class") := "bC5", ("elements") := [ 5 ], ("sign") := 1 ),
    rec( ("class") := "C103", ("elements") := [ 6 ], ("sign") := -1 ),
    rec( ("class") := "bC103", ("elements") := [ 7 ], ("sign") := -1 ),
    rec( ("class") := "C52", ("elements") := [ 8 ], ("sign") := 1 ),
    rec( ("class") := "bC52", ("elements") := [ 9 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 10 ], ("sign") := -1 ),
    rec( ("class") := "bC2", ("elements") := [ 11 ], ("sign") := -1 ),
    rec( ("class") := "C53", ("elements") := [ 12 ], ("sign") := 1 ),
    rec( ("class") := "bC53", ("elements") := [ 13 ], ("sign") := 1 ),
    rec( ("class") := "C107", ("elements") := [ 14 ], ("sign") := -1 ),
    rec( ("class") := "bC107", ("elements") := [ 15 ], ("sign") := -1 ),
    rec( ("class") := "C54", ("elements") := [ 16 ], ("sign") := 1 ),
    rec( ("class") := "bC54", ("elements") := [ 17 ], ("sign") := 1 ),
    rec( ("class") := "C109", ("elements") := [ 18 ], ("sign") := -1 ),
    rec( ("class") := "bC109", ("elements") := [ 19 ], ("sign") := -1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2C10#/spin_orbitals",
    ("shells") := [
      rec(
        ("functions") := [ "s" ],
        ("l") := 0,
        ("levels") := [
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(20), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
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
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(20), ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(20), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := 1+E(5)+E(5)^2+E(5)^3, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(20)^3, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(5)^2, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1",
            ("partner") := "2E1"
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
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(20), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(20), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1+-1*E(5)+-1*E(5)^2+-1*E(5)^3, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(20)^3, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(5)^2, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1",
            ("partner") := "2E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(20)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(5)^2, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E2",
            ("partner") := "2E2"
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
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := 1, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(20), ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "1E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(20), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := 1+E(5)+E(5)^2+E(5)^3, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(20)^3, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(5)^2, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E1",
            ("partner") := "2E1"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(20)^3, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(5)^2, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E2",
            ("partner") := "2E2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "A5h",
                ("dim") := 1,
                ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(20)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(5)^2, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "1E3",
            ("partner") := "2E3"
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
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(20), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(20)^3, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3h",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "A5h",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := 1, ("i") := 1 ), rec( ("e") := E(4), ("i") := 2 ) ]
            )
          ]
        ),
        rec(
          ("N") := 2,
          ("copy") := 2,
          ("corepresentation") := "A5h",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := E(4), ("i") := 1 ), rec( ("e") := 1, ("i") := 2 ) ]
            )
          ]
        )
      ],
      ("irrep") := "1E5h",
      ("terms") := [ rec( ("corepresentation") := "A5h", ("multiplicity") := 2 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(20)^3, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E7h",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(20), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E9h",
      ("terms") := [ rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 79,
      ("blocks") := [
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1*E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1*E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1*E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1*E(4), ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := E(4), ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := -1*E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := -1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1*E(4), ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20)^3, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 5 ), rec( ("e") := E(4), ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 5 ), rec( ("e") := 1, ("twoM") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "A5h",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "1E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := E(4), ("twoM") := -15 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -21 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E9h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(20), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(20)^3, ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2C10#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E1h") := 1, ("1E3h") := 0, ("A5h") := 0 ),
      rec( ("1E1h") := 1, ("1E3h") := 1, ("A5h") := 0 ),
      rec( ("1E1h") := 1, ("1E3h") := 1, ("A5h") := 2 ),
      rec( ("1E1h") := 1, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 2, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 3, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 3, ("1E3h") := 3, ("A5h") := 2 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E1h") := 1, ("1E3h") := 0, ("A5h") := 0 ),
      rec( ("1E1h") := 1, ("1E3h") := 1, ("A5h") := 0 ),
      rec( ("1E1h") := 1, ("1E3h") := 1, ("A5h") := 2 ),
      rec( ("1E1h") := 1, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 2, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 3, ("1E3h") := 2, ("A5h") := 2 ),
      rec( ("1E1h") := 3, ("1E3h") := 3, ("A5h") := 2 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/C10-C5#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 5,
        ("record") := "double/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n01", "n05" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 10,
        ("record") := "double/2C5#",
        ("symbol") := "2C_5"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n02", "n05" ],
        ("id") := "n07",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 10,
        ("record") := "magnetic-double/C10-C5#",
        ("symbol") := "C_10(C_5)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n03", "n05" ],
        ("id") := "n08",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 10,
        ("record") := "magnetic-double/C10-C5#",
        ("symbol") := "C_10(C_5)"
      ),
      rec(
        ("centralizer") := "n09",
        ("class_size") := 1,
        ("covers") := [ "n04", "n06", "n07", "n08" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n09",
        ("order") := 20,
        ("record") := "magnetic-double/2C10-C5#",
        ("symbol") := "2C_10(C_5)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A5h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A5h", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C5#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/C10-C5#/corepresentations",
  ("vector_products") := "magnetic/C10-C5#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 4, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A5h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 10, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 8, ("2,1") := 12, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 8, ("2,1") := 12, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 10, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 3, 0, 0, 2, 1, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 3, 0, 0, 2, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 6, ("1,3") := 10, ("2,1") := 8, ("2,2") := 18, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 6, ("1,3") := 14, ("2,1") := 6, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 6, ("1,3") := 14, ("2,1") := 6, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 10, ("2,1") := 6, ("2,2") := 18, ("3,1") := 10 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1, 0, 2, 0, 0, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 2, 0, 0, 2, 0, 0, 2, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 1, 0, 2, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 12, ("1,3") := 16, ("2,1") := 4, ("2,2") := 10, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 8, ("2,1") := 12, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 12, ("1,3") := 8, ("2,1") := 12, ("2,2") := 10, ("3,1") := 8 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 4, ("1,3") := 16, ("2,1") := 12, ("2,2") := 10, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 3, 0, 0, 2, 1, 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 1, 0, 0, 0, 2, 2, 2, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 5 ], ("numerator") := [ 1, 3, 0, 0, 2, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 32,
            ("1,3") := 50,
            ("2,1") := 26,
            ("2,2") := 56,
            ("3,1") := 50
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 32,
            ("1,3") := 46,
            ("2,1") := 32,
            ("2,2") := 56,
            ("3,1") := 46
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 32,
            ("1,3") := 46,
            ("2,1") := 32,
            ("2,2") := 56,
            ("3,1") := 46
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 26,
            ("1,3") := 50,
            ("2,1") := 32,
            ("2,2") := 56,
            ("3,1") := 50
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 2, 4, 2, 4, 2, 2 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 1, 2, 10 ],
          ("numerator") := [ 2, 2, 4, 2, 4, 4, 4, 2, 4, 2, 2 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 5 ], ("numerator") := [ 2, 4, 2, 4, 2, 2 ] )
      )
    )
  ]
);
