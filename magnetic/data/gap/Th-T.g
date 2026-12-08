# Th-T (T_h(T)): data/json/Th-T.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E", "T" ],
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
            ("pointer") := "rotation/T#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E",
        ("couplings") := [
          rec(
            ("c") := "1E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "T",
        ("couplings") := [
          rec(
            ("c") := "T",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1E",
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
            ("c") := "1E",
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
        ("a") := "1E",
        ("b") := "T",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "T",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 1 ),
                  rec( ("e") := 1, ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := -1+-1*E(3), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(3), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := E(3), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1+-1*E(3), ("i") := 2, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          ),
          rec(
            ("N") := 2,
            ("c") := "T",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 1 ),
                  rec( ("e") := -1*E(4), ("i") := 2, ("k") := 1 )
                ]
              ),
              rec(
                ("mu") := 2,
                ("terms") := [
                  rec( ("e") := E(12)+-1*E(12)^3, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(12), ("i") := 2, ("k") := 2 )
                ]
              ),
              rec(
                ("mu") := 3,
                ("terms") := [
                  rec( ("e") := -1*E(12), ("i") := 1, ("k") := 3 ),
                  rec( ("e") := -1*E(12)+E(12)^3, ("i") := 2, ("k") := 3 )
                ]
              )
            ],
            ("separation") := "row order"
          )
        ]
      ),
      rec(
        ("a") := "T",
        ("b") := "T",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "1E",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/9/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "T",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/9/couplings/3",
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("c") := "T",
            ("kappa") := 2,
            ("phase") := "1",
            ("pointer") := "rotation/T#/clebsch_gordan/products/9/couplings/4",
            ("separation") := "exchange-antisymmetric"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [ [ 1, 1, 1 ], [ 2, -1, 2 ], [ 3, 0, -1 ] ],
    ("classes") := [ [ "E" ], [ "C3", "C32" ], [ "C2" ] ],
    ("rows") := [ [ "A" ], [ "1E", "2E" ], [ "T" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E", ("partner") := "2E" ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "T"
    )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n10" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E", "T" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E",
        ("terms") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "T",
        ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "1E",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "1E",
        ("b") := "T",
        ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 2 ) ]
      ),
      rec(
        ("a") := "T",
        ("b") := "T",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "T", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/Th#",
    ("H") := "rotation/T#",
    ("abstract_type") := "rotation/Th#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "Au",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "Au",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Au",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Au",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Au",
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      )
    ],
    ("antiunitary_character") := "Au",
    ("centralizer") := rec( ("normalizer_index") := 24, ("symbol") := "C_i1'" ),
    ("gap_smallgroup_id") := "rotation/Th#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "m'-3'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/T#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Th#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/Th#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/T#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n10",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "O_h1'" ),
    ("preimage") := "magnetic-double/2Th-T#",
    ("symbol") := "T_h(T)",
    ("symmetry_number") := "rotation/Th#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/Th#/subduction_basis",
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
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "1E",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "3,0" ),
              rec( ("e") := 1, ("exponents") := "0,3" )
            ],
            ("degree") := 3
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "3,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,3", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 3,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("conjugator") := "rotation/T#/subduction_unitary/levels/0/chain/image/conjugator",
        ("corepresentation") := "T",
        ("dim") := 3,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 1 ) ], ("degree") := 2 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 2 ) ], ("degree") := 3 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 3 ) ], ("degree") := 4 ),
          rec( ("components") := [ rec( ("e") := 1, ("generator") := 4 ) ], ("degree") := 6 )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          ("numerator") := "rotation/T#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        ),
        ("ring") := "rotation/T#/invariants"
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/0/Ag"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/1/Ag"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/2/Ag"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/3/Ag"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/4/Ag"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/0/Au"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/1/Au"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/2/Au"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/3/Au"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/4/Au"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/0/Au"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/1/Au"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/2/Au"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/g/table/3/Au"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/Th#/subduction_o3/parities/u/table/4/Au"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/T#/invariants",
      ("axial_odd") := "rotation/Th#/invariants",
      ("polar_even") := "rotation/Th#/invariants",
      ("polar_odd") := "rotation/T#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := "rotation/Th#/invariants/vector_pairs/0/counts",
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := "rotation/Th#/invariants/vector_pairs/0/polynomials"
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 9 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 9 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,0,1;1,1,0") := 1, ("0,1,0;1,0,1") := 1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Th#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 9 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 9 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,0,1;1,1,0") := 1, ("0,1,0;1,0,1") := 1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/Th#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/Th#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/Th#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/Th-T.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ag", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 1, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E", "2E" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 0,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 0,
          ("octupolar") := 1,
          ("operator_span") := 0,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 0 ],
            ("magnetic") := [ 2 ],
            ("magnetic-toroidal") := [ 0 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 0, 1, 1 ] ),
          ("magnetic") := rec( ("count") := [ 1, 0, 2, 1, 3 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 0, 0, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 2, 1, 2, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 4, 6 ], ("numerator") := [ 1, 0, 0, 1, 0, 2, 1, 2, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "T",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 3, 2, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 1, 3, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 3, 2, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 3, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 1, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 3, 2, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 1, 3, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 1, 3, 2, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 1, 3, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 1, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 0, 1, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ag", ("multiplicity") := 2 ),
            rec( ("irrep") := "1Eg", ("multiplicity") := 2 ),
            rec( ("irrep") := "Tg", ("multiplicity") := 3 ),
            rec( ("irrep") := "Au", ("multiplicity") := 1 ),
            rec( ("irrep") := "Tu", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 9,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 3, 7, 7, 12 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 3, 3, 8, 7 ] ),
          ("magnetic") := rec( ("count") := [ 2, 3, 7, 7, 12 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 3, 3, 8, 7 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 3, 5, 4, 5, 2, 3, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 5, 4, 5, 3, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 2, 3, 5, 4, 5, 2, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 3, 2, 5, 4, 5, 3, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "Au", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("corepresentation") := "T",
      ("terms") := [
        rec( ("irrep") := "Ag", ("multiplicity") := 1 ),
        rec( ("irrep") := "1Eg", ("multiplicity") := 1 ),
        rec( ("irrep") := "Tg", ("multiplicity") := 1 ),
        rec( ("irrep") := "Tu", ("multiplicity") := 1 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/Th#/orbifold",
    ("H") := "rotation/T#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/T#/orbifold",
      ("axial_odd") := "rotation/Th#/orbifold",
      ("polar_even") := "rotation/Th#/orbifold",
      ("polar_odd") := "rotation/T#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/Th#/permutation_representations",
  ("representative") := 12,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 1, 2, 3, 4 ], ("sign") := 1 ),
    rec( ("class") := "C32", ("elements") := [ 5, 6, 7, 8 ], ("sign") := 1 ),
    rec( ("class") := "C2", ("elements") := [ 9, 10, 11 ], ("sign") := 1 ),
    rec( ("class") := "i", ("elements") := [ 12 ], ("sign") := -1 ),
    rec( ("class") := "S6", ("elements") := [ 13, 14, 15, 16 ], ("sign") := -1 ),
    rec( ("class") := "S65", ("elements") := [ 17, 18, 19, 20 ], ("sign") := -1 ),
    rec( ("class") := "sh", ("elements") := [ 21, 22, 23 ], ("sign") := -1 )
  ],
  ("splitting") := [
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Ag",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1Eg",
      ("terms") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "T",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := 1, ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "Tg",
      ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "A",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "Au",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1Eu",
      ("terms") := [ rec( ("corepresentation") := "1E", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "T",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := E(4), ("i") := 2 ) ] ),
            rec( ("mu") := 3, ("terms") := [ rec( ("e") := E(4), ("i") := 3 ) ] )
          ]
        )
      ],
      ("irrep") := "Tu",
      ("terms") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 51,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := -1 ), rec( ("e") := -1, ("m") := 1 ) ],
              ("mu") := 2
            ),
            rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 3 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -2 ),
                rec( ("e") := -2+-4*E(3), ("m") := 0 ),
                rec( ("e") := 1, ("m") := 2 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -2 ),
                rec( ("e") := 2+4*E(3), ("m") := 0 ),
                rec( ("e") := 1, ("m") := 2 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -1 ), rec( ("e") := -1, ("m") := 1 ) ],
              ("mu") := 2
            ),
            rec(
              ("components") := [ rec( ("m") := -2, ("q") := [ 1, 1 ] ), rec( ("m") := 2, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := -2 ), rec( ("e") := -1, ("m") := 2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := 15, ("m") := -1 ),
                rec( ("e") := 15, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -2, ("q") := [ 3, 1 ] ),
                rec( ("m") := 0, ("q") := [ -10, 1 ] ),
                rec( ("m") := 2, ("q") := [ 3, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -3 ),
                rec( ("e") := 1, ("m") := -1 ),
                rec( ("e") := 1, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -2, ("q") := [ 1, 1 ] ),
                rec( ("m") := 0, ("q") := [ 2, 1 ] ),
                rec( ("m") := 2, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := 14, ("m") := 0 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := 4+8*E(3), ("m") := -2 ),
                rec( ("e") := -10, ("m") := 0 ),
                rec( ("e") := 4+8*E(3), ("m") := 2 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -4+-8*E(3), ("m") := -2 ),
                rec( ("e") := -10, ("m") := 0 ),
                rec( ("e") := -4+-8*E(3), ("m") := 2 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -3 ),
                rec( ("e") := -7, ("m") := -1 ),
                rec( ("e") := 7, ("m") := 1 ),
                rec( ("e") := 3, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -4, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ -14, 1 ] ),
                rec( ("m") := 2, ("q") := [ 14, 1 ] ),
                rec( ("m") := 4, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -3 ),
                rec( ("e") := -3, ("m") := -1 ),
                rec( ("e") := 3, ("m") := 1 ),
                rec( ("e") := -1, ("m") := 3 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -4, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ 2, 1 ] ),
                rec( ("m") := 2, ("q") := [ -2, 1 ] ),
                rec( ("m") := 4, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -2+-4*E(3), ("m") := -2 ),
                rec( ("e") := 2+4*E(3), ("m") := 2 ),
                rec( ("e") := -1, ("m") := 4 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := 2+4*E(3), ("m") := -2 ),
                rec( ("e") := -2+-4*E(3), ("m") := 2 ),
                rec( ("e") := -1, ("m") := 4 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -5 ),
                rec( ("e") := -45, ("m") := -3 ),
                rec( ("e") := -210, ("m") := -1 ),
                rec( ("e") := -210, ("m") := 1 ),
                rec( ("e") := -45, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -4, ("q") := [ 5, 1 ] ),
                rec( ("m") := -2, ("q") := [ -60, 1 ] ),
                rec( ("m") := 0, ("q") := [ 126, 1 ] ),
                rec( ("m") := 2, ("q") := [ -60, 1 ] ),
                rec( ("m") := 4, ("q") := [ 5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := 13, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := -14, ("m") := 1 ),
                rec( ("e") := 13, ("m") := 3 ),
                rec( ("e") := 1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -4, ("q") := [ 3, 1 ] ),
                rec( ("m") := -2, ("q") := [ -4, 1 ] ),
                rec( ("m") := 0, ("q") := [ -14, 1 ] ),
                rec( ("m") := 2, ("q") := [ -4, 1 ] ),
                rec( ("m") := 4, ("q") := [ 3, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -5 ),
                rec( ("e") := 3, ("m") := -3 ),
                rec( ("e") := -2, ("m") := -1 ),
                rec( ("e") := -2, ("m") := 1 ),
                rec( ("e") := 3, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -4, ("q") := [ 1, 1 ] ),
                rec( ("m") := -2, ("q") := [ 4, 1 ] ),
                rec( ("m") := 0, ("q") := [ 6, 1 ] ),
                rec( ("m") := 2, ("q") := [ 4, 1 ] ),
                rec( ("m") := 4, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -33, ("m") := -2 ),
                rec( ("e") := -33, ("m") := 2 ),
                rec( ("e") := 1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -4 ),
                rec( ("e") := -2, ("m") := 0 ),
                rec( ("e") := 1, ("m") := 4 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -2+-4*E(3), ("m") := -4 ),
                rec( ("e") := 15, ("m") := -2 ),
                rec( ("e") := -28+-56*E(3), ("m") := 0 ),
                rec( ("e") := 15, ("m") := 2 ),
                rec( ("e") := -2+-4*E(3), ("m") := 4 ),
                rec( ("e") := 1, ("m") := 6 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := 2+4*E(3), ("m") := -4 ),
                rec( ("e") := 15, ("m") := -2 ),
                rec( ("e") := 28+56*E(3), ("m") := 0 ),
                rec( ("e") := 15, ("m") := 2 ),
                rec( ("e") := 2+4*E(3), ("m") := 4 ),
                rec( ("e") := 1, ("m") := 6 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -5 ),
                rec( ("e") := 55, ("m") := -3 ),
                rec( ("e") := 66, ("m") := -1 ),
                rec( ("e") := -66, ("m") := 1 ),
                rec( ("e") := -55, ("m") := 3 ),
                rec( ("e") := -5, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -44, 1 ] ),
                rec( ("m") := -2, ("q") := [ 165, 1 ] ),
                rec( ("m") := 2, ("q") := [ -165, 1 ] ),
                rec( ("m") := 4, ("q") := [ 44, 1 ] ),
                rec( ("m") := 6, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -5 ),
                rec( ("e") := -1, ("m") := -3 ),
                rec( ("e") := 18, ("m") := -1 ),
                rec( ("e") := -18, ("m") := 1 ),
                rec( ("e") := 1, ("m") := 3 ),
                rec( ("e") := 3, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ -12, 1 ] ),
                rec( ("m") := -2, ("q") := [ -27, 1 ] ),
                rec( ("m") := 2, ("q") := [ 27, 1 ] ),
                rec( ("m") := 4, ("q") := [ 12, 1 ] ),
                rec( ("m") := 6, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -5 ),
                rec( ("e") := -5, ("m") := -3 ),
                rec( ("e") := 10, ("m") := -1 ),
                rec( ("e") := -10, ("m") := 1 ),
                rec( ("e") := 5, ("m") := 3 ),
                rec( ("e") := -1, ("m") := 5 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ 4, 1 ] ),
                rec( ("m") := -2, ("q") := [ 5, 1 ] ),
                rec( ("m") := 2, ("q") := [ -5, 1 ] ),
                rec( ("m") := 4, ("q") := [ -4, 1 ] ),
                rec( ("m") := 6, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := 13, ("m") := -2 ),
                rec( ("e") := -13, ("m") := 2 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := 4+8*E(3), ("m") := -4 ),
                rec( ("e") := -11, ("m") := -2 ),
                rec( ("e") := 11, ("m") := 2 ),
                rec( ("e") := -4+-8*E(3), ("m") := 4 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -4+-8*E(3), ("m") := -4 ),
                rec( ("e") := -11, ("m") := -2 ),
                rec( ("e") := 11, ("m") := 2 ),
                rec( ("e") := 4+8*E(3), ("m") := 4 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -7, ("q") := [ 1, 1 ] ), rec( ("m") := 7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 91, ("m") := -5 ),
                rec( ("e") := 1001, ("m") := -3 ),
                rec( ("e") := 3003, ("m") := -1 ),
                rec( ("e") := 3003, ("m") := 1 ),
                rec( ("e") := 1001, ("m") := 3 ),
                rec( ("e") := 91, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 7, 1 ] ),
                rec( ("m") := -4, ("q") := [ -182, 1 ] ),
                rec( ("m") := -2, ("q") := [ 1001, 1 ] ),
                rec( ("m") := 0, ("q") := [ -1716, 1 ] ),
                rec( ("m") := 2, ("q") := [ 1001, 1 ] ),
                rec( ("m") := 4, ("q") := [ -182, 1 ] ),
                rec( ("m") := 6, ("q") := [ 7, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := -43, ("m") := -5 ),
                rec( ("e") := -121, ("m") := -3 ),
                rec( ("e") := 165, ("m") := -1 ),
                rec( ("e") := 165, ("m") := 1 ),
                rec( ("e") := -121, ("m") := 3 ),
                rec( ("e") := -43, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 5, 1 ] ),
                rec( ("m") := -4, ("q") := [ -50, 1 ] ),
                rec( ("m") := -2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 0, ("q") := [ 132, 1 ] ),
                rec( ("m") := 2, ("q") := [ 11, 1 ] ),
                rec( ("m") := 4, ("q") := [ -50, 1 ] ),
                rec( ("m") := 6, ("q") := [ 5, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := 11, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := 27, ("m") := -1 ),
                rec( ("e") := 27, ("m") := 1 ),
                rec( ("e") := -39, ("m") := 3 ),
                rec( ("e") := 11, ("m") := 5 ),
                rec( ("e") := 1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 3, 1 ] ),
                rec( ("m") := -4, ("q") := [ 2, 1 ] ),
                rec( ("m") := -2, ("q") := [ -19, 1 ] ),
                rec( ("m") := 0, ("q") := [ -36, 1 ] ),
                rec( ("m") := 2, ("q") := [ -19, 1 ] ),
                rec( ("m") := 4, ("q") := [ 2, 1 ] ),
                rec( ("m") := 6, ("q") := [ 3, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -7 ),
                rec( ("e") := 5, ("m") := -5 ),
                rec( ("e") := -9, ("m") := -3 ),
                rec( ("e") := 5, ("m") := -1 ),
                rec( ("e") := 5, ("m") := 1 ),
                rec( ("e") := -9, ("m") := 3 ),
                rec( ("e") := 5, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -6, ("q") := [ 1, 1 ] ),
                rec( ("m") := -4, ("q") := [ 6, 1 ] ),
                rec( ("m") := -2, ("q") := [ 15, 1 ] ),
                rec( ("m") := 0, ("q") := [ 20, 1 ] ),
                rec( ("m") := 2, ("q") := [ 15, 1 ] ),
                rec( ("m") := 4, ("q") := [ 6, 1 ] ),
                rec( ("m") := 6, ("q") := [ 1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 28, ("m") := -4 ),
                rec( ("e") := 198, ("m") := 0 ),
                rec( ("e") := 28, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -20, ("m") := -4 ),
                rec( ("e") := 64+128*E(3), ("m") := -2 ),
                rec( ("e") := -90, ("m") := 0 ),
                rec( ("e") := 64+128*E(3), ("m") := 2 ),
                rec( ("e") := -20, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -20, ("m") := -4 ),
                rec( ("e") := -64+-128*E(3), ("m") := -2 ),
                rec( ("e") := -90, ("m") := 0 ),
                rec( ("e") := -64+-128*E(3), ("m") := 2 ),
                rec( ("e") := -20, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := E(4), ("m") := -8 ),
                rec( ("e") := -128*E(12)+64*E(12)^3, ("m") := -6 ),
                rec( ("e") := 364*E(4), ("m") := -4 ),
                rec( ("e") := -858*E(4), ("m") := 0 ),
                rec( ("e") := 364*E(4), ("m") := 4 ),
                rec( ("e") := -128*E(12)+64*E(12)^3, ("m") := 6 ),
                rec( ("e") := E(4), ("m") := 8 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1*E(4), ("m") := -8 ),
                rec( ("e") := -128*E(12)+64*E(12)^3, ("m") := -6 ),
                rec( ("e") := -364*E(4), ("m") := -4 ),
                rec( ("e") := 858*E(4), ("m") := 0 ),
                rec( ("e") := -364*E(4), ("m") := 4 ),
                rec( ("e") := -128*E(12)+64*E(12)^3, ("m") := 6 ),
                rec( ("e") := -1*E(4), ("m") := 8 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -7, ("q") := [ 1, 1 ] ), rec( ("m") := 7, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("m") := -7 ),
                rec( ("e") := -175, ("m") := -5 ),
                rec( ("e") := -819, ("m") := -3 ),
                rec( ("e") := -715, ("m") := -1 ),
                rec( ("e") := 715, ("m") := 1 ),
                rec( ("e") := 819, ("m") := 3 ),
                rec( ("e") := 175, ("m") := 5 ),
                rec( ("e") := 7, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ -90, 1 ] ),
                rec( ("m") := -4, ("q") := [ 910, 1 ] ),
                rec( ("m") := -2, ("q") := [ -2002, 1 ] ),
                rec( ("m") := 2, ("q") := [ 2002, 1 ] ),
                rec( ("m") := 4, ("q") := [ -910, 1 ] ),
                rec( ("m") := 6, ("q") := [ 90, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -7 ),
                rec( ("e") := 45, ("m") := -5 ),
                rec( ("e") := -39, ("m") := -3 ),
                rec( ("e") := -143, ("m") := -1 ),
                rec( ("e") := 143, ("m") := 1 ),
                rec( ("e") := 39, ("m") := 3 ),
                rec( ("e") := -45, ("m") := 5 ),
                rec( ("e") := -5, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ -42, 1 ] ),
                rec( ("m") := -4, ("q") := [ 78, 1 ] ),
                rec( ("m") := -2, ("q") := [ 286, 1 ] ),
                rec( ("m") := 2, ("q") := [ -286, 1 ] ),
                rec( ("m") := 4, ("q") := [ -78, 1 ] ),
                rec( ("m") := 6, ("q") := [ 42, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -7 ),
                rec( ("e") := 5, ("m") := -5 ),
                rec( ("e") := 17, ("m") := -3 ),
                rec( ("e") := -55, ("m") := -1 ),
                rec( ("e") := 55, ("m") := 1 ),
                rec( ("e") := -17, ("m") := 3 ),
                rec( ("e") := -5, ("m") := 5 ),
                rec( ("e") := 3, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ -10, 1 ] ),
                rec( ("m") := -4, ("q") := [ -50, 1 ] ),
                rec( ("m") := -2, ("q") := [ -66, 1 ] ),
                rec( ("m") := 2, ("q") := [ 66, 1 ] ),
                rec( ("m") := 4, ("q") := [ 50, 1 ] ),
                rec( ("m") := 6, ("q") := [ 10, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -7 ),
                rec( ("e") := -7, ("m") := -5 ),
                rec( ("e") := 21, ("m") := -3 ),
                rec( ("e") := -35, ("m") := -1 ),
                rec( ("e") := 35, ("m") := 1 ),
                rec( ("e") := -21, ("m") := 3 ),
                rec( ("e") := 7, ("m") := 5 ),
                rec( ("e") := -1, ("m") := 7 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ 6, 1 ] ),
                rec( ("m") := -4, ("q") := [ 14, 1 ] ),
                rec( ("m") := -2, ("q") := [ 14, 1 ] ),
                rec( ("m") := 2, ("q") := [ -14, 1 ] ),
                rec( ("m") := 4, ("q") := [ -14, 1 ] ),
                rec( ("m") := 6, ("q") := [ -6, 1 ] ),
                rec( ("m") := 8, ("q") := [ -1, 1 ] )
              ],
              ("factor") := -1*E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -34, ("m") := -4 ),
                rec( ("e") := 34, ("m") := 4 ),
                rec( ("e") := -1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Au", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -6 ),
                rec( ("e") := -3, ("m") := -2 ),
                rec( ("e") := 3, ("m") := 2 ),
                rec( ("e") := -1, ("m") := 6 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := -2+-4*E(3), ("m") := -6 ),
                rec( ("e") := 14, ("m") := -4 ),
                rec( ("e") := -26+-52*E(3), ("m") := -2 ),
                rec( ("e") := 26+52*E(3), ("m") := 2 ),
                rec( ("e") := -14, ("m") := 4 ),
                rec( ("e") := 2+4*E(3), ("m") := 6 ),
                rec( ("e") := -1, ("m") := 8 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 2+4*E(3), ("m") := -6 ),
                rec( ("e") := 14, ("m") := -4 ),
                rec( ("e") := 26+52*E(3), ("m") := -2 ),
                rec( ("e") := -26+-52*E(3), ("m") := 2 ),
                rec( ("e") := -14, ("m") := 4 ),
                rec( ("e") := -2+-4*E(3), ("m") := 6 ),
                rec( ("e") := -1, ("m") := 8 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -9, ("q") := [ 1, 1 ] ), rec( ("m") := 9, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -9 ),
                rec( ("e") := -153, ("m") := -7 ),
                rec( ("e") := -3060, ("m") := -5 ),
                rec( ("e") := -18564, ("m") := -3 ),
                rec( ("e") := -43758, ("m") := -1 ),
                rec( ("e") := -43758, ("m") := 1 ),
                rec( ("e") := -18564, ("m") := 3 ),
                rec( ("e") := -3060, ("m") := 5 ),
                rec( ("e") := -153, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 9, 1 ] ),
                rec( ("m") := -6, ("q") := [ -408, 1 ] ),
                rec( ("m") := -4, ("q") := [ 4284, 1 ] ),
                rec( ("m") := -2, ("q") := [ -15912, 1 ] ),
                rec( ("m") := 0, ("q") := [ 24310, 1 ] ),
                rec( ("m") := 2, ("q") := [ -15912, 1 ] ),
                rec( ("m") := 4, ("q") := [ 4284, 1 ] ),
                rec( ("m") := 6, ("q") := [ -408, 1 ] ),
                rec( ("m") := 8, ("q") := [ 9, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -7, ("q") := [ 1, 1 ] ), rec( ("m") := 7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := 89, ("m") := -7 ),
                rec( ("e") := 820, ("m") := -5 ),
                rec( ("e") := 1092, ("m") := -3 ),
                rec( ("e") := -2002, ("m") := -1 ),
                rec( ("e") := -2002, ("m") := 1 ),
                rec( ("e") := 1092, ("m") := 3 ),
                rec( ("e") := 820, ("m") := 5 ),
                rec( ("e") := 89, ("m") := 7 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 7, 1 ] ),
                rec( ("m") := -6, ("q") := [ -168, 1 ] ),
                rec( ("m") := -4, ("q") := [ 644, 1 ] ),
                rec( ("m") := -2, ("q") := [ 104, 1 ] ),
                rec( ("m") := 0, ("q") := [ -1430, 1 ] ),
                rec( ("m") := 2, ("q") := [ 104, 1 ] ),
                rec( ("m") := 4, ("q") := [ 644, 1 ] ),
                rec( ("m") := 6, ("q") := [ -168, 1 ] ),
                rec( ("m") := 8, ("q") := [ 7, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -9 ),
                rec( ("e") := -41, ("m") := -7 ),
                rec( ("e") := -36, ("m") := -5 ),
                rec( ("e") := 364, ("m") := -3 ),
                rec( ("e") := -286, ("m") := -1 ),
                rec( ("e") := -286, ("m") := 1 ),
                rec( ("e") := 364, ("m") := 3 ),
                rec( ("e") := -36, ("m") := 5 ),
                rec( ("e") := -41, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 5, 1 ] ),
                rec( ("m") := -6, ("q") := [ -40, 1 ] ),
                rec( ("m") := -4, ("q") := [ -84, 1 ] ),
                rec( ("m") := -2, ("q") := [ 104, 1 ] ),
                rec( ("m") := 0, ("q") := [ 286, 1 ] ),
                rec( ("m") := 2, ("q") := [ 104, 1 ] ),
                rec( ("m") := 4, ("q") := [ -84, 1 ] ),
                rec( ("m") := 6, ("q") := [ -40, 1 ] ),
                rec( ("m") := 8, ("q") := [ 5, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := 9, ("m") := -7 ),
                rec( ("e") := -60, ("m") := -5 ),
                rec( ("e") := 116, ("m") := -3 ),
                rec( ("e") := -66, ("m") := -1 ),
                rec( ("e") := -66, ("m") := 1 ),
                rec( ("e") := 116, ("m") := 3 ),
                rec( ("e") := -60, ("m") := 5 ),
                rec( ("e") := 9, ("m") := 7 ),
                rec( ("e") := 1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 3, 1 ] ),
                rec( ("m") := -6, ("q") := [ 8, 1 ] ),
                rec( ("m") := -4, ("q") := [ -12, 1 ] ),
                rec( ("m") := -2, ("q") := [ -72, 1 ] ),
                rec( ("m") := 0, ("q") := [ -110, 1 ] ),
                rec( ("m") := 2, ("q") := [ -72, 1 ] ),
                rec( ("m") := 4, ("q") := [ -12, 1 ] ),
                rec( ("m") := 6, ("q") := [ 8, 1 ] ),
                rec( ("m") := 8, ("q") := [ 3, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tu", ("kappa") := 5 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1, ("m") := -9 ),
                rec( ("e") := 7, ("m") := -7 ),
                rec( ("e") := -20, ("m") := -5 ),
                rec( ("e") := 28, ("m") := -3 ),
                rec( ("e") := -14, ("m") := -1 ),
                rec( ("e") := -14, ("m") := 1 ),
                rec( ("e") := 28, ("m") := 3 ),
                rec( ("e") := -20, ("m") := 5 ),
                rec( ("e") := 7, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -8, ("q") := [ 1, 1 ] ),
                rec( ("m") := -6, ("q") := [ 8, 1 ] ),
                rec( ("m") := -4, ("q") := [ 28, 1 ] ),
                rec( ("m") := -2, ("q") := [ 56, 1 ] ),
                rec( ("m") := 0, ("q") := [ 70, 1 ] ),
                rec( ("m") := 2, ("q") := [ 56, 1 ] ),
                rec( ("m") := 4, ("q") := [ 28, 1 ] ),
                rec( ("m") := 6, ("q") := [ 8, 1 ] ),
                rec( ("m") := 8, ("q") := [ 1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -10 ),
                rec( ("e") := -19, ("m") := -6 ),
                rec( ("e") := -494, ("m") := -2 ),
                rec( ("e") := -494, ("m") := 2 ),
                rec( ("e") := -19, ("m") := 6 ),
                rec( ("e") := 1, ("m") := 10 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ag", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -8 ),
                rec( ("e") := 12, ("m") := -4 ),
                rec( ("e") := -26, ("m") := 0 ),
                rec( ("e") := 12, ("m") := 4 ),
                rec( ("e") := 1, ("m") := 8 )
              ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -10 ),
                rec( ("e") := 5, ("m") := -6 ),
                rec( ("e") := -80+-160*E(3), ("m") := -4 ),
                rec( ("e") := 250, ("m") := -2 ),
                rec( ("e") := -352+-704*E(3), ("m") := 0 ),
                rec( ("e") := 250, ("m") := 2 ),
                rec( ("e") := -80+-160*E(3), ("m") := 4 ),
                rec( ("e") := 5, ("m") := 6 ),
                rec( ("e") := 1, ("m") := 10 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -10 ),
                rec( ("e") := 5, ("m") := -6 ),
                rec( ("e") := 80+160*E(3), ("m") := -4 ),
                rec( ("e") := 250, ("m") := -2 ),
                rec( ("e") := 352+704*E(3), ("m") := 0 ),
                rec( ("e") := 250, ("m") := 2 ),
                rec( ("e") := 80+160*E(3), ("m") := 4 ),
                rec( ("e") := 5, ("m") := 6 ),
                rec( ("e") := 1, ("m") := 10 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1Eg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [
                rec( ("e") := 1+2*E(3), ("m") := -10 ),
                rec( ("e") := 394, ("m") := -8 ),
                rec( ("e") := 1581+3162*E(3), ("m") := -6 ),
                rec( ("e") := -4488, ("m") := -4 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := -2 ),
                rec( ("e") := 9724, ("m") := 0 ),
                rec( ("e") := -1326+-2652*E(3), ("m") := 2 ),
                rec( ("e") := -4488, ("m") := 4 ),
                rec( ("e") := 1581+3162*E(3), ("m") := 6 ),
                rec( ("e") := 394, ("m") := 8 ),
                rec( ("e") := 1+2*E(3), ("m") := 10 )
              ],
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -1+-2*E(3), ("m") := -10 ),
                rec( ("e") := 394, ("m") := -8 ),
                rec( ("e") := -1581+-3162*E(3), ("m") := -6 ),
                rec( ("e") := -4488, ("m") := -4 ),
                rec( ("e") := 1326+2652*E(3), ("m") := -2 ),
                rec( ("e") := 9724, ("m") := 0 ),
                rec( ("e") := 1326+2652*E(3), ("m") := 2 ),
                rec( ("e") := -4488, ("m") := 4 ),
                rec( ("e") := -1581+-3162*E(3), ("m") := 6 ),
                rec( ("e") := 394, ("m") := 8 ),
                rec( ("e") := -1+-2*E(3), ("m") := 10 )
              ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -9, ("q") := [ 1, 1 ] ), rec( ("m") := 9, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 9, ("m") := -9 ),
                rec( ("e") := 399, ("m") := -7 ),
                rec( ("e") := 3876, ("m") := -5 ),
                rec( ("e") := 11628, ("m") := -3 ),
                rec( ("e") := 8398, ("m") := -1 ),
                rec( ("e") := -8398, ("m") := 1 ),
                rec( ("e") := -11628, ("m") := 3 ),
                rec( ("e") := -3876, ("m") := 5 ),
                rec( ("e") := -399, ("m") := 7 ),
                rec( ("e") := -9, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -8, ("q") := [ -152, 1 ] ),
                rec( ("m") := -6, ("q") := [ 2907, 1 ] ),
                rec( ("m") := -4, ("q") := [ -15504, 1 ] ),
                rec( ("m") := -2, ("q") := [ 25194, 1 ] ),
                rec( ("m") := 2, ("q") := [ -25194, 1 ] ),
                rec( ("m") := 4, ("q") := [ 15504, 1 ] ),
                rec( ("m") := 6, ("q") := [ -2907, 1 ] ),
                rec( ("m") := 8, ("q") := [ 152, 1 ] ),
                rec( ("m") := 10, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -7, ("q") := [ 1, 1 ] ), rec( ("m") := 7, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -7, ("m") := -9 ),
                rec( ("e") := -161, ("m") := -7 ),
                rec( ("e") := -476, ("m") := -5 ),
                rec( ("e") := 748, ("m") := -3 ),
                rec( ("e") := 1326, ("m") := -1 ),
                rec( ("e") := -1326, ("m") := 1 ),
                rec( ("e") := -748, ("m") := 3 ),
                rec( ("e") := 476, ("m") := 5 ),
                rec( ("e") := 161, ("m") := 7 ),
                rec( ("e") := 7, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -8, ("q") := [ -88, 1 ] ),
                rec( ("m") := -6, ("q") := [ 731, 1 ] ),
                rec( ("m") := -4, ("q") := [ -272, 1 ] ),
                rec( ("m") := -2, ("q") := [ -3094, 1 ] ),
                rec( ("m") := 2, ("q") := [ 3094, 1 ] ),
                rec( ("m") := 4, ("q") := [ 272, 1 ] ),
                rec( ("m") := 6, ("q") := [ -731, 1 ] ),
                rec( ("m") := 8, ("q") := [ 88, 1 ] ),
                rec( ("m") := 10, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -5, ("q") := [ 1, 1 ] ), rec( ("m") := 5, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 5, ("m") := -9 ),
                rec( ("e") := 35, ("m") := -7 ),
                rec( ("e") := -124, ("m") := -5 ),
                rec( ("e") := -20, ("m") := -3 ),
                rec( ("e") := 390, ("m") := -1 ),
                rec( ("e") := -390, ("m") := 1 ),
                rec( ("e") := 20, ("m") := 3 ),
                rec( ("e") := 124, ("m") := 5 ),
                rec( ("e") := -35, ("m") := 7 ),
                rec( ("e") := -5, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -8, ("q") := [ -40, 1 ] ),
                rec( ("m") := -6, ("q") := [ -5, 1 ] ),
                rec( ("m") := -4, ("q") := [ 400, 1 ] ),
                rec( ("m") := -2, ("q") := [ 650, 1 ] ),
                rec( ("m") := 2, ("q") := [ -650, 1 ] ),
                rec( ("m") := 4, ("q") := [ -400, 1 ] ),
                rec( ("m") := 6, ("q") := [ 5, 1 ] ),
                rec( ("m") := 8, ("q") := [ 40, 1 ] ),
                rec( ("m") := 10, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -3, ("q") := [ 1, 1 ] ), rec( ("m") := 3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := -3, ("m") := -9 ),
                rec( ("e") := 11, ("m") := -7 ),
                rec( ("e") := 4, ("m") := -5 ),
                rec( ("e") := -84, ("m") := -3 ),
                rec( ("e") := 182, ("m") := -1 ),
                rec( ("e") := -182, ("m") := 1 ),
                rec( ("e") := 84, ("m") := 3 ),
                rec( ("e") := -4, ("m") := 5 ),
                rec( ("e") := -11, ("m") := 7 ),
                rec( ("e") := 3, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -8, ("q") := [ -8, 1 ] ),
                rec( ("m") := -6, ("q") := [ -69, 1 ] ),
                rec( ("m") := -4, ("q") := [ -176, 1 ] ),
                rec( ("m") := -2, ("q") := [ -182, 1 ] ),
                rec( ("m") := 2, ("q") := [ 182, 1 ] ),
                rec( ("m") := 4, ("q") := [ 176, 1 ] ),
                rec( ("m") := 6, ("q") := [ 69, 1 ] ),
                rec( ("m") := 8, ("q") := [ 8, 1 ] ),
                rec( ("m") := 10, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "T",
          ("dim") := 3,
          ("from") := rec( ("irrep") := "Tg", ("kappa") := 5 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := -1, ("q") := [ 1, 1 ] ), rec( ("m") := 1, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [
                rec( ("e") := 1, ("m") := -9 ),
                rec( ("e") := -9, ("m") := -7 ),
                rec( ("e") := 36, ("m") := -5 ),
                rec( ("e") := -84, ("m") := -3 ),
                rec( ("e") := 126, ("m") := -1 ),
                rec( ("e") := -126, ("m") := 1 ),
                rec( ("e") := 84, ("m") := 3 ),
                rec( ("e") := -36, ("m") := 5 ),
                rec( ("e") := 9, ("m") := 7 ),
                rec( ("e") := -1, ("m") := 9 )
              ],
              ("mu") := 2
            ),
            rec(
              ("components") := [
                rec( ("m") := -10, ("q") := [ 1, 1 ] ),
                rec( ("m") := -8, ("q") := [ 8, 1 ] ),
                rec( ("m") := -6, ("q") := [ 27, 1 ] ),
                rec( ("m") := -4, ("q") := [ 48, 1 ] ),
                rec( ("m") := -2, ("q") := [ 42, 1 ] ),
                rec( ("m") := 2, ("q") := [ -42, 1 ] ),
                rec( ("m") := 4, ("q") := [ -48, 1 ] ),
                rec( ("m") := 6, ("q") := [ -27, 1 ] ),
                rec( ("m") := 8, ("q") := [ -8, 1 ] ),
                rec( ("m") := 10, ("q") := [ -1, 1 ] )
              ],
              ("factor") := E(4),
              ("mu") := 3
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/Th#/subduction_basis",
    ("full_set") := "rotation/Th#/subduction_basis/full_set",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E") := 0, ("A") := 1, ("T") := 0 ),
      rec( ("1E") := 0, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 1, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 0, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("A") := 0, ("T") := 3 ),
      rec( ("1E") := 1, ("A") := 2, ("T") := 3 )
    ],
    ("u") := [
      rec( ("1E") := 0, ("A") := 1, ("T") := 0 ),
      rec( ("1E") := 0, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 1, ("A") := 0, ("T") := 1 ),
      rec( ("1E") := 0, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("A") := 1, ("T") := 2 ),
      rec( ("1E") := 1, ("A") := 0, ("T") := 3 ),
      rec( ("1E") := 1, ("A") := 2, ("T") := 3 )
    ]
  ),
  ("subduction_o3") := "rotation/T#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/Th#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("record") := "magnetic/S2-C1#",
        ("symbol") := "S_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("record") := "rotation/D2#",
        ("symbol") := "D_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("record") := "magnetic/C2h-C2#",
        ("symbol") := "C_2h(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("record") := "magnetic/S6-C3#",
        ("symbol") := "S_6(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("record") := "magnetic/D2h-D2#",
        ("symbol") := "D_2h(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n05" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("record") := "rotation/T#",
        ("symbol") := "T"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("record") := "magnetic/Th-T#",
        ("symbol") := "T_h(T)",
        ("unitary") := rec( ("member") := 0, ("node") := "n10" )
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
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ],
      ("corepresentation") := "1E",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1E", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "T", ("multiplicity") := 1 ) ],
      ("corepresentation") := "T",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T", ("multiplicity") := 3 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "T", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/T#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 3, ("2,1") := 0, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 3, ("2,1") := 0, ("2,2") := 4, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 1, ("1,3") := 0, ("2,1") := 0, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 1, ("2,2") := 4, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 4, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 3, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 9, ("2,1") := 1, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 1, ("1,3") := 9, ("2,1") := 1, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 3, ("2,1") := 1, ("2,2") := 12, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 3, ("2,1") := 3, ("2,2") := 12, ("3,1") := 3 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 4, 6 ],
          ("numerator") := [ 1, 0, 2, 1, 2, 0, 1, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 5, ("1,3") := 16, ("2,1") := 5, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 5, ("1,3") := 16, ("2,1") := 5, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 8, ("1,3") := 7, ("2,1") := 5, ("2,2") := 20, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 8, ("2,2") := 20, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "T",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 5, ("1,3") := 16, ("2,1") := 5, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 5, ("1,3") := 16, ("2,1") := 5, ("2,2") := 20, ("3,1") := 16 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 8, ("1,3") := 7, ("2,1") := 5, ("2,2") := 20, ("3,1") := 7 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 8, ("2,2") := 20, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 16,
            ("1,3") := 39,
            ("2,1") := 16,
            ("2,2") := 48,
            ("3,1") := 39
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 16,
            ("1,3") := 39,
            ("2,1") := 16,
            ("2,2") := 48,
            ("3,1") := 39
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 21, ("1,3") := 24, ("2,1") := 16, ("2,2") := 48, ("3,1") := 24 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 16, ("1,3") := 24, ("2,1") := 21, ("2,2") := 48, ("3,1") := 24 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 1, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 3, 5, 4, 5, 2, 3, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 2, 3, 5, 4, 5, 2, 3, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 1, 2 ] )
      )
    )
  ]
);
