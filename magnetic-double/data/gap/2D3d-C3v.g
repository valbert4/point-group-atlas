# 2D3d-C3v (2D_3d(C_3v)): data/json/2D3d-C3v.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 42.2).
o3md := rec(
  ("antiunitary_classes") := [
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
      ("inverse_class") := "bS6",
      ("power_map") := "C3"
    ),
    rec(
      ("ambivalent") := false,
      ("class") := "bS6",
      ("element_order") := 12,
      ("inverse_class") := "S6",
      ("power_map") := "C3"
    )
  ],
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "E1", "E1h", "1E3h" ],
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
            ("pointer") := "double/2C3v#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3v#/clebsch_gordan/products/1/couplings/0",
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
            ("phase") := "1",
            ("pointer") := "double/2C3v#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(3), ("i") := 2, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3h",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3v#/clebsch_gordan/products/6/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1h",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 1, ("k") := 2 )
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
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 )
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
            ("N") := 2,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := -1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(3), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "double/2C3v#/clebsch_gordan/products/9/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "E1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1*E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "E1",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 2 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "A1",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-antisymmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2",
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
            ("separation") := "exchange-symmetric, row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "A2",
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
            ("separation") := "exchange-symmetric, row order"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 2, -2, 1, -1, 0 ], [ 2, -2, -2, 2, 0 ] ],
    ("classes") := [ [ "E" ], [ "bE" ], [ "C3" ], [ "bC3" ], [ "sv", "bsv" ] ],
    ("rows") := [ [ "E1h" ], [ "1E3h", "2E3h" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1, 0 ], [ 0, E(3) ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "E1h"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E3h", ("partner") := "2E3h" )
  ],
  ("frame") := "magnetic/D3d-C3v#/frame",
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "E1", "E1h", "1E3h" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1h",
        ("terms") := [
          rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "E1h", ("multiplicity") := 2 ) ]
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
        ("b") := "1E3h",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "1E3h",
        ("b") := "1E3h",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "double/2D3d#",
    ("H") := "double/2C3v#",
    ("abstract_type") := "Z_4 x S_3",
    ("centralizer") := rec( ("normalizer_index") := 12, ("symbol") := "2C_i1'" ),
    ("cover_of") := "magnetic/D3d-C3v#",
    ("gap_smallgroup_id") := [ 24, 5 ],
    ("hermann_mauguin") := "^d-3'm",
    ("magnetic_type") := "III",
    ("node") := "n14",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "2D_6h1'" ),
    ("symbol") := "2D_3d(C_3v)",
    ("symmetry_number") := "rotation/D3d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("binary") := rec(
      ("generators") := [
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 4 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 6 ),
        rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 8 )
      ],
      ("real_form") := "non-split",
      ("relation") := rec(
        ("degree") := 16,
        ("terms") := [
          rec( ("exponents") := [ 0, 0, 2 ], ("value") := 1 ),
          rec( ("exponents") := [ 1, 2, 0 ], ("value") := -1 ),
          rec( ("exponents") := [ 4, 0, 0 ], ("value") := 4 )
        ]
      ),
      ("ring") := "double/2C3v#/invariants/binary",
      ("semi_invariants") := [
        rec(
          ("case") := "a",
          ("generators") := [
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
            rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 6 )
          ],
          ("irrep") := "A2",
          ("module") := "double/2C3v#/invariants/binary/semi_invariants/0"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "1E3h",
          ("module") := "double/2C3v#/invariants/binary/semi_invariants/1",
          ("partner") := "2E3h"
        ),
        rec(
          ("case") := "c",
          ("irrep") := "2E3h",
          ("module") := "double/2C3v#/invariants/binary/semi_invariants/2",
          ("partner") := "1E3h"
        )
      ]
    ),
    ("molien") := rec(
      ("irreps") := "double/2C3v#/invariants/molien/irreps",
      ("levels") := [
        rec(
          ("case") := "c",
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("hilbert_series") := "double/2C3v#/invariants/molien/levels/0/hilbert_series",
          ("members") := [ "1E3h", "2E3h" ]
        )
      ]
    ),
    ("two_vectors") := "magnetic/D3d-C3v#/invariants/two_vectors",
    ("vector_pairs") := "magnetic/D3d-C3v#/invariants/vector_pairs"
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/2D3d-C3v.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 3, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 3, 1, 5 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 4, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 2, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 0, 2, 1, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 2, 1, 2, 0, 2 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E3h", "2E3h" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E3h",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 2 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 2,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 1,
          ("operator_span") := 2,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 4, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 0, 2, 1, 5 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 5, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 1, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 0, 3, 1, 0, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 0, 0, 1, 3, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 3, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 0, 1, 3, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "D(1/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 3, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 3, 1, 5 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 4, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 2, 2, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 1, 0, 2, 1, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 2, 0, 2, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 1, 2, 1, 2, 0, 2 ] )
        )
      ),
      rec(
        ("dimension") := 4,
        ("kramers") := true,
        ("level") := "D(3/2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1g", ("multiplicity") := 2 ),
            rec( ("irrep") := "A1u", ("multiplicity") := 3 ),
            rec( ("irrep") := "A2u", ("multiplicity") := 1 ),
            rec( ("irrep") := "E1u", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 4, 6, 11, 10 ] ),
          ("electric-toroidal") := rec( ("count") := [ 3, 2, 9, 6, 16 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 4, 13, 8 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 4, 7, 8, 14 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 4, 4, 7, 4, 6, 2, 3 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 3, 2, 6, 4, 7, 4, 4, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 6, 4, 7, 4, 6, 4, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 4, 6, 4, 7, 4, 6 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "E1h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 1 ),
        rec( ("irrep") := "E1u", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "1E3h",
      ("terms") := [
        rec( ("irrep") := "A1g", ("multiplicity") := 1 ),
        rec( ("irrep") := "A1u", ("multiplicity") := 2 ),
        rec( ("irrep") := "A2u", ("multiplicity") := 1 )
      ]
    )
  ],
  ("monomorphism") := rec( ("map") := [ 0, 1, 2, 3, 4, 5, 19, 18, 21, 20, 23, 22 ] ),
  ("representative") := 6,
  ("schema") := "point-group-atlas/magnetic-double/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "bE", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 2, 4 ], ("sign") := 1 ),
    rec( ("class") := "bC3", ("elements") := [ 3, 5 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 6, 8, 10 ], ("sign") := -1 ),
    rec( ("class") := "bC2", ("elements") := [ 7, 9, 11 ], ("sign") := -1 ),
    rec( ("class") := "i", ("elements") := [ 12 ], ("sign") := -1 ),
    rec( ("class") := "bi", ("elements") := [ 13 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 14, 16 ], ("sign") := -1 ),
    rec( ("class") := "bS6", ("elements") := [ 15, 17 ], ("sign") := -1 ),
    rec( ("class") := "sd", ("elements") := [ 18, 20, 22 ], ("sign") := 1 ),
    rec( ("class") := "bsd", ("elements") := [ 19, 21, 23 ], ("sign") := 1 )
  ],
  ("spin_orbitals") := rec(
    ("form") := "LS",
    ("from") := "double/2D3d#/spin_orbitals",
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
                    ("components") := [ rec( ("e") := E(8), ("function") := "s", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "s", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1g"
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
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "p_z", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^7, ("function") := "p_z", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A2u"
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
                      rec( ("e") := -1*E(8)^3, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "p_y", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^7, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(24), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "p_x", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "p_x", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "p_y", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "p_y", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1u"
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
                ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [ rec( ("e") := E(8), ("function") := "d_z2", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := E(24), ("function") := "d_z2", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1g"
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
                      rec( ("e") := -1*E(8)^3, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8), ("function") := "d_xy", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(24)^7, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(24), ("function") := "d_xy", ("twoMs") := -1 )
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
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(8)^3, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(8), ("function") := "d_zx", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(24)^7, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(24), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(4), ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(4), ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "d_x2-y2", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_x2-y2", ("twoMs") := -1 ),
                      rec( ("e") := -2, ("function") := "d_xy", ("twoMs") := 1 ),
                      rec( ("e") := -2, ("function") := "d_xy", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(4), ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "d_yz", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "d_yz", ("twoMs") := -1 ),
                      rec( ("e") := -1, ("function") := "d_zx", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "d_zx", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1g"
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
                    ("components") := [ rec( ("e") := E(8), ("function") := "f_x(x2-3y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24), ("function") := "f_x(x2-3y2)", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A1u"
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
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_z3", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^7, ("function") := "f_z3", ("twoMs") := 1 ) ],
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
                    ("components") := [ rec( ("e") := -1*E(8)^3, ("function") := "f_y(3x2-y2)", ("twoMs") := -1 ) ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [ rec( ("e") := -1*E(24)^7, ("function") := "f_y(3x2-y2)", ("twoMs") := 1 ) ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "A2u"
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
                      rec( ("e") := -1*E(8)^3, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(8), ("function") := "f_yz2", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24)^7, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := -1*E(24), ("function") := "f_yz2", ("twoMs") := -1 )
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
                      rec( ("e") := E(8), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(8)^3, ("function") := "f_xyz", ("twoMs") := 1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(24), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(24)^7, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 1 ),
                ("kappa") := 1,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := E(4), ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := -1*E(4), ("function") := "f_xz2", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_xz2", ("twoMs") := -1 ),
                      rec( ("e") := 1, ("function") := "f_yz2", ("twoMs") := 1 ),
                      rec( ("e") := -1, ("function") := "f_yz2", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              ),
              rec(
                ("corepresentation") := "1E3h",
                ("dim") := 2,
                ("from") := rec( ("irrep") := "1E3hu", ("kappa") := 2 ),
                ("kappa") := 2,
                ("vectors") := [
                  rec(
                    ("components") := [
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := 1, ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := -2*E(4), ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := 2*E(4), ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 1
                  ),
                  rec(
                    ("components") := [
                      rec( ("e") := E(4), ("function") := "f_z(x2-y2)", ("twoMs") := 1 ),
                      rec( ("e") := -1*E(4), ("function") := "f_z(x2-y2)", ("twoMs") := -1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := 1 ),
                      rec( ("e") := 2, ("function") := "f_xyz", ("twoMs") := -1 )
                    ],
                    ("mu") := 2
                  )
                ]
              )
            ],
            ("orbital_id") := "E1u"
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
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(24), ("i") := 2 ) ] )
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
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3hg",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "E1h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(8), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1*E(24), ("i") := 2 ) ] )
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
          ("corepresentation") := "1E3h",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] )
          ]
        )
      ],
      ("irrep") := "1E3hu",
      ("terms") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("block_count") := 66,
      ("blocks") := [
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 9,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 9,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 11,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 11,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 13,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 13,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 15,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 15,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 17,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 17,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24), ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 19,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24)^7, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := -1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := -1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 19,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := -1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ 1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(4),
              ("mu") := 2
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
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := 7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := 11 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := -11 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := E(8), ("twoM") := -13 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := E(24), ("twoM") := 13 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 6 ),
          ("kappa") := 6,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := 17 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := -17 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "E1h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1hg", ("kappa") := 7 ),
          ("kappa") := 7,
          ("twoJ") := 21,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := -1*E(8)^3, ("twoM") := -19 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1*E(24)^7, ("twoM") := 19 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 3 ), rec( ("e") := 1, ("twoM") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 3 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -3 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 9 ), rec( ("e") := 1, ("twoM") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 9 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -9 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 15 ), rec( ("e") := 1, ("twoM") := -15 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 15 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -15 )
              ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("corepresentation") := "1E3h",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E3hg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("twoJ") := 21,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("twoM") := 21 ), rec( ("e") := 1, ("twoM") := -21 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("q") := [ 1, 1 ], ("twoM") := 21 ),
                rec( ("q") := [ -1, 1 ], ("twoM") := -21 )
              ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        )
      ],
      ("twoJ_max") := 21,
      ("twoJ_min") := 1,
      ("vector_count") := 132
    ),
    ("from") := "double/2D3d#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("g") := [
      rec( ("1E3h") := 0, ("E1h") := 1 ),
      rec( ("1E3h") := 1, ("E1h") := 1 ),
      rec( ("1E3h") := 1, ("E1h") := 2 ),
      rec( ("1E3h") := 1, ("E1h") := 3 ),
      rec( ("1E3h") := 2, ("E1h") := 3 ),
      rec( ("1E3h") := 2, ("E1h") := 4 ),
      rec( ("1E3h") := 2, ("E1h") := 5 )
    ],
    ("twoJ_max") := 13,
    ("u") := [
      rec( ("1E3h") := 0, ("E1h") := 1 ),
      rec( ("1E3h") := 1, ("E1h") := 1 ),
      rec( ("1E3h") := 1, ("E1h") := 2 ),
      rec( ("1E3h") := 1, ("E1h") := 3 ),
      rec( ("1E3h") := 2, ("E1h") := 3 ),
      rec( ("1E3h") := 2, ("E1h") := 4 ),
      rec( ("1E3h") := 2, ("E1h") := 5 )
    ]
  ),
  ("subgroup_lattice") := rec(
    ("lattice") := "magnetic/D3d-C3v#/subgroup_lattice",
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
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 2,
        ("record") := "magnetic-double/C2-C1#",
        ("symbol") := "C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("kind") := "section",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 3,
        ("record") := "double/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n05",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 4,
        ("record") := "magnetic-double/2C2-C1#",
        ("symbol") := "2C_2(C_1)"
      ),
      rec(
        ("centralizer") := "n15",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 4,
        ("record") := "magnetic-double/2S2-C1#",
        ("symbol") := "2S_2(C_1)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n01" ],
        ("id") := "n07",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 4,
        ("record") := "double/2C1v#",
        ("symbol") := "2C_1v"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04" ],
        ("id") := "n08",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "double/2C3#",
        ("symbol") := "2C_3"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04" ],
        ("id") := "n09",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n03", "n04" ],
        ("id") := "n10",
        ("kind") := "section",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 6,
        ("record") := "magnetic-double/D3-C3#",
        ("symbol") := "D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n05", "n06", "n07" ],
        ("id") := "n11",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n11",
        ("order") := 8,
        ("record") := "magnetic-double/2C2h-C1v#",
        ("symbol") := "2C_2h(C_1v)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n05", "n08", "n09", "n10" ],
        ("id") := "n12",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "magnetic-double/2D3-C3#",
        ("symbol") := "2D_3(C_3)"
      ),
      rec(
        ("centralizer") := "n13",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n13",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "magnetic-double/2S6-C3#",
        ("symbol") := "2S_6(C_3)"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n14",
        ("kind") := "preimage",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 12,
        ("record") := "double/2C3v#",
        ("symbol") := "2C_3v"
      ),
      rec(
        ("centralizer") := "n06",
        ("class_size") := 1,
        ("covers") := [ "n11", "n12", "n13", "n14" ],
        ("id") := "n15",
        ("kind") := "preimage",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n15",
        ("order") := 24,
        ("record") := "magnetic-double/2D3d-C3v#",
        ("symbol") := "2D_3d(C_3v)"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1h",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1h", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3h", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3h",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E3h", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2", ("multiplicity") := 2 )
      ]
    )
  ],
  ("unitary_irreps") := "double/2C3v#/character_table/irreps",
  ("vector_corepresentations") := "magnetic/D3d-C3v#/corepresentations",
  ("vector_products") := "magnetic/D3d-C3v#/fusion",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 10, ("1,3") := 4, ("2,1") := 8, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 10, ("1,3") := 6, ("2,1") := 10, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 16, ("2,1") := 10, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 14, ("2,1") := 4, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 2, 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 2, 1, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 10, ("1,3") := 4, ("2,1") := 8, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 10, ("1,3") := 6, ("2,1") := 10, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 16, ("2,1") := 10, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 14, ("2,1") := 4, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3h",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 3, 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 3, 1, 0, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 10, ("1,3") := 4, ("2,1") := 8, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 10, ("1,3") := 6, ("2,1") := 10, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 16, ("2,1") := 10, ("2,2") := 8, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 8, ("1,3") := 14, ("2,1") := 4, ("2,2") := 8, ("3,1") := 14 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 2, 0, 2, 1, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 1, 0, 2, 1, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 8, ("1,2") := 32, ("1,3") := 28, ("2,1") := 28, ("2,2") := 40, ("3,1") := 28 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 32,
            ("1,3") := 32,
            ("2,1") := 32,
            ("2,2") := 40,
            ("3,1") := 32
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 20,
            ("1,3") := 52,
            ("2,1") := 32,
            ("2,2") := 40,
            ("3,1") := 52
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 28,
            ("1,3") := 48,
            ("2,1") := 20,
            ("2,2") := 40,
            ("3,1") := 48
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(3/2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 0, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 6, 4, 7, 4, 6, 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 4, 4, 7, 4, 6, 2, 3 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2 ] )
      )
    )
  ]
);
