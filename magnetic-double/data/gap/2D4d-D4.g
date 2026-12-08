# 2D4d-D4 (2D_4d(D_4)): data/json/2D4d-D4.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
    rec(
      ("ambivalent") := false,
      ("class") := "S8",
      ("element_order") := 16,
      ("inverse_class") := "bS8",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS8",
      ("element_order") := 16,
      ("inverse_class") := "S8",
      ("power_map") := "C4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "S83",
      ("element_order") := 16,
      ("inverse_class") := "bS83",
      ("power_map") := "bC4"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS83",
      ("element_order") := 16,
      ("inverse_class") := "S83",
      ("power_map") := "bC4"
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
    ("corepresentations") := [ "A1", "A2", "B1", "E1", "E1h", "E3h" ],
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
            ("pointer") := "double/2D4#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "double/2D4#/clebsch_gordan/products/1/couplings/0",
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
            ("pointer") := "double/2D4#/clebsch_gordan/products/2/couplings/0",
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
            ("pointer") := "double/2D4#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E3h",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8)^3, ("i") := 2, ("k") := 1 )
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
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3h",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4#/clebsch_gordan/products/8/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(4), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1+E(4), ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+-1*E(8)+E(8)^3,
            ("c") := "E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 1 ) ] )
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
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "double/2D4#/clebsch_gordan/products/10/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "E3h",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2D4#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2+E(8)+-1*E(8)^3,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1+E(8), ("i") := 1, ("k") := 2 ) ] )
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
            ("N") := 4+2*E(8)+-2*E(8)^3,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+-1*E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1+E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 4+-2*E(8)+2*E(8)^3,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1+E(8)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1+E(8)^3, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1+E(4), ("i") := 2, ("k") := 2 ) ] ),
              rec(
                ("mu") := 2,
                ("terms") := [ rec( ("e") := -1+-1*E(4), ("i") := 1, ("k") := 1 ) ]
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
      [ 2, -2, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3, 0, 0 ],
      [ 2, -2, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3, 0, 0 ]
    ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C4" ], [ "bC4" ], [ "C2" ], [ "C2p", "C2pp" ] ],
    ("rows") := [ [ "E1h" ], [ "E3h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8)^3 ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 0, -1*E(8) ], [ 1, 0 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E3h"
    )
  ],
  ("frame") := "magnetic/D4d-D4#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "E1", "E1h", "E3h" ],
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
        ("a") := "B1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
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
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3h",
        ("b") := "E3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D4d#",
    ("H") := "double/2D4#",
    ("abstract_type") := "QD_32",
    ("centralizer") := rec( ("normalizer_index") := 16, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D4d-D4#",
    ("gap_smallgroup_id") := [ 32, 19 ],
    ("hermann_mauguin") := "^d-8'2m'",
    ("magnetic_type") := "III",
    ("node") := "n08",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_8h1'" ),
    ("symbol") := "2D_4d(D_4)",
    ("symmetry_number") := "rotation/D4d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := E(4), ("generator") := 2 ) ], ("degree") := 8 ),
        rec(
          ("components") := [ rec( ("e") := E(4), ("generator") := 3 ) ],
          ("degree") := 10
        )
      ],
      ("real_form") := "split",
      ("relation") := rec(
        ("degree") := 20,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := -1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := 1 ),
          rec( ("exponents") := [ 5, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2D4#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := E(4), ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 8 )
          ],
          ("irrep") := "A2",
          ("module") := "double/2D4#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B1",
          ("module") := "double/2D4#/invariants/binary/semi_invariants/1",
          ("partner") := "B2"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "B2",
          ("module") := "double/2D4#/invariants/binary/semi_invariants/2",
          ("partner") := "B1"
        )
      ]
    ),
    ("molien") := rec( ("irreps") := "double/2D4#/invariants/molien/irreps", ("levels") := [] ),
    ("two_vectors") := "magnetic/D4d-D4#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D4d-D4#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D4d-D4.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 2, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 1, 1, 2, 0, 0, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 2, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 1, 1, 2, 0, 0, 2, 1 ] )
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
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 2,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 2, 2, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 2, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 1, 1, 1, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 1, 1, 1, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1", ("multiplicity") := 1 )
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
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 1, 2, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 2, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 1, 1, 2, 0, 0, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 2, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 0, 1, 1, 1, 2, 0, 0, 2, 1 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := false,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1", ("multiplicity") := 2 ),
            rec( ("irrep") := "E2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E3", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 2, 4, 6, 8, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 4, 6, 8 ] ),
          ("magnetic") := rec( ("count") := [ 2, 4, 6, 8, 10 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 2, 4, 6, 8 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 0, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "E3h",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 1 ),
        rec( ("irrep") := "E3", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13, 10, 11, 14, 15 ] ),
  ("representative") := 16,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC4", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 6, 7 ], ("sign") := 1 ),
    rec(
      ("class") := "C2p",
      ("elements") := [ 8, 9, 10, 11, 12, 13, 14, 15 ],
      ("sign") := 1
    ),
    rec( ("class") := "S8", ("elements") := [ 16, 18 ], ("sign") := -1 ),
    rec( ("class") := "bS8", ("elements") := [ 17, 19 ], ("sign") := -1 ),
    rec( ("class") := "S83", ("elements") := [ 20, 22 ], ("sign") := -1 ),
    rec( ("class") := "bS83", ("elements") := [ 21, 23 ], ("sign") := -1 ),
    rec(
      ("class") := "sd",
      ("elements") := [ 24, 25, 26, 27, 28, 29, 30, 31 ],
      ("sign") := -1
    )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D4d#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "s", ("twoMs") := 1 ) ],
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
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^11, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^11, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^3, ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^11, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^3, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^9, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^9, ("function") := "p_y", ("twoMs") := 1 )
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
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "d_z2", ("twoMs") := 1 ) ],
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
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^9, ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(32)^9, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^9, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(32), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^9, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(32), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E2"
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
                      rec( ("e") := E(32)^3, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^11, ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "d_zx", ("twoMs") := -1 )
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
                      rec( ("e") := -1*E(32)^9, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := E(32), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^9, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(32), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E3"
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
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := -1*E(32)^11, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(32)^11, ("function") := "f_z3", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "B2"
          ),
          rec(
            ("copies") := [
              rec(
                ("corepresentation") := "E1h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^11, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^3, ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^11, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(32)^3, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^9, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(32)^9, ("function") := "f_yz2", ("twoMs") := 1 )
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
                      rec( ("e") := -1*E(32)^9, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(32), ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(32)^9, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(32), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := E(32), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -2*E(32)^9, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2*E(32)^9, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E2"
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
                      rec( ("e") := E(32)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(32)^11, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^3, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(32)^11, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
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
                      rec( ("e") := -1*E(32)^9, ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ),
                      rec( ("e") := E(32), ("function") := "f_y(3x2-y2)", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(32)^9, ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ),
                      rec( ("e") := E(32), ("function") := "f_y(3x2-y2)", ("twoMs") := 1 )
                    ],
                    ("mu") := 2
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^11, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(32)^11, ("i") := 2 ) ] )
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "E3h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(32)^9, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(32)^9, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E5h",
      ("terms") := [ rec( ("corepresentation") := "E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(32)^3, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(32)^3, ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "E7h",
      ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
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
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^11, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 15 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -15 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := -17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32)^11, ("twoM") := 17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E7h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := -9 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^3, ("twoM") := 9 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -3 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 3 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := 13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := -13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E3h", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(32), ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(32), ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 1 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 2 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := -11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := 11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E5h", ("kappa") := 3 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(32)^9, ("twoM") := 21 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(32)^9, ("twoM") := -21 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D4d#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("E1h") := 1, ("E3h") := 0 ),
      rec( ("E1h") := 1, ("E3h") := 1 ),
      rec( ("E1h") := 1, ("E3h") := 2 ),
      rec( ("E1h") := 2, ("E3h") := 2 ),
      rec( ("E1h") := 3, ("E3h") := 2 ),
      rec( ("E1h") := 3, ("E3h") := 3 ),
      rec( ("E1h") := 3, ("E3h") := 4 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("E1h") := 1, ("E3h") := 0 ),
      rec( ("E1h") := 1, ("E3h") := 1 ),
      rec( ("E1h") := 1, ("E3h") := 2 ),
      rec( ("E1h") := 2, ("E3h") := 2 ),
      rec( ("E1h") := 3, ("E3h") := 2 ),
      rec( ("E1h") := 3, ("E3h") := 3 ),
      rec( ("E1h") := 3, ("E3h") := 4 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D4d-D4#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 1,
        ("record") := "double/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n12",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 2,
        ("record") := "double/2C1#",
        ("symbol") := "2C_1"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 8,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n05",
        ("order") := 2,
        ("record") := "magnetic-double/C1v-C1#",
        ("symbol") := "C_1v(C_1)"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n03",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n04",
        ("class_size") := 4,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n07",
        ("order") := 4,
        ("record") := "double/2C2#",
        ("symbol") := "2C_2"
      ),
      rec(
        ("centralizer") := "n05",
        ("class_size") := 4,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n05",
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
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n03" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 8,
        ("record") := "double/2C4#",
        ("symbol") := "2C_4"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n09",
        ("order") := 8,
        ("record") := "double/2D2#",
        ("symbol") := "2D_2"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 2,
        ("covers") := [ "n03", "n05" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 8,
        ("record") := "magnetic-double/2C2v-C2#",
        ("symbol") := "2C_2v(C_2)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n07" ],
        ("id") := "n09",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 16,
        ("record") := "double/2D4#",
        ("symbol") := "2D_4"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n06" ],
        ("id") := "n10",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 16,
        ("record") := "magnetic-double/2S8-C4#",
        ("symbol") := "2S_8(C_4)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 16,
        ("record") := "magnetic-double/2C4v-C4#",
        ("symbol") := "2C_4v(C_4)"
      ),
      rec(
        ("centralizer") := "n01",
        ("class_size") := 1,
        ("covers") := [ "n09", "n10", "n11" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := true,
        ("normalizer") := "n12",
        ("order") := 32,
        ("record") := "magnetic-double/2D4d-D4#",
        ("symbol") := "2D_4d(D_4)"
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
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2D4#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D4d-D4#/corepresentations",
  ("vector_products") := "magnetic/D4d-D4#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 2, ("1,3") := 8, ("2,1") := 7, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 8, ("2,1") := 2, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 13, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 13, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 5, ("1,3") := 5, ("2,1") := 4, ("2,2") := 13, ("3,1") := 5 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 5, ("2,1") := 5, ("2,2") := 13, ("3,1") := 5 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3h",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 1, 0, 1, 1, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 1, 1, 1, 1, 2, 0, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 1, 0, 1, 1, 0, 1, 1, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 7, ("1,3") := 7, ("2,1") := 7, ("2,2") := 9, ("3,1") := 7 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 2, ("1,3") := 8, ("2,1") := 7, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 7, ("1,3") := 8, ("2,1") := 2, ("2,2") := 9, ("3,1") := 8 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 4, 8 ], ("numerator") := [ 1, 1, 0, 2, 0, 1, 2, 0, 1 ] ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 0, 0, 1, 2, 2, 1, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 20,
            ("1,3") := 32,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 20,
            ("1,3") := 32,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 16, ("1,3") := 28, ("2,1") := 20, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 20, ("1,3") := 28, ("2,1") := 16, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] )
      )
    )
  ]
);
