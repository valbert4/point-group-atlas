# D4-D2 (D_4(D_2)): data/json/D4-D2.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A", "B1", "B2" ],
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
            ("pointer") := "rotation/D2#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D2#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D2#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "A",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D2#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "B2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 2 ) ] ),
              rec( ("mu") := 2, ("terms") := [ rec( ("e") := -1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("N") := 2,
            ("c") := "A",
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
            ("c") := "A",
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
          ),
          rec(
            ("N") := 2,
            ("c") := "B1",
            ("kappa") := 1,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := E(4), ("i") := 1, ("k") := 2 ),
                  rec( ("e") := E(4), ("i") := 2, ("k") := 1 )
                ]
              )
            ],
            ("separation") := "exchange-symmetric"
          ),
          rec(
            ("N") := 2,
            ("c") := "B1",
            ("kappa") := 2,
            ("partners") := [
              rec(
                ("mu") := 1,
                ("terms") := [
                  rec( ("e") := 1, ("i") := 1, ("k") := 2 ),
                  rec( ("e") := -1, ("i") := 2, ("k") := 1 )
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
    ("characters") := [ [ 1, 1, 1 ], [ 1, 1, -1 ], [ 2, -2, 0 ] ],
    ("classes") := [ [ "E" ], [ "C2" ], [ "C2p", "C2pp" ] ],
    ("rows") := [ [ "A" ], [ "B1" ], [ "B2", "B3" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "A"
    ),
    rec(
      ("N") := rec( ("N") := 1, ("matrix") := [ [ 1 ] ] ),
      ("case") := "a",
      ("indicator") := 1,
      ("irrep") := "B1"
    ),
    rec( ("case") := "c", ("indicator") := 0, ("irrep") := "B2", ("partner") := "B3" )
  ],
  ("frame") := rec( ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ], ("node") := "n05" ),
  ("fusion") := rec(
    ("corepresentations") := [ "A", "B1", "B2" ],
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("terms") := [
          rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
          rec( ("corepresentation") := "B1", ("multiplicity") := 2 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D4#",
    ("H") := "rotation/D2#",
    ("abstract_type") := "rotation/D4#/group/abstract_type",
    ("allowed_properties") := [
      rec(
        ("irrep") := "B1",
        ("jahn") := "aeV2",
        ("properties") := [ "the linear magnetoelectric effect" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV2",
        ("properties") := [
          "the electrotoroidic effect",
          "the spontaneous Nernst effect",
          "the spontaneous Ettingshausen effect"
        ],
        ("spaces") := [ "polar-2", "axial-1" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aeV[V2]",
        ("properties") := [
          "piezomagnetism",
          "the real part of second-harmonic generation by a magnetic dipole",
          "the magnetoelectric effect quadratic in the electric field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "ae[V2]V",
        ("properties") := [ "linear magnetoresistance", "the magneto-optic Kerr effect" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV[V2]",
        ("properties") := [ "the piezotoroidic effect", "the imaginary part of second-harmonic generation" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "a[V2]V",
        ("properties") := [ "spontaneous gyrotropic birefringence" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aeV3",
        ("properties") := [
          "the linear magneto-Seebeck effect",
          "the linear magneto-Peltier effect",
          "the real part of the second-order susceptibility of a magnetic dipole"
        ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV3",
        ("properties") := [ "the imaginary part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV{V2}",
        ("properties") := [ "the imaginary part of optical rectification" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "a{V2}[V2]",
        ("properties") := [
          "the quadratic anomalous Hall effect",
          "the quadratic magneto-optic Kerr effect",
          "nonmutual optical activity"
        ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV4",
        ("properties") := [ "the imaginary part of the third-order susceptibility" ],
        ("spaces") := [ "polar-2", "axial-1", "electrogyration", "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV2[V2]",
        ("properties") := [
          "the imaginary part of second-harmonic generation induced by an electric field"
        ],
        ("spaces") := [ "electrogyration", "photoelastic" ]
      ),
      rec(
        ("irrep") := "B1",
        ("jahn") := "aV[V3]",
        ("properties") := [ "the imaginary part of third-harmonic generation" ],
        ("spaces") := [ "third-harmonic" ]
      )
    ],
    ("antiunitary_character") := "B1",
    ("centralizer") := rec( ("normalizer_index") := 4, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := "rotation/D4#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "4'22'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D4#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D2d#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D4#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D2d#"
      )
    ),
    ("magnetic_type") := "III",
    ("node") := "n05",
    ("normalizer") := rec( ("index") := 4, ("symbol") := "D_4h1'" ),
    ("preimage") := "magnetic-double/2D4-D2#",
    ("symbol") := "D_4(D_2)",
    ("symmetry_number") := "rotation/D4#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D4#/subduction_basis",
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
        ("corepresentation") := "B1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "c",
        ("complete") := true,
        ("corepresentation") := "B2",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "2,0" ),
              rec( ("e") := 1, ("exponents") := "0,2" )
            ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "2,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,2", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 2,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2, 2 ], ("numerator") := [ 1 ] )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/0/B1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/1/B1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/2/B1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/3/B1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic-toroidal",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/4/B1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/0/B1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/1/B1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/2/B1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/g/table/3/B1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "magnetic",
        ("multiplicity") := "rotation/D4#/subduction_o3/parities/u/table/4/B1"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D4#/invariants",
      ("axial_odd") := "rotation/D2d#/invariants",
      ("polar_even") := "rotation/D4#/invariants",
      ("polar_odd") := "rotation/D2d#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 4 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 8 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 2 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 7 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 15 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 4 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 13 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 15 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 8 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec(
          ("a") := 1,
          ("b") := 1,
          ("basis") := [ rec( ("0,1,0;0,1,0") := -1, ("1,0,0;1,0,0") := 1 ) ]
        ),
        rec(
          ("a") := 1,
          ("b") := 2,
          ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
        ),
        rec(
          ("a") := 1,
          ("b") := 3,
          ("basis") := [
            rec( ("0,1,0;0,3,0") := -1, ("1,0,0;3,0,0") := 1 ),
            rec( ("0,1,0;2,1,0") := -1, ("1,0,0;1,2,0") := 1 ),
            rec( ("0,1,0;0,1,2") := -1, ("1,0,0;1,0,2") := 1 ),
            rec( ("0,0,1;0,2,1") := -1, ("0,0,1;2,0,1") := 1 )
          ]
        ),
        rec(
          ("a") := 2,
          ("b") := 1,
          ("basis") := [ rec( ("1,1,0;0,0,1") := 1 ), rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1 ) ]
        ),
        "rotation/D4#/invariants/vector_pairs/1/polynomials/4",
        rec(
          ("a") := 3,
          ("b") := 1,
          ("basis") := [
            rec( ("0,3,0;0,1,0") := -1, ("3,0,0;1,0,0") := 1 ),
            rec( ("1,2,0;1,0,0") := -1, ("2,1,0;0,1,0") := 1 ),
            rec( ("0,2,1;0,0,1") := -1, ("2,0,1;0,0,1") := 1 ),
            rec( ("0,1,2;0,1,0") := -1, ("1,0,2;1,0,0") := 1 )
          ]
        )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D4#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D4#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 15 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 13 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 15 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 8 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;0,1,0") := -1, ("1,0,0;1,0,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("0,1,0;0,3,0") := -1, ("1,0,0;3,0,0") := 1 ),
              rec( ("0,1,0;2,1,0") := -1, ("1,0,0;1,2,0") := 1 ),
              rec( ("0,1,0;0,1,2") := -1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,0,1;0,2,1") := -1, ("0,0,1;2,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("1,1,0;0,0,1") := 1 ), rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1 ) ]
          ),
          "rotation/D4#/invariants/vector_pairs/0/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("0,3,0;0,1,0") := -1, ("3,0,0;1,0,0") := 1 ),
              rec( ("1,2,0;1,0,0") := -1, ("2,1,0;0,1,0") := 1 ),
              rec( ("0,2,1;0,0,1") := -1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := -1, ("1,0,2;1,0,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D4#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D4#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/D2d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/D2d#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D2d#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/D2d#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/D2d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := "rotation/D2d#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D4#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D4#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 15 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 13 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 15 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 8 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;0,1,0") := -1, ("1,0,0;1,0,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("0,1,0;0,3,0") := -1, ("1,0,0;3,0,0") := 1 ),
              rec( ("0,1,0;2,1,0") := -1, ("1,0,0;1,2,0") := 1 ),
              rec( ("0,1,0;0,1,2") := -1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,0,1;0,2,1") := -1, ("0,0,1;2,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [ rec( ("1,1,0;0,0,1") := 1 ), rec( ("0,1,1;1,0,0") := 1, ("1,0,1;0,1,0") := 1 ) ]
          ),
          "rotation/D4#/invariants/vector_pairs/2/polynomials/4",
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("0,3,0;0,1,0") := -1, ("3,0,0;1,0,0") := 1 ),
              rec( ("1,2,0;1,0,0") := -1, ("2,1,0;0,1,0") := 1 ),
              rec( ("0,2,1;0,0,1") := -1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := -1, ("1,0,2;1,0,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := "rotation/D2d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/D2d#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D4-D2.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ] ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 1, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 0, 0, 1 ] )
        )
      ),
      rec(
        ("blocks") := [ "B2", "B3" ],
        ("case") := "c",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "B2",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("dipolar") := 2,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 0 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 2,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 4, 3, 5 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 4, 3, 5 ] ),
          ("magnetic") := rec( ("count") := [ 1, 2, 2, 3, 5 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 2, 2, 3, 5 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 3, 3, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 4 ], ("numerator") := [ 1, 0, 3, 3, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 1, 1, 0, 1, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 1, 1, 0, 1, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 2 ),
            rec( ("irrep") := "B1", ("multiplicity") := 1 ),
            rec( ("irrep") := "B2", ("multiplicity") := 2 ),
            rec( ("irrep") := "E1", ("multiplicity") := 2 )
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
          ("electric") := rec( ("count") := [ 2, 2, 7, 7, 11 ] ),
          ("electric-toroidal") := rec( ("count") := [ 2, 2, 7, 7, 11 ] ),
          ("magnetic") := rec( ("count") := [ 1, 4, 5, 8, 10 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 1, 4, 5, 8, 10 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 2, 0, 5, 0, 2 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 2, 0, 5, 0, 2 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 1, 3, 1, 3, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 1, 3, 1, 3, 1 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1", ("multiplicity") := 5 ),
            rec( ("irrep") := "A2", ("multiplicity") := 2 ),
            rec( ("irrep") := "B1", ("multiplicity") := 2 ),
            rec( ("irrep") := "B2", ("multiplicity") := 4 ),
            rec( ("irrep") := "E1", ("multiplicity") := 6 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 0 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 16,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 1, 2 ],
            ("electric-toroidal") := [ 0, 1, 2 ],
            ("magnetic") := [ 0, 1, 2 ],
            ("magnetic-toroidal") := [ 0, 1, 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 5, 8, 17, 20, 30 ] ),
          ("electric-toroidal") := rec( ("count") := [ 5, 8, 17, 20, 30 ] ),
          ("magnetic") := rec( ("count") := [ 2, 10, 15, 23, 27 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 2, 10, 15, 23, 27 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 5, 3, 9, 3, 5 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 5, 3, 9, 3, 5 ] ),
          ("magnetic") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 2, 8, 5, 8, 2 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 4 ], ("numerator") := [ 2, 8, 5, 8, 2 ] )
        )
      )
    ]
  ),
  ("level_operators") := [
    rec(
      ("corepresentation") := "B2",
      ("terms") := [
        rec( ("irrep") := "A1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B1", ("multiplicity") := 1 ),
        rec( ("irrep") := "B2", ("multiplicity") := 2 )
      ]
    )
  ],
  ("orbifold") := rec(
    ("G") := "rotation/D4#/orbifold",
    ("H") := "rotation/D2#/orbifold",
    ("images") := rec(
      ("axial_even") := "rotation/D4#/orbifold",
      ("axial_odd") := "rotation/D2d#/orbifold",
      ("polar_even") := "rotation/D4#/orbifold",
      ("polar_odd") := "rotation/D2d#/orbifold"
    )
  ),
  ("permutation_representations") := "rotation/D4#/permutation_representations",
  ("representative") := 1,
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("signs") := [
    rec( ("class") := "E", ("elements") := [ 0 ], ("sign") := 1 ),
    rec( ("class") := "C4", ("elements") := [ 1, 2 ], ("sign") := -1 ),
    rec( ("class") := "C2", ("elements") := [ 3 ], ("sign") := 1 ),
    rec( ("class") := "C2p", ("elements") := [ 4, 5 ], ("sign") := 1 ),
    rec( ("class") := "C2pp", ("elements") := [ 6, 7 ], ("sign") := -1 )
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
      ("irrep") := "A1",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "B1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "A2",
      ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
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
      ("irrep") := "B1",
      ("terms") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 1,
          ("copy") := 1,
          ("corepresentation") := "B1",
          ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := E(4), ("i") := 1 ) ] ) ]
        )
      ],
      ("irrep") := "B2",
      ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("blocks") := [
        rec(
          ("N") := 2,
          ("copy") := 1,
          ("corepresentation") := "B2",
          ("partners") := [
            rec(
              ("mu") := 1,
              ("terms") := [ rec( ("e") := 1, ("i") := 1 ), rec( ("e") := -1, ("i") := 2 ) ]
            ),
            rec(
              ("mu") := 2,
              ("terms") := [ rec( ("e") := -1*E(4), ("i") := 1 ), rec( ("e") := -1*E(4), ("i") := 2 ) ]
            )
          ]
        )
      ],
      ("irrep") := "E1",
      ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
    )
  ],
  ("subduction_basis") := rec(
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 91,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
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
          ("J") := 6,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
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
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 8, ("q") := [ 1, 1 ] ), rec( ("m") := -8, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 8, ("q") := [ 1, 1 ] ), rec( ("m") := -8, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 5,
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
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := 1, ("m") := -1 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := 1, ("m") := -5 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := -1*E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 5 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := 1, ("m") := -9 ) ],
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 1 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 2, ("q") := [ 1, 1 ] ), rec( ("m") := -2, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 2 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 6, ("q") := [ 1, 1 ] ), rec( ("m") := -6, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "A",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B1", ("kappa") := 3 ),
          ("kappa") := 6,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 10, ("q") := [ 1, 1 ] ), rec( ("m") := -10, ("q") := [ 1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 4, ("q") := [ 1, 1 ] ), rec( ("m") := -4, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "A2", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 8, ("q") := [ 1, 1 ] ), rec( ("m") := -8, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 1 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := -1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 2 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := -1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B1",
          ("dim") := 1,
          ("from") := rec( ("irrep") := "B2", ("kappa") := 3 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := -1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 1 ),
          ("kappa") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 1, ("q") := [ 1, 1 ] ), rec( ("m") := -1, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 2 ),
          ("kappa") := 2,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 3, ("q") := [ 1, 1 ] ), rec( ("m") := -3, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := 1, ("m") := -3 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 3 ),
          ("kappa") := 3,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 5, ("q") := [ 1, 1 ] ), rec( ("m") := -5, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 4 ),
          ("kappa") := 4,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 7, ("q") := [ 1, 1 ] ), rec( ("m") := -7, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := 1, ("m") := -7 ) ],
              ("mu") := 2
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("corepresentation") := "B2",
          ("dim") := 2,
          ("from") := rec( ("irrep") := "E1", ("kappa") := 5 ),
          ("kappa") := 5,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("m") := 9, ("q") := [ 1, 1 ] ), rec( ("m") := -9, ("q") := [ -1, 1 ] ) ],
              ("factor") := E(4),
              ("mu") := 1
            ),
            rec(
              ("components") := [ rec( ("e") := -1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 2
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("from") := "rotation/D4#/subduction_basis",
    ("status") := "split"
  ),
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec( ("A") := 1, ("B1") := 0, ("B2") := 0 ),
      rec( ("A") := 0, ("B1") := 1, ("B2") := 1 ),
      rec( ("A") := 2, ("B1") := 1, ("B2") := 1 ),
      rec( ("A") := 1, ("B1") := 2, ("B2") := 2 ),
      rec( ("A") := 3, ("B1") := 2, ("B2") := 2 ),
      rec( ("A") := 2, ("B1") := 3, ("B2") := 3 ),
      rec( ("A") := 4, ("B1") := 3, ("B2") := 3 )
    ],
    ("u") := [
      rec( ("A") := 1, ("B1") := 0, ("B2") := 0 ),
      rec( ("A") := 0, ("B1") := 1, ("B2") := 1 ),
      rec( ("A") := 2, ("B1") := 1, ("B2") := 1 ),
      rec( ("A") := 1, ("B1") := 2, ("B2") := 2 ),
      rec( ("A") := 3, ("B1") := 2, ("B2") := 2 ),
      rec( ("A") := 2, ("B1") := 3, ("B2") := 3 ),
      rec( ("A") := 4, ("B1") := 3, ("B2") := 3 )
    ]
  ),
  ("subduction_o3") := "rotation/D2#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("lattice") := "rotation/D4#/subgroup_lattice",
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
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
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
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("record") := "magnetic/D4-D2#",
        ("symbol") := "D_4(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n05" )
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
      ("corepresentation") := "B1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ],
      ("corepresentation") := "B2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A", ("multiplicity") := 2 ),
        rec( ("corepresentation") := "B1", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/D2#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 1, ("2,2") := 7, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 5, ("2,1") := 2, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 5, ("2,1") := 2, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 2, ("2,2") := 7, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 4, ("2,1") := 1, ("2,2") := 7, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 5, ("2,1") := 2, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 5, ("2,1") := 2, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 4, ("2,1") := 2, ("2,2") := 7, ("3,1") := 4 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B1",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 9, ("1,3") := 15, ("2,1") := 7, ("2,2") := 22, ("3,1") := 15 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 9, ("1,3") := 17, ("2,1") := 9, ("2,2") := 22, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 9, ("1,3") := 17, ("2,1") := 9, ("2,2") := 22, ("3,1") := 17 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 5, ("1,2") := 7, ("1,3") := 15, ("2,1") := 9, ("2,2") := 22, ("3,1") := 15 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B2",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 3, 3, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 2, 3, 1, 0, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 0, 3, 3, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 4 ], ("numerator") := [ 1, 2, 3, 1, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 21,
            ("1,3") := 33,
            ("2,1") := 18,
            ("2,2") := 45,
            ("3,1") := 33
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 21,
            ("1,3") := 36,
            ("2,1") := 21,
            ("2,2") := 45,
            ("3,1") := 36
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 11,
            ("1,2") := 21,
            ("1,3") := 36,
            ("2,1") := 21,
            ("2,2") := 45,
            ("3,1") := 36
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 10,
            ("1,2") := 18,
            ("1,3") := 33,
            ("2,1") := 21,
            ("2,2") := 45,
            ("3,1") := 33
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 2, 0, 5, 0, 2 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 2, 2, 3, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 2, 0, 5, 0, 2 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 2, 2, 3, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 58,
            ("1,3") := 92,
            ("2,1") := 53,
            ("2,2") := 119,
            ("3,1") := 92
          ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 30,
            ("1,2") := 58,
            ("1,3") := 97,
            ("2,1") := 58,
            ("2,2") := 119,
            ("3,1") := 97
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 30,
            ("1,2") := 58,
            ("1,3") := 97,
            ("2,1") := 58,
            ("2,2") := 119,
            ("3,1") := 97
          ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 27,
            ("1,2") := 53,
            ("1,3") := 92,
            ("2,1") := 58,
            ("2,2") := 119,
            ("3,1") := 92
          ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 5, 3, 9, 3, 5 ] ),
        ("axial_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 5, 5, 7, 6, 2 ] ),
        ("polar_even") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 5, 3, 9, 3, 5 ] ),
        ("polar_odd") := rec( ("denominator") := [ 1, 2, 4 ], ("numerator") := [ 5, 5, 7, 6, 2 ] )
      )
    )
  ]
);
