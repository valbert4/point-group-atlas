# C3h-C3 (C_3h(C_3)): data/json/C3h-C3.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "1E1" ],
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
            ("pointer") := "rotation/C3#/clebsch_gordan/products/0/couplings/0",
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
            ("pointer") := "rotation/C3#/clebsch_gordan/products/1/couplings/0",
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
            ("N") := 1,
            ("c") := "1E1",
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
    ("characters") := [ [ 1, 1 ], [ 2, -1 ] ],
    ("classes") := [ [ "E" ], [ "C3", "C32" ] ],
    ("rows") := [ [ "A" ], [ "1E1", "2E1" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "1E1", ("partner") := "2E1" )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n02" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "1E1" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1",
        ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/C3h#",
    ("H") := "rotation/C3#",
    ("abstract_type") := "rotation/C3h#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "App",
        ("jahn") := "aV",
        ("properties") := [ "the toroidal moment" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "Ap",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "Ap",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "App",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "App",
    ("centralizer") := rec( ("normalizer_index") := 2, ("symbol") := "C_infh1'" ),
    ("gap_smallgroup_id") := "rotation/C3h#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "-6'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C6#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C3h#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C3h#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/C6#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n02",
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "D_infh1'"
    ),
    ("preimage") := "magnetic-double/2C3h-C3#",
    ("symbol") := "C_3h(C_3)",
    ("symmetry_number") := "rotation/C3h#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/C3h#/subduction_basis",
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
        ("corepresentation") := "1E1",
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
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/0/Ap"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/1/Ap"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/2/Ap"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/3/Ap"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/4/Ap"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/0/Ap"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/1/Ap"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/2/Ap"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/3/Ap"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/4/Ap"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/0/App"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/1/App"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/2/App"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/3/App"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/4/App"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/0/App"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/1/App"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/2/App"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/g/table/3/App"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/C3h#/subduction_o3/parities/u/table/4/App"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/C6#/invariants",
      ("axial_odd") := "rotation/C3h#/invariants",
      ("polar_even") := "rotation/C3h#/invariants",
      ("polar_odd") := "rotation/C6#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := "rotation/C3h#/invariants/vector_pairs/0/counts",
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := "rotation/C3h#/invariants/vector_pairs/0/polynomials"
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 16 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 8 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 10 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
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
          "rotation/C3h#/invariants/vector_pairs/1/polynomials/2",
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;1,0,0") := -1, ("1,1,0;0,1,0") := -2, ("2,0,0;1,0,0") := 1 ),
              rec( ("0,2,0;0,1,0") := -1, ("1,1,0;1,0,0") := 2, ("2,0,0;0,1,0") := 1 )
            ]
          ),
          "rotation/C3h#/invariants/vector_pairs/1/polynomials/4",
          "rotation/C3h#/invariants/vector_pairs/1/polynomials/5"
        ]
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 16 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 8 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 10 )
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
          "rotation/C3h#/invariants/vector_pairs/1/polynomials/2",
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;1,0,0") := -1, ("1,1,0;0,1,0") := -2, ("2,0,0;1,0,0") := 1 ),
              rec( ("0,2,0;0,1,0") := -1, ("1,1,0;1,0,0") := 2, ("2,0,0;0,1,0") := 1 )
            ]
          ),
          "rotation/C3h#/invariants/vector_pairs/2/polynomials/4",
          "rotation/C3h#/invariants/vector_pairs/1/polynomials/5"
        ]
      ),
      rec(
        ("counts") := "rotation/C3h#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/C3h#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/C3h-C3.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] ),
          ("magnetic") := rec( ("count") := [ 1, 0, 1, 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 2 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 0, 1, 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "1E1", "2E1" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "1E1",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ap", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1p", ("multiplicity") := 1 ),
            rec( ("irrep") := "App", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 3,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("octupolar") := 0,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 1, 2 ],
            ("electric-toroidal") := [ 0, 2 ],
            ("magnetic") := [ 1, 2 ],
            ("magnetic-toroidal") := [ 0, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 3, 3, 5, 7 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 1, 3, 5, 5 ] ),
          ("magnetic") := rec( ("count") := [ 1, 3, 3, 5, 7 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 1, 3, 5, 5 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 1, 2, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 1, 0, 2, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 1, 2, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 1, 0, 2, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ap", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E1p", ("multiplicity") := 2 ),
            rec( ("irrep") := "App", ("multiplicity") := 1 ),
            rec( ("irrep") := "1E1pp", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 5,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 5, 8, 11, 14 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 4, 7, 10, 13 ] ),
          ("magnetic") := rec( ("count") := [ 2, 5, 8, 11, 14 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 4, 7, 10, 13 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 2, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 2, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [ 1, 2 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "Ap", ("multiplicity") := 5 ),
            rec( ("irrep") := "1E1p", ("multiplicity") := 5 ),
            rec( ("irrep") := "App", ("multiplicity") := 4 ),
            rec( ("irrep") := "1E1pp", ("multiplicity") := 3 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 14,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 14, 21, 30, 39 ] ),
          ("electric-toroidal") := rec( ("count") := [ 4, 11, 20, 29, 36 ] ),
          ("magnetic") := rec( ("count") := [ 5, 14, 21, 30, 39 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 4, 11, 20, 29, 36 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 5, 9, 7, 4 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 4, 7, 9, 5 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 5, 9, 7, 4 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 3 ], ("numerator") := [ 4, 7, 9, 5 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "1E1",
      ("terms") := [
        rec( ("irrep") := "Ap", ("multiplicity") := 1 ),
        rec( ("irrep") := "1E1p", ("multiplicity") := 1 ),
        rec( ("irrep") := "App", ("multiplicity") := 1 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/C3h#/orbifold",
    ("H") := "rotation/C3#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/C6#/orbifold",
      ("axial_odd") := "rotation/C3h#/orbifold",
      ("polar_even") := "rotation/C3h#/orbifold",
      ("polar_odd") := "rotation/C6#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/C3h#/permutation_representations",
  ("representative") := 3,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C3", ("elements") := [ 1 ], ("sign") := 1 ),
    rec( ("class") := "C32", ("elements") := [ 2 ], ("sign") := 1 ),
    rec( ("class") := "sh", ("elements") := [ 3 ], ("sign") := -1 ),
    rec( ("class") := "S3", ("elements") := [ 4 ], ("sign") := -1 ),
    rec( ("class") := "S35", ("elements") := [ 5 ], ("sign") := -1 )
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
      ("irrep") := "Ap",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := 1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1p",
      ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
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
      ("irrep") := "App",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "1E1",
          ("partners") := [
            rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ),
            rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 2 ) ] )
          ]
        )
      ],
      ("irrep") := "1E1pp",
      ("terms") := [ rec( ("corepresentation") := "1E1", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 81,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 3 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := E(4), ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := -1, ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "Ap", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "App", ("kappa") := 4 ),
          ("kappa") := 7,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1p", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 10 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -10 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 1 ),
          ("kappa") := 5,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -1 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 2 ),
          ("kappa") := 6,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := 5 ) ], ("mu") := 2 )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "1E1",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "1E1pp", ("kappa") := 3 ),
          ("kappa") := 7,
          ("vectors") := [
            rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ),
            rec( ("components") := [ rec( ("e") := 1, ("m") := -7 ) ], ("mu") := 2 )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/C3h#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("1E1") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("A") := 1 ),
      rec( ("1E1") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("A") := 3 ),
      rec( ("1E1") := 3, ("A") := 3 ),
      rec( ("1E1") := 4, ("A") := 3 ),
      rec( ("1E1") := 4, ("A") := 5 )
    ],
    ("u") := [
      rec( ("1E1") := 0, ("A") := 1 ),
      rec( ("1E1") := 1, ("A") := 1 ),
      rec( ("1E1") := 2, ("A") := 1 ),
      rec( ("1E1") := 2, ("A") := 3 ),
      rec( ("1E1") := 3, ("A") := 3 ),
      rec( ("1E1") := 4, ("A") := 3 ),
      rec( ("1E1") := 4, ("A") := 5 )
    ]
  ),
  ("subduction_o3") := "rotation/C3#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/C3h#/subgroup_lattice",
    ("nodes") := [
      rec(
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("record") := "magnetic/C3h-C3#",
        ("symbol") := "C_3h(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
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
      ("corepresentation") := "1E1",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "1E1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/C3#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 2, ("1,3") := 6, ("2,1") := 2, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 2, ("1,3") := 6, ("2,1") := 2, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 4, ("1,3") := 4, ("2,1") := 2, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 2, ("1,3") := 4, ("2,1") := 4, ("2,2") := 8, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 14, ("1,3") := 20, ("2,1") := 14, ("2,2") := 24, ("3,1") := 20 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 14, ("1,3") := 20, ("2,1") := 14, ("2,2") := 24, ("3,1") := 20 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 10, ("1,3") := 20, ("2,1") := 14, ("2,2") := 24, ("3,1") := 20 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 14, ("1,3") := 20, ("2,1") := 10, ("2,2") := 24, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "1E1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 2, 2, 2, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 2, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 3 ], ("numerator") := [ 1, 2, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 2, 2, 2, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 28,
            ("1,3") := 46,
            ("2,1") := 28,
            ("2,2") := 56,
            ("3,1") := 46
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 14,
            ("1,2") := 28,
            ("1,3") := 46,
            ("2,1") := 28,
            ("2,2") := 56,
            ("3,1") := 46
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 13,
            ("1,2") := 26,
            ("1,3") := 44,
            ("2,1") := 28,
            ("2,2") := 56,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 13,
            ("1,2") := 28,
            ("1,3") := 44,
            ("2,1") := 26,
            ("2,2") := 56,
            ("3,1") := 44
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 2, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 2 ], ("numerator") := [ 2, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 2, 2, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 37,
            ("1,2") := 78,
            ("1,3") := 126,
            ("2,1") := 78,
            ("2,2") := 152,
            ("3,1") := 126
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 37,
            ("1,2") := 78,
            ("1,3") := 126,
            ("2,1") := 78,
            ("2,2") := 152,
            ("3,1") := 126
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 38,
            ("1,2") := 72,
            ("1,3") := 124,
            ("2,1") := 78,
            ("2,2") := 152,
            ("3,1") := 124
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 38,
            ("1,2") := 78,
            ("1,3") := 124,
            ("2,1") := 72,
            ("2,2") := 152,
            ("3,1") := 124
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 6, 10, 8, 10, 6, 5 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 1, 6 ], ("numerator") := [ 5, 4, 3, 6, 3, 4 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 1, 6 ], ("numerator") := [ 5, 4, 3, 6, 3, 4 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 6, 10, 8, 10, 6, 5 ] )
      )
    )
  ]
);
