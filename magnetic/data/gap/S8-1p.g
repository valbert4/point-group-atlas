# S8-1p (S_81'): data/json/S8-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B", "1E1", "1E2", "1E3" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B",
        ("couplings") := [
          rec(
            ("c") := "B",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("c") := "1E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3",
        ("couplings") := [
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "B",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E3",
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
        ("a") := "B",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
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
        ("a") := "B",
        ("b") := "1E3",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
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
        ("a") := "1E1",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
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
            ("c") := "A",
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
            ("c") := "1E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/S8#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "B",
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
            ("c") := "B",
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
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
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
            ("c") := "A",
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
            ("c") := "B",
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
            ("c") := "B",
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
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 1 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] )
            ],
            ("separation") := "unique"
          ),
          rec(
            ("N") := 1,
            ("c") := "1E3",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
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
            ("c") := "A",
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
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 2, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1 ],
      [ 1, 1, 1, -1, -1 ],
      [ 2, 0, -2, E(8)+-1*E(8)^3, -1*E(8)+E(8)^3 ],
      [ 2, -2, 2, 0, 0 ],
      [ 2, 0, -2, -1*E(8)+E(8)^3, E(8)+-1*E(8)^3 ]
    ],
    ("classes") := [ [ "E" ], [ "C4", "C43" ], [ "C2" ], [ "S8", "S87" ], [ "S83", "S85" ] ],
    ("rows") := [ [ "A" ], [ "B" ], [ "1E1", "2E1" ], [ "1E2", "2E2" ], [ "1E3", "2E3" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "rotation/S8#/clebsch_gordan/products/0/couplings/0",
      ("case") := "a",
      ("irrep") := "A"
    ),
    rec(
      ("N") := "rotation/S8#/clebsch_gordan/products/8/couplings/0",
      ("case") := "a",
      ("irrep") := "B"
    ),
    rec( ("case") := "c", ("irrep") := "1E1", ("partner") := "2E1" ),
    rec( ("case") := "c", ("irrep") := "1E2", ("partner") := "2E2" ),
    rec( ("case") := "c", ("irrep") := "1E3", ("partner") := "2E3" )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B", "1E1", "1E2", "1E3" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B",
        ("terms") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E3",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "B",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1",
        ("terms") := [ rec( ("corepresentation") := "1E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E2",
        ("terms") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E3",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E3",
        ("terms") := [
          rec( ("corepresentation") := "B", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E2",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "B", ("multiplicity") := 2 )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E3",
        ("terms") := [
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E3",
        ("b") := "1E3",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/S8#",
    ("abstract_type") := "Z_8 x Z_2",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "S_8 x Z_2^T" ) ],
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "C_infh1'" ),
    ("gap_smallgroup_id") := [ 16, 5 ],
    ("hermann_mauguin") := "-81'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C8#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C8h#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/S8#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C8h#"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "D_infh1'"
    ),
    ("preimage") := "magnetic-double/2S8-1p#",
    ("symbol") := "S_81'",
    ("symmetry_number") := "rotation/S8#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/S8#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "B",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E1",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "8,0" ),
              rec( ("e") := 1, ("exponents") := "0,8" )
            ],
            ("degree") := 8
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "8,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,8", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 8,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E2",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "4,0" ),
              rec( ("e") := 1, ("exponents") := "0,4" )
            ],
            ("degree") := 4
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "4,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,4", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 4,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E3",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "8,0" ),
              rec( ("e") := 1, ("exponents") := "0,8" )
            ],
            ("degree") := 8
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "8,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,8", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 8,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/g/table/0/A"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/u/table/1/A"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/g/table/2/A"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/u/table/3/A"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/g/table/4/A"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/u/table/0/A"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/g/table/1/A"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/u/table/2/A"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/g/table/3/A"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/S8#/subduction_o3/parities/u/table/4/A"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/C8#/invariants",
      ("axial_odd") := "rotation/C8h#/invariants",
      ("polar_even") := "rotation/S8#/invariants",
      ("polar_odd") := "rotation/C8h#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/S8#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/S8#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/S8#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/S8#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/S8#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/S8#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C8h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C8h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C8h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C8h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 8 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;0,3,0") := 1,
                ("0,1,0;2,1,0") := -3,
                ("1,0,0;1,2,0") := -3,
                ("1,0,0;3,0,0") := 1
              ),
              rec(
                ("0,1,0;1,2,0") := -3,
                ("0,1,0;3,0,0") := 1,
                ("1,0,0;0,3,0") := -1,
                ("1,0,0;2,1,0") := 3
              )
            ]
          ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/S8#/invariants/vector_pairs/1/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;0,1,0") := 1,
                ("1,2,0;1,0,0") := -3,
                ("2,1,0;0,1,0") := -3,
                ("3,0,0;1,0,0") := 1
              ),
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := -3,
                ("2,1,0;1,0,0") := 3,
                ("3,0,0;0,1,0") := 1
              )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/S8#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/S8#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 14 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 14 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/S8#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/C8h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C8h#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/S8-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("blocks") := [ "1E1", "2E1" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E1",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 2, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 2, 3, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 2, 2, 0, 2, 2, 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 2, 2, 2, 0, 2, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E2", "2E2" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E2",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B", ("multiplicity") := 2 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 1 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 2, 1, 2, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 1, 2, 1, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 2, 0, 0, 4, 2, 0, 0, 1, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 2, 1, 0, 0, 2, 4, 0, 0, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E3", "2E3" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "1E3",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 3, 2, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 2, 3, 4 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 2, 2, 0, 2, 2, 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 2, 2, 2, 0, 2, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 1, 0, 0, 2, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 6, 4, 6 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 4, 2, 6, 8 ] ),
          ("magnetic") := rec( ("count") := [ 0, 3, 0, 3, 4 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 3, 2, 3 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 2, 0, 4, 4, 0, 6, 2, 2, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 4, 2, 2, 6, 0, 4, 4, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 3, 0, 0, 4, 0, 2, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 1, 0, 2, 2, 0, 4, 0, 0, 3 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 3 ),
            rec( ("corepresentation") := "B", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E3", ("multiplicity") := 2 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "1E3", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 4, 11, 12, 17 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 7, 8, 13, 18 ] ),
          ("magnetic") := rec( ("count") := [ 0, 6, 4, 10, 12 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 2, 8, 8, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 8 ], ("numerator") := [ 3, 1, 7, 1, 5, 5, 1, 5, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 8 ], ("numerator") := [ 2, 5, 1, 5, 5, 1, 7, 1, 3 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 0, 6, 4, 4, 8, 2, 6, 6, 2, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 8 ], ("numerator") := [ 2, 2, 6, 6, 2, 8, 4, 4, 6 ] )
        )
      )
    ]
  ),
  ("permutation_representations") := "rotation/S8#/permutation_representations",
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E1") := 0, ("1E2") := 0, ("1E3") := 0, ("A") := 1, ("B") := 0 ),
      rec( ("1E1") := 0, ("1E2") := 0, ("1E3") := 1, ("A") := 1, ("B") := 0 ),
      rec( ("1E1") := 0, ("1E2") := 1, ("1E3") := 1, ("A") := 1, ("B") := 0 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 1, ("A") := 1, ("B") := 0 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 1, ("A") := 1, ("B") := 2 ),
      rec( ("1E1") := 2, ("1E2") := 1, ("1E3") := 1, ("A") := 1, ("B") := 2 ),
      rec( ("1E1") := 2, ("1E2") := 2, ("1E3") := 1, ("A") := 1, ("B") := 2 )
    ],
    ("u") := [
      rec( ("1E1") := 0, ("1E2") := 0, ("1E3") := 0, ("A") := 0, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 0, ("1E3") := 0, ("A") := 0, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 0, ("A") := 0, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 1, ("A") := 0, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 1, ("A") := 2, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 1, ("1E3") := 2, ("A") := 2, ("B") := 1 ),
      rec( ("1E1") := 1, ("1E2") := 2, ("1E3") := 2, ("A") := 2, ("B") := 1 )
    ]
  ),
  ("subduction_o3") := "rotation/S8#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("nodes") := [
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("magnetic_type") := "II",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n04",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 4,
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n05",
        ("magnetic_type") := "II",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n06",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 4,
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n07",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 8,
        ("record") := "rotation/S8#",
        ("symbol") := "S_8"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n04", "n05", "n06" ],
        ("id") := "n08",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 8,
        ("record") := "magnetic/C4-1p#",
        ("symbol") := "C_41'"
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n04" ],
        ("id") := "n09",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 8,
        ("record") := "magnetic/S8-C4#",
        ("symbol") := "S_8(C_4)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
      ),
      rec(
        ("centralizer") := "n10",
        ("class_size") := 1,
        ("covers") := [ "n07", "n08", "n09" ],
        ("id") := "n10",
        ("magnetic_type") := "II",
        ("node") := "n03",
        ("normal") := true,
        ("normalizer") := "n10",
        ("order") := 16,
        ("record") := "magnetic/S8-1p#",
        ("symbol") := "S_81'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "B",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E1",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "1E2", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B", ("multiplicity") := 2 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E3",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E3", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/S8#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 0, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 2, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 2, ("2,1") := 4, ("2,2") := 18, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 14, ("2,1") := 4, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 10, ("2,1") := 4, ("2,2") := 18, ("3,1") := 10 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 0, ("2,2") := 18, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 0, 2, 0, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 2, 2, 0, 2, 2, 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 2, 0, 0, 2, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 2, ("2,1") := 8, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 10, ("2,1") := 4, ("2,2") := 12, ("3,1") := 10 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 0, ("1,3") := 14, ("2,1") := 4, ("2,2") := 12, ("3,1") := 14 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 8, ("1,3") := 6, ("2,1") := 0, ("2,2") := 12, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 4, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 0, 0, 4, 0, 0, 0, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 2, 0, 0, 4, 2, 0, 0, 1, 2 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 0, 0, 4, 2, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 2, ("2,1") := 4, ("2,2") := 18, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 4, ("1,3") := 14, ("2,1") := 4, ("2,2") := 18, ("3,1") := 14 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 10, ("2,1") := 4, ("2,2") := 18, ("3,1") := 10 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 0, ("2,2") := 18, ("3,1") := 6 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E3",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 1, 0, 2, 0, 0, 0, 2, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 1, 1, 2, 0, 0, 0, 2, 0, 1, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 2, 2, 0, 2, 2, 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 1, 0, 2, 0, 0, 2, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 12, ("1,3") := 6, ("2,1") := 6, ("2,2") := 38, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 12,
            ("1,3") := 30,
            ("2,1") := 12,
            ("2,2") := 38,
            ("3,1") := 30
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 16, ("2,1") := 12, ("2,2") := 38, ("3,1") := 16 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 6, ("1,3") := 16, ("2,1") := 2, ("2,2") := 38, ("3,1") := 16 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 2, 2, 2, 0, 0, 0, 2, 2, 2 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 2, 3, 4, 0, 0, 0, 2, 2, 4, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 2, 0, 4, 4, 0, 6, 2, 2, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 2, 0, 4, 2, 0, 4, 2, 0, 4 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 6, ("1,2") := 30, ("1,3") := 30, ("2,1") := 28, ("2,2") := 76, ("3,1") := 30 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 30,
            ("1,3") := 62,
            ("2,1") := 30,
            ("2,2") := 76,
            ("3,1") := 62
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 16,
            ("1,3") := 52,
            ("2,1") := 30,
            ("2,2") := 76,
            ("3,1") := 52
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 16,
            ("1,2") := 28,
            ("1,3") := 44,
            ("2,1") := 16,
            ("2,2") := 76,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 3, 4, 4, 2, 4, 2, 4, 4, 3 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 8 ],
          ("numerator") := [ 3, 6, 8, 4, 6, 2, 6, 6, 7, 2 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 8 ], ("numerator") := [ 3, 1, 7, 1, 5, 5, 1, 5, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 8 ], ("numerator") := [ 3, 2, 8, 6, 6, 8, 6, 4, 7 ] )
      )
    )
  ]
);
